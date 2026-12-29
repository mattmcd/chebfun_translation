"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_cdr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cdr(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    x = ml.ml_ctranspose(ml.linspace(ml.ml_neg(1), 1))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x)
    xx = _out_0
    yy = _out_1
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
    C = _out_0
    D = _out_1
    R = _out_2
    err = ml.norm(ml.ml_sub(ml.ml_get(f, xx, yy), ml.ml_mtimes(ml.ml_mtimes(ml.ml_get(C, x, ml.ML_COLON), D), ml.ml_transpose(ml.ml_get(R, x, ml.ML_COLON)))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(err, tol), j)
    j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'), ml.ml_horzcat(ml.ml_neg(3), 4, ml.ml_neg(1), 10))
    x = ml.ml_ctranspose(ml.linspace(ml.ml_neg(3), 4))
    y = ml.ml_ctranspose(ml.linspace(ml.ml_neg(1), 10))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    xx = _out_0
    yy = _out_1
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
    C = _out_0
    D = _out_1
    R = _out_2
    err = ml.norm(ml.ml_sub(ml.ml_get(f, xx, yy), ml.ml_mtimes(ml.ml_mtimes(ml.ml_get(C, y, ml.ML_COLON), D), ml.ml_transpose(ml.ml_get(R, x, ml.ML_COLON)))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(err, tol), j)
    j = ml.ml_add(j, 1)
    d = ml.ml_dispatch('cdr', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diag(D), ml.ml_get(d, ml.ML_COLON))), tol), j)
    j = ml.ml_add(j, 1)
    return pass_
