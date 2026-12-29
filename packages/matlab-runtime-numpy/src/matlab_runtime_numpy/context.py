"""MATLAB execution context primitives: ``nargout``, structs, and value-semantics objects."""

from __future__ import annotations

import copy
import inspect
import sys
import types
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from typing import Any

import numpy as np


class _CellList(tuple[Any, ...]):
    """Expanded MATLAB comma-separated list produced by ``c{:}``, ``c{idx}``, or ``s.f``."""


def _flatten_csl(items: tuple[Any, ...]) -> list[Any]:
    out: list[Any] = []
    for it in items:
        if isinstance(it, _CellList):
            out.extend(it)
        else:
            out.append(it)
    return out


def _normalize_subsref_indices(indices: tuple[Any, ...]) -> list[Any]:
    """Flatten comma-separated lists and convert ``ML_COLON`` (``slice(None)``) to ``':'``."""
    out: list[Any] = []
    for idx in _flatten_csl(indices):
        if isinstance(idx, slice) and idx == slice(None):
            out.append(":")
        else:
            out.append(idx)
    return out


def _caller_inside_class(obj: Any, depth: int = 2) -> bool:
    """Return True if the call site *depth* frames up belongs to ``obj``'s MATLAB class."""
    try:
        mod_name = str(sys._getframe(depth).f_globals.get("__name__", ""))
    except (AttributeError, ValueError):
        return False
    if not mod_name:
        return False
    mod_parts = mod_name.split(".")
    if mod_parts[-1].startswith("test_") or "tests" in mod_parts:
        return False
    parts = set(mod_parts)
    obj_cls = ml_object_class(obj)
    if obj_cls is None:
        return False
    for cls in obj_cls.__mro__:
        if cls is MatlabObject or cls is object:
            continue
        if cls.__name__ in parts:
            return True
    return False

_NARGOUT_VAR: ContextVar[int] = ContextVar("matlab_nargout", default=1)


class MatlabError(RuntimeError):
    """MATLAB exception carrying ``identifier`` and ``message`` fields for ``try/catch ME``."""

    def __init__(self, message: str, identifier: str = "MATLAB:error") -> None:
        super().__init__(message)
        self.identifier: str = identifier
        self.message: str = message


def ml_wrap_exception(exc: BaseException) -> MatlabError:
    """Wrap any Python exception as a :class:`MatlabError` for ``catch ME`` blocks."""
    if isinstance(exc, MatlabError):
        return exc
    if isinstance(exc, IndexError):
        return MatlabError(str(exc), identifier="MATLAB:badsubscript")
    if isinstance(exc, ValueError):
        return MatlabError(str(exc), identifier="MATLAB:dimagree")
    return MatlabError(str(exc), identifier=f"MATLAB:{type(exc).__name__}")


_NARGOUT_SENTINEL: Any = object()


def nargout(fn: Any = _NARGOUT_SENTINEL) -> Any:
    """Return active caller ``nargout`` (0 args) or function handle's output count (1 arg)."""
    if fn is _NARGOUT_SENTINEL:
        return _NARGOUT_VAR.get()
    cls = ml_object_class(fn)
    if cls is not None and hasattr(cls, "nargout"):
        return cls.nargout(fn)
    if isinstance(fn, str):
        from matlab_runtime_numpy.stdlib import str2func

        fn = str2func(fn)
    if hasattr(fn, "_get") and callable(fn._get):
        fn = fn._get()
    # Most Python callables/lambdas return 1 output unless tagged
    return np.array([[1.0]], dtype=np.float64)


@contextmanager
def nargout_context(count: int) -> Iterator[None]:
    """Context manager setting MATLAB ``nargout`` for the enclosed call."""
    token = _NARGOUT_VAR.set(int(count))
    try:
        yield
    finally:
        _NARGOUT_VAR.reset(token)


def ml_call_nargout(count: int, fn: Callable[..., Any], *args: Any, **kwargs: Any) -> Any:
    """Invoke *fn* with MATLAB ``nargout`` bound to *count*."""
    with nargout_context(count):
        return fn(*args, **kwargs)


