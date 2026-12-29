"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/gaussfilt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def gaussfilt(f: Any = _UNSET, sig: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, sig) if _a is not _UNSET])
    g = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        sig = ml.ml_mrdivide(ml.pi, 180)
    dt = ml.ml_mtimes(0.5, ml.ml_mpower(sig, 2))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    n = _out_0
    m = _out_1
    K = ml.ml_mtimes(ml.sqrt(ml.ml_mrdivide(1, dt)), 1j)
    g = spherefun.helmholtz(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(1), dt), f), K, m, n)
    return g
