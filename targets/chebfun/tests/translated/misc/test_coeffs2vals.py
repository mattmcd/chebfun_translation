"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_coeffs2vals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcoeffs2chebvals = LazySymbol('chebfun_target.translated.chebcoeffs2chebvals', 'chebcoeffs2chebvals')
chebcoeffs2legcoeffs = LazySymbol('chebfun_target.translated.chebcoeffs2legcoeffs', 'chebcoeffs2legcoeffs')
chebcoeffs2legvals = LazySymbol('chebfun_target.translated.chebcoeffs2legvals', 'chebcoeffs2legvals')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
chebvals2chebcoeffs = LazySymbol('chebfun_target.translated.chebvals2chebcoeffs', 'chebvals2chebcoeffs')
chebvals2chebvals = LazySymbol('chebfun_target.translated.chebvals2chebvals', 'chebvals2chebvals')
chebvals2legcoeffs = LazySymbol('chebfun_target.translated.chebvals2legcoeffs', 'chebvals2legcoeffs')
chebvals2legvals = LazySymbol('chebfun_target.translated.chebvals2legvals', 'chebvals2legvals')
legcoeffs2chebcoeffs = LazySymbol('chebfun_target.translated.legcoeffs2chebcoeffs', 'legcoeffs2chebcoeffs')
legcoeffs2chebvals = LazySymbol('chebfun_target.translated.legcoeffs2chebvals', 'legcoeffs2chebvals')
legcoeffs2legvals = LazySymbol('chebfun_target.translated.legcoeffs2legvals', 'legcoeffs2legvals')
legpts = LazySymbol('chebfun_target.translated.legpts', 'legpts')
legvals2chebcoeffs = LazySymbol('chebfun_target.translated.legvals2chebcoeffs', 'legvals2chebcoeffs')
legvals2chebvals = LazySymbol('chebfun_target.translated.legvals2chebvals', 'legvals2chebvals')
legvals2legcoeffs = LazySymbol('chebfun_target.translated.legvals2legcoeffs', 'legvals2legcoeffs')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_coeffs2vals(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.eps)
    f = chebfun(ml.exp, pref)
    N = ml.length(f)
    c_leg = ml.ml_dispatch('legcoeffs', f)
    c_cheb = ml.chebcoeffs(f)
    v_leg = ml.ml_get(f, legpts(N))
    v_cheb1 = ml.ml_get(f, chebpts(N, 1))
    v_cheb2 = ml.ml_get(f, chebpts(N, 2))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c_leg, chebcoeffs2legcoeffs(c_cheb)), ml.inf), tol), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c_leg, legvals2legcoeffs(v_leg)), ml.inf), tol), 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c_leg, chebvals2legcoeffs(v_cheb1, 1)), ml.inf), tol), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c_leg, chebvals2legcoeffs(v_cheb2, 2)), ml.inf), tol), 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c_cheb, legcoeffs2chebcoeffs(c_leg)), ml.inf), tol), 5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c_cheb, legvals2chebcoeffs(v_leg)), ml.inf), tol), 6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c_cheb, chebvals2chebcoeffs(v_cheb1, 1)), ml.inf), tol), 7)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c_cheb, chebvals2chebcoeffs(v_cheb2, 2)), ml.inf), tol), 8)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v_leg, legcoeffs2legvals(c_leg)), ml.inf), tol), 9)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v_leg, chebcoeffs2legvals(c_cheb)), ml.inf), tol), 10)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v_leg, chebvals2legvals(v_cheb1, 1)), ml.inf), tol), 11)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v_leg, chebvals2legvals(v_cheb2, 2)), ml.inf), tol), 12)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v_cheb1, legcoeffs2chebvals(c_leg, 1)), ml.inf), tol), 13)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v_cheb1, chebcoeffs2chebvals(c_cheb, 1)), ml.inf), tol), 14)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v_cheb1, legvals2chebvals(v_leg, 1)), ml.inf), tol), 15)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v_cheb1, chebvals2chebvals(v_cheb2, 2, 1)), ml.inf), tol), 16)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v_cheb2, legcoeffs2chebvals(c_leg, 2)), ml.inf), tol), 17)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v_cheb2, chebcoeffs2chebvals(c_cheb, 2)), ml.inf), tol), 18)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v_cheb2, legvals2chebvals(v_leg, 2)), ml.inf), tol), 19)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v_cheb2, chebvals2chebvals(v_cheb1, 1, 2)), ml.inf), tol), 20)
    return pass_