def ml_return_n(req: int, *outputs: Any) -> Any:
    """Pack MATLAB function outputs according to an explicit ``req`` nargout count."""
    if not outputs:
        return None
    if req <= 1:
        return outputs[0]
    return outputs[:req]


def ml_return(*outputs: Any) -> Any:
    """Return MATLAB function outputs sliced to the active ``nargout()`` count.

    - ``nargout() <= 1`` returns the first output (or ``None`` if no outputs).
    - ``nargout() > 1`` returns a tuple of the first ``nargout()`` outputs.
    """
    return ml_return_n(_NARGOUT_VAR.get(), *outputs)


def ml_unpack_varargout(varargout: Any, n_out: int | None = None) -> Any:
    """Unpack a MATLAB ``varargout`` cell array according to ``nargout``."""
    req = _NARGOUT_VAR.get() if n_out is None else int(n_out)
    if req <= 0:
        return None
    flat: list[Any] = []
    if isinstance(varargout, list):
        if varargout and isinstance(varargout[0], list):
            for row in varargout:
                flat.extend(row)
        else:
            flat.extend(varargout)
    elif isinstance(varargout, tuple):
        flat.extend(varargout)
    else:
        flat.append(varargout)
    if req == 1:
        return flat[0] if flat else None
    return tuple(flat[:req])


class MatlabStruct:
    """Dynamic attribute-access struct mimicking MATLAB ``struct`` value semantics."""

    def __init__(self, **fields: Any) -> None:
        object.__setattr__(self, "_fields", dict(fields))

    def __getattr__(self, name: str) -> Any:
        fields: dict[str, Any] = object.__getattribute__(self, "_fields")
        if name in fields:
            return fields[name]
        msg = f"Reference to non-existent field '{name}'."
        raise AttributeError(msg)

    def __setattr__(self, name: str, value: Any) -> None:
        fields: dict[str, Any] = object.__getattribute__(self, "_fields")
        fields[name] = value

    def __contains__(self, name: str) -> bool:
        fields: dict[str, Any] = object.__getattribute__(self, "_fields")
        return name in fields

    def keys(self) -> list[str]:
        fields: dict[str, Any] = object.__getattribute__(self, "_fields")
        return list(fields.keys())

    def to_dict(self) -> dict[str, Any]:
        fields: dict[str, Any] = object.__getattribute__(self, "_fields")
        return dict(fields)

    def copy(self) -> MatlabStruct:
        fields: dict[str, Any] = object.__getattribute__(self, "_fields")
        return MatlabStruct(**{k: copy.copy(v) for k, v in fields.items()})

    def __copy__(self) -> MatlabStruct:
        return self.copy()

    def __repr__(self) -> str:
        fields: dict[str, Any] = object.__getattribute__(self, "_fields")
        items = ", ".join(f"{k}={v!r}" for k, v in fields.items())
        return f"MatlabStruct({items})"


class MatlabObject:
    """Base class for translated MATLAB value classes supporting Copy-on-Write."""

    # Ensure NumPy arrays defer binary operators (e.g. ``(1, 1) * chebfun``)
    # to the MatlabObject's reflected dunder methods instead of producing
    # object-dtype ndarrays.
    __array_ufunc__: Any = None
    __array_priority__: float = 1000.0

    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        """Initialize default MATLAB properties on *obj* (overridden by subclasses)."""
        return None

    def copy(self) -> Any:
        cloned = copy.copy(self)
        for k, v in list(cloned.__dict__.items()):
            if isinstance(v, list):
                cloned.__dict__[k] = [
                    [el.copy() if hasattr(el, "copy") else el for el in row]
                    if isinstance(row, list)
                    else (row.copy() if hasattr(row, "copy") else row)
                    for row in v
                ]
            elif hasattr(v, "copy"):
                cloned.__dict__[k] = v.copy()
        return cloned

    def __copy__(self) -> Any:
        cls = self.__class__
        result = object.__new__(cls)
        result.__dict__.update(self.__dict__)
        return result


