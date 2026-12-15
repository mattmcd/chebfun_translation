"""MATLAB execution context primitives: ``nargout``, structs, and value-semantics objects."""

from __future__ import annotations

import copy
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from typing import Any

_NARGOUT_VAR: ContextVar[int] = ContextVar("matlab_nargout", default=1)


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


def ml_return(*outputs: Any) -> Any:
    """Return MATLAB function outputs sliced to the active ``nargout()`` count.

    - ``nargout() <= 1`` returns the first output (or ``None`` if no outputs).
    - ``nargout() > 1`` returns a tuple of the first ``nargout()`` outputs.
    """
    if not outputs:
        return None
    req = _NARGOUT_VAR.get()
    if req <= 1:
        return outputs[0]
    return outputs[:req]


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

    def copy(self) -> Any:
        cloned = copy.copy(self)
        for k, v in list(cloned.__dict__.items()):
            if hasattr(v, "copy"):
                cloned.__dict__[k] = v.copy()
        return cloned

    def __copy__(self) -> Any:
        cls = self.__class__
        result = cls.__new__(cls)
        result.__dict__.update(self.__dict__)
        return result
