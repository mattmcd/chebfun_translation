"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_backwardsWaveEquation.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_backwardsWaveEquation(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    d = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, 1)
    exact = chebfun2(ml.ml_anon((lambda x, t: ml.sin(ml.ml_add(x, t))), '@(x,t)sin(x+t)'), d)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_sub(ml.diff(u, 2, 1), ml.diff(u, 2, 2))), '@(u)diff(u,2,1)-diff(u,2,2)'), d)
    N = ml.ml_setfield(N, 'lbc', ml.ml_anon((lambda t: ml.sin(ml.ml_add(ml.ml_neg(ml.pi), t))), '@(t)sin(-pi+t)'))
    N = ml.ml_setfield(N, 'rbc', ml.ml_anon((lambda t: ml.sin(ml.ml_add(ml.pi, t))), '@(t)sin(pi+t)'))
    N = ml.ml_setfield(N, 'ubc', ml.ml_anon((lambda x, u: ml.ml_vertcat(ml.ml_sub(u, ml.sin(ml.ml_add(x, 1))), ml.ml_sub(ml.diff(u), ml.cos(ml.ml_add(x, 1))))), '@(x,u)[u-sin(x+1);diff(u)-cos(x+1)]'))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(10, tol)), 1)
    return pass_
