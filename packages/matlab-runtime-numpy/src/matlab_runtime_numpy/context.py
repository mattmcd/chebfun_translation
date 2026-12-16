"""MATLAB execution context primitives: ``nargout``, structs, and value-semantics objects."""

from __future__ import annotations

import copy
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from typing import Any

import numpy as np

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


def nargout() -> int:
    """Return the active MATLAB ``nargout`` requested by the caller (defaults to 1)."""
    return _NARGOUT_VAR.get()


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


_SUPERIOR_PRECEDENCE: dict[str, int] = {
    "chebop": 50,
    "chebmatrix": 45,
    "linop": 40,
    "adchebfun": 35,
    "chebfun": 30,
    "bndfun": 25,
    "unbndfun": 25,
    "classicfun": 22,
    "deltafun": 20,
    "singfun": 15,
    "chebtech2": 10,
    "chebtech1": 10,
    "trigtech": 10,
    "chebtech": 8,
    "smoothfun": 6,
    "onefun": 4,
    "domain": 1,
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


def ml_find_method_owner(method_name: str, args: tuple[Any, ...]) -> tuple[type[Any], str] | None:
    """Locate the highest-precedence :class:`MatlabObject` in *args* defining *method_name*."""
    candidates = (method_name, f"{method_name}_")
    best: tuple[int, type[Any], str] | None = None
    for arg in args:
        cls = ml_object_class(arg)
        if cls is not None:
            for cand in candidates:
                if hasattr(cls, cand):
                    rank = _SUPERIOR_PRECEDENCE.get(cls.__name__, 5)
                    if best is None or rank > best[0]:
                        best = (rank, cls, cand)
                    break
    if best is not None:
        return best[1], best[2]
    return None


def ml_dispatch(
    method_name: str,
    *args: Any,
    fallback: Callable[..., Any] | None = None,
) -> Any:
    """Dispatch a MATLAB function call ``method(a, b, ...)`` to a ``MatlabObject`` method.

    Respects MATLAB's rule that an object may appear in any argument position
    (e.g., ``sampleTest(op, values, f, data, pref)`` or ``2 + f``).
    """
    owner = ml_find_method_owner(method_name, args)
    if owner is not None:
        cls, attr_name = owner
        fn = getattr(cls, attr_name)
        return fn(*args)
    if fallback is not None:
        return fallback(*args)
    msg = f"No MATLAB method or function {method_name!r} found for arguments"
    raise AttributeError(msg)


def ml_subsref(obj: Any, *indices: Any) -> Any:
    """Invoke MATLAB ``subsref`` on *obj* for ``()`` indexing."""
    cls = ml_object_class(obj)
    if cls is not None:
        if hasattr(cls, "subsref"):
            s = MatlabStruct(type="()", subs=[list(indices)])
            return cls.subsref(obj, s)
        if hasattr(cls, "feval"):
            return cls.feval(obj, *indices)
    if callable(obj):
        return obj(*indices)
    msg = f"Object of type {type(obj).__name__} does not support MATLAB () indexing"
    raise TypeError(msg)


def ml_subsasgn(obj: Any, value: Any, *indices: Any) -> Any:
    """Invoke MATLAB ``subsasgn`` on *obj* for ``()`` indexed assignment."""
    cls = ml_object_class(obj)
    if cls is not None and hasattr(cls, "subsasgn"):
        s = MatlabStruct(type="()", subs=[list(indices)])
        return cls.subsasgn(obj, s, value)
    msg = f"Object of type {type(obj).__name__} does not support MATLAB () indexed assignment"
    raise TypeError(msg)


def ml_setfield(obj: Any, field: str, value: Any) -> Any:
    """MATLAB ``obj.field = value`` promoting empty ``[]`` to struct (CoW for value types)."""
    import numpy as np

    if obj is None or type(obj) is object or (isinstance(obj, np.ndarray) and obj.size == 0):
        obj = MatlabStruct()
    elif isinstance(obj, MatlabStruct):
        obj = copy.copy(obj)
    elif isinstance(obj, MatlabObject) and not isinstance(obj, MatlabHandleObject):
        if hasattr(obj, "_pref_dict"):
            obj = obj.copy()
        else:
            obj = copy.copy(obj)
    setattr(obj, field, value)
    return obj


def ml_getfield(obj: Any, field: str) -> Any:
    """MATLAB ``obj.field`` read access (invokes 0-arg methods on ``MatlabObject`` classes)."""
    import inspect
    import types

    if isinstance(obj, MatlabObject):
        if field in obj.__dict__:
            return obj.__dict__[field]
        static_attr = inspect.getattr_static(type(obj), field, None)
        if isinstance(static_attr, property):
            return getattr(obj, field)
        if isinstance(static_attr, (types.FunctionType, classmethod, staticmethod)):
            return getattr(obj, field)()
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
            return getattr(target, field)()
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