class MatlabHandleObject(MatlabObject):
    """Base class for translated MATLAB ``< handle`` classes (reference semantics)."""

    def copy(self) -> Any:
        return self


_INFERIOR_CLASSES: dict[str, frozenset[str]] = {
    "adchebfun": frozenset({"chebfun"}),
    "adchebfun2": frozenset({"chebfun2"}),
    "chebdouble": frozenset({"chebfun"}),
    "chebmatrix": frozenset({"chebfun", "operatorBlock", "functionalBlock"}),
    "chebop": frozenset({"chebmatrix", "linop", "chebfun"}),
    "deltafun": frozenset({"bndfun", "unbndfun"}),
    "domain": frozenset({"chebfun"}),
    "linBlock": frozenset({"chebfun"}),
    "linop": frozenset({"chebfun", "operatorBlock", "functionalBlock"}),
    "operatorBlock": frozenset({"chebfun"}),
    "singfun": frozenset({"chebtech2", "chebtech1"}),
    "treeVar": frozenset({"chebfun"}),
}


def ml_object_class(x: Any) -> type[MatlabObject] | None:
    """Return the MATLAB object class for a ``MatlabObject`` or object array of them."""
    if isinstance(x, MatlabObject):
        return type(x)
    if isinstance(x, np.ndarray) and x.dtype == object and x.size > 0:
        first = x.flat[0]
        if isinstance(first, MatlabObject):
            return type(first)
    return None


def _is_superior_to(cand: type[Any], current: type[Any]) -> bool:
    """Return True if *cand* declares *current* (or a superclass) as an inferior class."""
    inferior = _INFERIOR_CLASSES.get(cand.__name__, frozenset())
    if not inferior:
        return False
    return any(base.__name__ in inferior for base in current.__mro__)


def ml_find_method_owner(method_name: str, args: tuple[Any, ...]) -> tuple[type[Any], str] | None:
    """Locate the highest-precedence :class:`MatlabObject` in *args* defining *method_name*.

    Matches MATLAB's dispatch rule: leftmost object wins unless a later argument
    explicitly declares the earlier class in its ``InferiorClasses`` list.
    """
    candidates = (method_name, f"{method_name}_")
    best: tuple[type[Any], str] | None = None
    for arg in args:
        cls = ml_object_class(arg)
        if cls is not None:
            for cand in candidates:
                if hasattr(cls, cand):
                    if best is None or _is_superior_to(cls, best[0]):
                        best = (cls, cand)
                    break
    return best


def _unpack_subs_list(subs_field: Any) -> list[Any]:
    """Convert MATLAB ``s.subs`` (cell list ``[[i1, i2]]``) into Python index args."""
    from matlab_runtime_numpy.array import ML_COLON

    if isinstance(subs_field, list):
        items = subs_field[0] if (subs_field and isinstance(subs_field[0], list)) else subs_field
    else:
        items = [subs_field]
    return [ML_COLON if (isinstance(x, str) and x == ":") else x for x in items]


def _subs_chain(s: Any) -> list[MatlabStruct]:
    """Normalize a single ``MatlabStruct`` or struct array into a list of steps."""
    if isinstance(s, MatlabStruct):
        return [s]
    if isinstance(s, np.ndarray) and s.dtype == object:
        return [el for el in s.ravel(order="F") if isinstance(el, MatlabStruct)]
    if isinstance(s, list):
        flat = [el for row in (s if s and isinstance(s[0], list) else [s]) for el in row]
        return [el for el in flat if isinstance(el, MatlabStruct)]
    return [s]


