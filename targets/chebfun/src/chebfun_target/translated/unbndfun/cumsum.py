"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@unbndfun/cumsum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
onefun = LazySymbol('chebfun_target.translated.onefun._class', 'onefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cumsum(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        dim = 1
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        if ml.ml_bool(ml.iscell(f)):
            f = ml.ml_cell_set(f, cumsumCtsDim(ml.ml_cell_get(f, 1)), 1)
            f = ml.ml_cell_set(f, cumsumCtsDim(ml.ml_cell_get(f, 2)), 2)
        else:
            f = cumsumCtsDim(f)
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        f = ml.ml_setfield(f, 'onefun', ml.cumsum(ml.ml_getfield(f, 'onefun'), 2))
    else:
        ml.error('CHEBFUN:UNBNDFUN:cumsum:input', 'The third argument is unrecognizable.')
    return f

def cumsumCtsDim(f: Any = _UNSET, pref: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    g = ml.ml_empty()
    g = f
    pref = ml.ml_setfield(pref, 'blowup', ml.true)
    rescaleFactor = onefun.constructor((lambda g=g: (lambda x: ml.ml_get(ml.ml_getfield(ml.ml_getfield(g, 'mapping'), 'Der', False), x)))(), ml.ml_empty(), pref)
    exps = ml.get(rescaleFactor, 'exponents')
    numRoots = ml.ml_neg(ml.repmat(ml.ml_transpose(exps), 1, ml.size(g, 2)))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'extractBoundaryRoots', ml.ml_getfield(g, 'onefun'), numRoots)
    h = _out_0
    rootsLeft = _out_1
    rootsRight = _out_2
    if ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(rootsLeft, ml.ml_get(numRoots, 1, ml.ML_COLON)))) and ml.ml_bool(ml.all(ml.ml_eq(rootsRight, ml.ml_get(numRoots, 2, ml.ML_COLON)))))):
        g = ml.ml_setfield(g, 'onefun', ml.cumsum(ml.ml_times(h, ml.ml_getfield(rescaleFactor, 'smoothPart'))))
    else:
        g = ml.ml_setfield(g, 'onefun', ml.cumsum(ml.ml_times(ml.ml_getfield(g, 'onefun'), rescaleFactor)))
    return g
