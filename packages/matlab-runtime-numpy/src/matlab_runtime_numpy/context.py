"""MATLAB execution context primitives: ``nargout``, structs, and value-semantics objects."""

from __future__ import annotations

import copy
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from typing import Any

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
            if hasattr(v, "copy"):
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


def ml_find_method_owner(method_name: str, args: tuple[Any, ...]) -> tuple[type[Any], str] | None:
    """Locate the first :class:`MatlabObject` in *args* defining *method_name* (or ``name_``)."""
    candidates = (method_name, f"{method_name}_")
    for arg in args:
        if isinstance(arg, MatlabObject):
            cls = type(arg)
            for cand in candidates:
                if hasattr(cls, cand):
                    return cls, cand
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
    if isinstance(obj, MatlabObject):
        if hasattr(obj, "subsref"):
            s = MatlabStruct(type="()", subs=[list(indices)])
            return obj.subsref(s)
        if hasattr(obj, "feval"):
            return obj.feval(*indices)
    if callable(obj):
        return obj(*indices)
    msg = f"Object of type {type(obj).__name__} does not support MATLAB () indexing"
    raise TypeError(msg)


def ml_subsasgn(obj: Any, value: Any, *indices: Any) -> Any:
    """Invoke MATLAB ``subsasgn`` on *obj* for ``()`` indexed assignment."""
    if isinstance(obj, MatlabObject) and hasattr(obj, "subsasgn"):
        s = MatlabStruct(type="()", subs=[list(indices)])
        return obj.subsasgn(s, value)
    msg = f"Object of type {type(obj).__name__} does not support MATLAB () indexed assignment"
    raise TypeError(msg)


def ml_setfield(obj: Any, field: str, value: Any) -> Any:
    """MATLAB ``obj.field = value`` promoting empty ``[]`` to ``MatlabStruct``."""
    import numpy as np

    if obj is None or (isinstance(obj, np.ndarray) and obj.size == 0):
        obj = MatlabStruct()
    setattr(obj, field, value)
    return obj