def ml_builtin_subsref(obj: Any, s: Any) -> Any:
    """MATLAB builtin ``subsref(A, S)`` for cells, arrays, structs, and objects."""
    from matlab_runtime_numpy.array import ml_cell_get, ml_get

    steps = _subs_chain(s)
    cur = obj
    for idx_step, step in enumerate(steps):
        is_last = idx_step == len(steps) - 1
        stype = str(step.type)
        if stype == "()":
            args = _unpack_subs_list(step.subs)
            cur = ml_get(cur, *args)
        elif stype == "{}":
            args = _unpack_subs_list(step.subs)
            cur = ml_cell_get(cur, *args)
            if is_last and isinstance(cur, _CellList):
                nout = nargout()
                if nout > 1:
                    return ml_return(*cur[:nout])
                return cur[0] if len(cur) == 1 else cur
        elif stype == ".":
            cur = ml_getfield(cur, str(step.subs))
        else:
            msg = f"Unsupported subsref type: {stype!r}"
            raise ValueError(msg)
    return cur


def ml_builtin_subsasgn(obj: Any, s: Any, val: Any) -> Any:
    """MATLAB builtin ``subsasgn(A, S, B)`` for cells, arrays, structs, and objects."""
    from matlab_runtime_numpy.array import ml_cell_set, ml_set

    steps = _subs_chain(s)
    if not steps:
        return val
    first = steps[0]
    stype = str(first.type)
    if len(steps) == 1:
        if stype == "()":
            args = _unpack_subs_list(first.subs)
            return ml_set(obj, val, *args)
        if stype == "{}":
            args = _unpack_subs_list(first.subs)
            return ml_cell_set(obj, val, *args)
        if stype == ".":
            return ml_setfield(obj, str(first.subs), val)
        msg = f"Unsupported subsasgn type: {stype!r}"
        raise ValueError(msg)

    # Recursive chained assignment (e.g. A(1).b = val)
    inner = ml_builtin_subsref(obj, first)
    updated = ml_builtin_subsasgn(inner, steps[1:], val)
    return ml_builtin_subsasgn(obj, first, updated)


def ml_dispatch(
    method_name: str,
    *args: Any,
    fallback: Callable[..., Any] | None = None,
) -> Any:
    """Dispatch a MATLAB function call ``method(a, b, ...)`` to a ``MatlabObject`` method.

    Respects MATLAB's rule that an object may appear in any argument position
    (e.g., ``sampleTest(op, values, f, data, pref)`` or ``2 + f``).
    """
    if method_name == "subsref" and len(args) >= 2:
        cls0 = ml_object_class(args[0])
        if cls0 is not None and hasattr(cls0, "subsref"):
            return cls0.subsref(*args)
        return ml_builtin_subsref(args[0], args[1])
    if method_name == "subsasgn" and len(args) >= 3:
        cls0 = ml_object_class(args[0])
        if cls0 is not None and hasattr(cls0, "subsasgn"):
            return cls0.subsasgn(*args)
        return ml_builtin_subsasgn(args[0], args[1], args[2])

    owner = ml_find_method_owner(method_name, args)
    if owner is not None:
        cls, attr_name = owner
        fn = getattr(cls, attr_name)
        return fn(*args)
    if fallback is not None:
        return fallback(*args)
    msg = f"No MATLAB method or function {method_name!r} found for arguments"
    raise AttributeError(msg)


def ml_nargout_count(idx: Any) -> int:
    """Return ``max(1, numel(idx))`` for ``[varargout{1:nargout}]`` without shadowing ``max``."""
    from matlab_runtime_numpy.array import ml_array

    if isinstance(idx, (int, float)):
        return 1
    n = int(ml_array(idx).size)
    return n if n > 1 else 1


def subsref(obj: Any, s: Any) -> Any:
    """MATLAB ``subsref(A, S)`` dispatching to object method or builtin."""
    cls = ml_object_class(obj)
    if cls is not None and hasattr(cls, "subsref"):
        return cls.subsref(obj, s)
    return ml_builtin_subsref(obj, s)


def subsasgn(obj: Any, s: Any, val: Any) -> Any:
    """MATLAB ``subsasgn(A, S, B)`` dispatching to object method or builtin."""
    cls = ml_object_class(obj)
    if cls is not None and hasattr(cls, "subsasgn"):
        return cls.subsasgn(obj, s, val)
    return ml_builtin_subsasgn(obj, s, val)


