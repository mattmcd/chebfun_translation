"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_withoutAD.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_withoutAD(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    state = ml.warning()
    ml.warning('off', 'all')
    N = chebop2()
    N = ml.ml_setfield(N, 'domain', ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    N = ml.ml_setfield(N, 'U', ml.ml_vertcat(ml.ml_horzcat(500, 1), ml.ml_horzcat(0, 0), ml.ml_horzcat(1, 0)))
    N = ml.ml_setfield(N, 'S', ml.ml_vertcat(ml.ml_horzcat(1, 0), ml.ml_horzcat(0, 1)))
    N = ml.ml_setfield(N, 'V', ml.ml_vertcat(ml.ml_horzcat(1, 500), ml.ml_horzcat(0, 0), ml.ml_horzcat(0, 1)))
    N = ml.ml_setfield(N, 'lbc', 1)
    N = ml.ml_setfield(N, 'rbc', 1)
    N = ml.ml_setfield(N, 'ubc', 1)
    N = ml.ml_setfield(N, 'dbc', 1)
    N = ml.ml_setfield(N, 'xorder', 2)
    N = ml.ml_setfield(N, 'yorder', 2)
    u = ml.ml_mldivide(N, 0)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.ml_add(ml.ml_dispatch('diffx', u, 2), ml.ml_dispatch('diffy', u, 2)), ml.ml_mtimes(1000, u))), '@(u)diffx(u,2)+diffy(u,2)+1000*u'))
    N = ml.ml_setfield(N, 'lbc', 1)
    N = ml.ml_setfield(N, 'rbc', 1)
    N = ml.ml_setfield(N, 'ubc', 1)
    N = ml.ml_setfield(N, 'dbc', 1)
    exact = ml.ml_mldivide(N, 0)
    x = ml.linspace(ml.ml_neg(1), 1, 1000)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x)
    xx = _out_0
    yy = _out_1
    A = ml.abs(ml.ml_sub(ml.ml_get(u, xx, yy), ml.ml_get(exact, xx, yy)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.ml_get(A, ml.ML_COLON)), ml.ml_mtimes(20000, tol)), 1)
    x = chebfun(ml.ml_anon((lambda x: x), '@(x)x'))
    exact = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_mtimes(3, ml.ml_power(y, 2)), ml.ml_power(x, 3))), '@(x,y)3*y.^2+x.^3'))
    N = chebop2()
    N = ml.ml_setfield(N, 'domain', ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    N = ml.ml_setfield(N, 'U', ml.ml_cell((0, 1), (0, 0), (1, 0)))
    N = ml.ml_setfield(N, 'S', ml.ml_vertcat(ml.ml_horzcat(1, 0), ml.ml_horzcat(0, 1)))
    N = ml.ml_setfield(N, 'V', ml.ml_cell((ml.ml_neg(x), 0), (0, 0), (0, 1)))
    N = ml.ml_setfield(N, 'lbc', ml.ml_get(exact, ml.ml_neg(1), ml.ML_COLON))
    N = ml.ml_setfield(N, 'rbc', ml.ml_get(exact, 1, ml.ML_COLON))
    N = ml.ml_setfield(N, 'ubc', ml.ml_get(exact, ml.ML_COLON, 1))
    N = ml.ml_setfield(N, 'dbc', ml.ml_get(exact, ml.ML_COLON, ml.ml_neg(1)))
    N = ml.ml_setfield(N, 'xorder', 2)
    N = ml.ml_setfield(N, 'yorder', 2)
    u = ml.ml_mldivide(N, 0)
    x = ml.linspace(ml.ml_neg(1), 1, 1000)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x)
    xx = _out_0
    yy = _out_1
    A = ml.abs(ml.ml_sub(ml.ml_get(u, xx, yy), ml.ml_get(exact, xx, yy)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.ml_get(A, ml.ML_COLON)), tol), 2)
    ml.warning(state)
    return pass_
