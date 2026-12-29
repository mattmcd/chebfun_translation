"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_fevalm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_fevalm(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    ml.rng(2016)
    f = diskfun()
    t = ml.ml_mtimes(ml.pi, ml.ml_sub(ml.ml_mtimes(2, ml.rand(5, 1)), 1))
    r = ml.ml_sub(ml.ml_mtimes(2, ml.rand(5, 1)), 1)
    B = ml.ml_dispatch('fevalm', f, t, r)
    pass_ = ml.ml_set_cow(pass_, ml.isempty(B), 1)
    f = diskfun(ml.ml_anon((lambda t, r: ml.ml_times(r, ml.sin(t))), '@(t,r)r.*sin(t)'), 'polar')
    t = ml.ml_mtimes(ml.pi, ml.ml_sub(ml.ml_mtimes(2, ml.rand(5, 1)), 1))
    r = ml.rand(5, 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, t, r)
    tt = _out_0
    rr = _out_1
    A = ml.feval(f, tt, rr, 'polar')
    B = ml.ml_dispatch('fevalm', f, t, r)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, B)), tol), 2)
    f = diskfun(ml.ml_anon((lambda t, r: ml.exp(ml.ml_neg(ml.ml_power(r, 2)))), '@(t,r)exp(-r.^2)'), 'polar')
    t = ml.ml_mtimes(ml.pi, ml.ml_sub(ml.ml_mtimes(2, ml.rand(5, 1)), 1))
    r = ml.rand(5, 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, t, r)
    tt = _out_0
    rr = _out_1
    A = ml.feval(f, tt, rr, 'polar')
    B = ml.ml_dispatch('fevalm', f, t, r)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, B)), tol), 3)
    return pass_
