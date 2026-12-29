"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_hosvd.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_hosvd(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(x, z), ml.ml_times(ml.ml_power(x, 2), y))), '@(x,y,z)x.*z+x.^2.*y'), ml.ml_horzcat(0, 1, 0, 1, 0, 1))
    sv = ml.ml_dispatch('hosvd', f)
    exactsv1 = ml.ml_vertcat(ml.sqrt(ml.ml_add(ml.ml_mrdivide(109, 720), ml.ml_mrdivide(ml.sqrt(46), 45))), ml.sqrt(ml.ml_sub(ml.ml_mrdivide(109, 720), ml.ml_mrdivide(ml.sqrt(46), 45))))
    exactsv2 = ml.ml_vertcat(ml.sqrt(ml.ml_add(ml.ml_mrdivide(109, 720), ml.ml_mrdivide(ml.sqrt(2899), 360))), ml.sqrt(ml.ml_sub(ml.ml_mrdivide(109, 720), ml.ml_mrdivide(ml.sqrt(2899), 360))))
    exactsv3 = exactsv2
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(sv, 1), exactsv1)), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(sv, 2), exactsv2)), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(sv, 3), exactsv3)), tol), 3)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(x, z), ml.ml_times(ml.ml_power(x, 2), y))), '@(x,y,z)x.*z+x.^2.*y'))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'hosvd', f)
    sv = _out_0
    g = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.squeeze(ml.ml_times(ml.ml_get(ml.ml_getfield(g, 'core', False), 1, ml.ML_COLON, ml.ML_COLON), ml.ml_get(ml.ml_getfield(g, 'core', False), 2, ml.ML_COLON, ml.ML_COLON)))), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.squeeze(ml.ml_times(ml.ml_get(ml.ml_getfield(g, 'core', False), ml.ML_COLON, 1, ml.ML_COLON), ml.ml_get(ml.ml_getfield(g, 'core', False), ml.ML_COLON, 2, ml.ML_COLON)))), tol), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_times(ml.ml_get(ml.ml_getfield(g, 'core', False), ml.ML_COLON, ml.ML_COLON, 1), ml.ml_get(ml.ml_getfield(g, 'core', False), ml.ML_COLON, ml.ML_COLON, 2))), tol), 6)
    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, ml.ml_dispatch, 'hosvd', f)
    sv = _out_0
    Score = _out_1
    Scols = _out_2
    Srows = _out_3
    Stubes = _out_4
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.squeeze(ml.ml_times(ml.ml_get(Score, 1, ml.ML_COLON, ml.ML_COLON), ml.ml_get(Score, 2, ml.ML_COLON, ml.ML_COLON)))), tol), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.squeeze(ml.ml_times(ml.ml_get(Score, ml.ML_COLON, 1, ml.ML_COLON), ml.ml_get(Score, ml.ML_COLON, 2, ml.ML_COLON)))), tol), 8)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_times(ml.ml_get(Score, ml.ML_COLON, ml.ML_COLON, 1), ml.ml_get(Score, ml.ML_COLON, ml.ML_COLON, 2))), tol), 9)
    return pass_
