"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/laplacian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def laplacian(f: Any = _UNSET) -> Any:
    fxx = ml.diff(f, 1, 2)
    fyy = ml.diff(f, 2, 2)
    fzz = ml.diff(f, 3, 2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, fxx)
    mxx = _out_0
    nxx = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, fyy)
    myy = _out_0
    nyy = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, fzz)
    mzz = _out_0
    nzz = _out_1
    m = ml.max(ml.ml_horzcat(mxx, myy, mzz))
    n = ml.max(ml.ml_horzcat(nxx, nyy, nzz))
    m = ml.ml_add(m, ml.mod(m, 2))
    n = ml.ml_add(n, ml.mod(n, 2))
    f = spherefun(ml.ml_add(ml.ml_add(ml.ml_dispatch('sample', fxx, m, ml.ml_mrdivide(n, 2)), ml.ml_dispatch('sample', fyy, m, ml.ml_mrdivide(n, 2))), ml.ml_dispatch('sample', fzz, m, ml.ml_mrdivide(n, 2))))
    return f
