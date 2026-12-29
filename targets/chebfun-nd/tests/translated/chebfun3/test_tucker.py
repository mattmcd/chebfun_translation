"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_tucker.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_tucker(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', f)
    fCore = _out_0
    fCols = _out_1
    fRows = _out_2
    fTubes = _out_3
    x = ml.ml_ctranspose(ml.linspace(ml.ml_neg(1), 1))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x)
    xx = _out_0
    yy = _out_1
    zz = _out_2
    fVals = ml.ml_get(f, xx, yy, zz)
    stVal = chebfun3.txm(chebfun3.txm(chebfun3.txm(fCore, ml.ml_get(fCols, x, ml.ML_COLON), 1), ml.ml_get(fRows, x, ml.ML_COLON), 2), ml.ml_get(fTubes, x, ml.ML_COLON), 3)
    err = ml.norm(ml.ml_sub(ml.ml_get(stVal, ml.ML_COLON), ml.ml_get(fVals, ml.ML_COLON)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(err, tol), 1)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'), ml.ml_horzcat(ml.ml_neg(3), 4, ml.ml_neg(1), 3, 2, 4))
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', f)
    fCore = _out_0
    fCols = _out_1
    fRows = _out_2
    fTubes = _out_3
    x = ml.ml_ctranspose(ml.linspace(ml.ml_neg(3), 4))
    y = ml.ml_ctranspose(ml.linspace(ml.ml_neg(1), 3))
    z = ml.ml_ctranspose(ml.linspace(2, 4))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, x, y, z)
    xx = _out_0
    yy = _out_1
    zz = _out_2
    fVals = ml.ml_get(f, xx, yy, zz)
    stVal = chebfun3.txm(chebfun3.txm(chebfun3.txm(fCore, ml.ml_get(fCols, x, ml.ML_COLON), 1), ml.ml_get(fRows, y, ml.ML_COLON), 2), ml.ml_get(fTubes, z, ml.ML_COLON), 3)
    err = ml.norm(ml.ml_sub(ml.ml_get(stVal, ml.ML_COLON), ml.ml_get(fVals, ml.ML_COLON)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(err, tol), 2)
    core = ml.ml_dispatch('tucker', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(fCore, ml.ML_COLON), ml.ml_get(core, ml.ML_COLON))), tol), 3)
    return pass_