def builtin(func_name: Any, *args: Any) -> Any:
    """MATLAB ``builtin(func_name, *args)`` bypassing class-overloaded methods."""
    import matlab_runtime_numpy as ml

    name = str(func_name)
    if name == "subsref":
        return ml_builtin_subsref(args[0], args[1])
    if name == "subsasgn":
        return ml_builtin_subsasgn(args[0], args[1], args[2])
    fn = getattr(ml, name, None)
    if callable(fn):
        return fn(*args)
    msg = f"Unknown MATLAB builtin function {name!r}"
    raise NameError(msg)


def ml_subsref(obj: Any, *indices: Any) -> Any:
    """Invoke MATLAB ``subsref`` on *obj* for ``()`` indexing."""
    norm = _normalize_subsref_indices(indices)
    cls = ml_object_class(obj)
    if cls is not None:
        if hasattr(cls, "subsref"):
            s = MatlabStruct(type="()", subs=[norm])
            return cls.subsref(obj, s)
        if hasattr(cls, "feval"):
            return cls.feval(obj, *norm)
    if callable(obj):
        return obj(*_flatten_csl(indices))
    msg = f"Object of type {type(obj).__name__} does not support MATLAB () indexing"
    raise TypeError(msg)


def ml_subsasgn(obj: Any, value: Any, *indices: Any) -> Any:
    """Invoke MATLAB ``subsasgn`` on *obj* for ``()`` indexed assignment."""
    norm = _normalize_subsref_indices(indices)
    cls = ml_object_class(obj)
    if cls is not None and hasattr(cls, "subsasgn"):
        s = MatlabStruct(type="()", subs=[norm])
        return cls.subsasgn(obj, s, value)
    msg = f"Object of type {type(obj).__name__} does not support MATLAB () indexed assignment"
    raise TypeError(msg)


def ml_subsref_cell(obj: Any, *indices: Any) -> Any:
    """Invoke MATLAB ``subsref`` on *obj* for ``{}`` indexing (e.g. ``f{a, b}``)."""
    norm = _normalize_subsref_indices(indices)
    cls = ml_object_class(obj)
    if cls is not None and hasattr(cls, "subsref"):
        s = MatlabStruct(type="{}", subs=[norm])
        return cls.subsref(obj, s)
    msg = f"Object of type {type(obj).__name__} does not support MATLAB {{}} indexing"
    raise TypeError(msg)


def ml_subsasgn_cell(obj: Any, value: Any, *indices: Any) -> Any:
    """Invoke MATLAB ``subsasgn`` on *obj* for ``{}`` indexed assignment."""
    norm = _normalize_subsref_indices(indices)
    cls = ml_object_class(obj)
    if cls is not None and hasattr(cls, "subsasgn"):
        s = MatlabStruct(type="{}", subs=[norm])
        return cls.subsasgn(obj, s, value)
    msg = f"Object of type {type(obj).__name__} does not support MATLAB {{}} indexed assignment"
    raise TypeError(msg)


_ACTIVE_PROP_SETTERS: set[tuple[type[Any], str]] = set()
_ACTIVE_PROP_GETTERS: set[tuple[type[Any], str]] = set()


