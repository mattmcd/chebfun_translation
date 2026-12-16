"""Explicit Array-API compatibility boundary for portable array kernels (NumPy / JAX / MLX)."""

from __future__ import annotations

from typing import Any

import numpy as np


def get_xp(*arrays: Any) -> Any:
    """Return the Array-API namespace for *arrays*, defaulting to NumPy."""
    for arr in arrays:
        ns_fn = getattr(arr, "__array_namespace__", None)
        if callable(ns_fn):
            try:
                return ns_fn()
            except Exception:
                pass
    return np


def is_array_api_object(x: Any) -> bool:
    """True if *x* exposes the Python Array API ``__array_namespace__`` protocol."""
    return hasattr(x, "__array_namespace__")
