"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_fevalm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_fevalm(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    ml.rng(2016)
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = chebfun2()
    s = ml.ml_sub(ml.ml_mtimes(2, ml.rand(5, 1)), 1)
    t = ml.ml_sub(ml.ml_mtimes(2, ml.rand(5, 1)), 1)
    B = ml.ml_dispatch('fevalm', f, s, t)
    pass_ = ml.ml_set_cow(pass_, ml.isempty(B), 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    s = ml.ml_sub(ml.ml_mtimes(2, ml.rand(5, 1)), 1)
    t = ml.ml_sub(ml.ml_mtimes(2, ml.rand(5, 1)), 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, s, t)
    ss = _out_0
    tt = _out_1
    A = ml.feval(f, ss, tt)
    B = ml.ml_dispatch('fevalm', f, s, t)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, B)), tol), 2)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_sub(y, 0.1))), '@(x,y)cos(y-.1)'))
    s = ml.ml_sub(ml.ml_mtimes(2, ml.rand(5, 1)), 1)
    t = ml.ml_sub(ml.ml_mtimes(2, ml.rand(5, 1)), 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, s, t)
    ss = _out_0
    tt = _out_1
    A = ml.feval(f, ss, tt)
    B = ml.ml_dispatch('fevalm', f, s, t)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, B)), tol), 3)
    f = chebfun2(ml.ml_anon((lambda z: ml.cos(z)), '@(z)cos(z)'))
    s = ml.ml_sub(ml.ml_mtimes(2, ml.rand(6, 1)), 1)
    t = ml.ml_sub(ml.ml_mtimes(2, ml.rand(6, 1)), 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, s, t)
    ss = _out_0
    tt = _out_1
    A = ml.feval(f, ss, tt)
    B = ml.ml_dispatch('fevalm', f, s, t)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, B)), tol), 4)
    return pass_