def ml_setfield(obj: Any, field: str, value: Any) -> Any:
    """MATLAB ``obj.field = value`` promoting empty ``[]`` to struct (CoW for value types)."""
    if (
        isinstance(obj, np.ndarray)
        and obj.dtype == object
        and obj.size == 1
        and isinstance(obj.flat[0], (MatlabObject, MatlabStruct))
    ):
        obj = obj.flat[0]
    if obj is None or type(obj) is object or (isinstance(obj, np.ndarray) and obj.size == 0):
        obj = MatlabStruct()
    elif isinstance(obj, MatlabStruct):
        obj = copy.copy(obj)
    elif isinstance(obj, MatlabObject):
        if not isinstance(obj, MatlabHandleObject):
            if hasattr(obj, "_pref_dict"):
                obj = obj.copy()
            else:
                obj = copy.copy(obj)
        cls = type(obj)
        setter_name = f"set_{field}"
        setter = getattr(cls, setter_name, None)
        if callable(setter) and (cls, field) not in _ACTIVE_PROP_SETTERS:
            _ACTIVE_PROP_SETTERS.add((cls, field))
            try:
                return setter(obj, value)
            finally:
                _ACTIVE_PROP_SETTERS.discard((cls, field))
        if (
            not _caller_inside_class(obj)
            and hasattr(cls, "subsasgn")
            and (cls, field) not in _ACTIVE_PROP_SETTERS
        ):
            _ACTIVE_PROP_SETTERS.add((cls, field))
            try:
                return cls.subsasgn(obj, MatlabStruct(type=".", subs=field), value)
            finally:
                _ACTIVE_PROP_SETTERS.discard((cls, field))
    setattr(obj, field, value)
    return obj


def ml_getfield(obj: Any, field: str, invoke_methods: bool = True) -> Any:
    """MATLAB ``obj.field`` read access (invokes 0-arg methods when *invoke_methods* is True)."""
    if isinstance(obj, np.ndarray) and obj.dtype == object and obj.size > 0:
        if obj.size == 1 and isinstance(obj.flat[0], (MatlabObject, MatlabStruct)):
            return ml_getfield(obj.flat[0], field, invoke_methods)
        cls = ml_object_class(obj)
        if cls is not None:
            if not _caller_inside_class(obj) and hasattr(cls, "subsref"):
                return cls.subsref(obj, MatlabStruct(type=".", subs=field))
            static_attr = inspect.getattr_static(cls, field, None)
            if isinstance(static_attr, (types.FunctionType, classmethod, staticmethod)):
                if invoke_methods:
                    return getattr(cls, field)(obj)
                return getattr(cls, field)
            return _CellList(
                ml_getfield(el, field, invoke_methods) for el in obj.ravel(order="F")
            )
        if isinstance(obj.flat[0], MatlabStruct):
            return _CellList(
                ml_getfield(el, field, invoke_methods) for el in obj.ravel(order="F")
            )

    if isinstance(obj, MatlabObject):
        cls = type(obj)
        getter = getattr(cls, f"get_{field}", None)
        if callable(getter) and (cls, field) not in _ACTIVE_PROP_GETTERS:
            _ACTIVE_PROP_GETTERS.add((cls, field))
            try:
                return getter(obj)
            finally:
                _ACTIVE_PROP_GETTERS.discard((cls, field))
        if field in obj.__dict__:
            return obj.__dict__[field]
        static_attr = inspect.getattr_static(cls, field, None)
        if isinstance(static_attr, property):
            return getattr(obj, field)
        if isinstance(static_attr, (types.FunctionType, classmethod, staticmethod)):
            return getattr(obj, field)() if invoke_methods else getattr(obj, field)
        if hasattr(obj, field):
            return getattr(obj, field)
        if hasattr(obj, "subsref"):
            return obj.subsref(MatlabStruct(type=".", subs=field))
        return getattr(obj, field)

    target = obj
    if hasattr(obj, "_get") and callable(obj._get):
        target = obj._get()
    if isinstance(target, type) and issubclass(target, MatlabObject):
        static_attr = inspect.getattr_static(target, field, None)
        if isinstance(static_attr, (types.FunctionType, classmethod, staticmethod)):
            return getattr(target, field)() if invoke_methods else getattr(target, field)
        return getattr(target, field)
    return getattr(obj, field)


def ml_getfield_or_empty(obj: Any, field: str) -> Any:
    """MATLAB nested LHS struct read ``s.a.b = v`` (auto-vivifies missing fields as ``[]``)."""
    import numpy as np

    if obj is None or (isinstance(obj, np.ndarray) and obj.size == 0):
        return np.empty((0, 0), dtype=np.float64)
    if isinstance(obj, MatlabStruct):
        if field not in obj:
            return np.empty((0, 0), dtype=np.float64)
        return getattr(obj, field)
    return ml_getfield(obj, field)
