"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_get.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_get(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(1, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), z)))), '@(x,y,z)1+sin(pi*x.*y)+sin(pi*x.*z)'))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
    C = _out_0
    D = _out_1
    R = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, ml.pi), ml.ml_getfield(f, 'domain'))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(C, ml.ml_getfield(f, 'cols'))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(R, ml.ml_getfield(f, 'rows'))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_rdivide(1, ml.diag(D)), ml.ml_getfield(f, 'pivotValues'))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(ml.ml_getfield(f, 'pivotLocations')), ml.ml_horzcat(ml.length(f), 2))), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_and(ml.ml_getfield(f, 'nonZeroPoles'), ml.ml_gt(ml.abs(ml.ml_get(f, 0, 0, 1)), tol)), j)
    return pass_
