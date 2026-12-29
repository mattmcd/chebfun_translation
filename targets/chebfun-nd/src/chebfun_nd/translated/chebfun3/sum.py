"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    g = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = ml.ml_empty()
        return g
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        dim = 1
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', f)
    fCore = _out_0
    fCols = _out_1
    fRows = _out_2
    fTubes = _out_3
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, f)
    r1 = _out_0
    r2 = _out_1
    r3 = _out_2
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        core2D = ml.squeeze(chebfun3.txm(fCore, ml.sum(fCols), dim))
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(r2, 1)) or ml.ml_bool(ml.ml_eq(r3, 1)))):
            core2D = ml.ml_transpose(core2D)
        g = ml.ml_transpose(chebfun2(ml.ml_mtimes(ml.ml_mtimes(fRows, core2D), ml.ml_transpose(fTubes))))
        g = ml.ml_dispatch('simplify', g)
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        core2D = ml.squeeze(chebfun3.txm(fCore, ml.sum(fRows), dim))
        if ml.ml_bool(ml.ml_eq(r1, 1)):
            core2D = ml.ml_transpose(core2D)
        g = ml.ml_transpose(chebfun2(ml.ml_mtimes(ml.ml_mtimes(fCols, core2D), ml.ml_transpose(fTubes))))
        g = ml.ml_dispatch('simplify', g)
    elif ml.ml_bool(ml.ml_eq(dim, 3)):
        core2D = ml.squeeze(chebfun3.txm(fCore, ml.sum(fTubes), dim))
        g = ml.ml_transpose(chebfun2(ml.ml_mtimes(ml.ml_mtimes(fCols, core2D), ml.ml_transpose(fRows))))
        g = ml.ml_dispatch('simplify', g)
    else:
        ml.error('CHEBFUN:CHEBFUN3:sum:dim', 'The second input must be 1, 2, or 3.')
    return g
