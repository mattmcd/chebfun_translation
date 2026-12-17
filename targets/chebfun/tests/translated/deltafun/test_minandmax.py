"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_minandmax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_minandmax(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    d = deltafun()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, d)
    vals = _out_0
    pos = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isempty(vals)) and ml.ml_bool(ml.isempty(pos))), 1)
    f = fun.constructor((lambda x: ml.exp(x)))
    mag = ml.ml_vertcat(ml.ml_horzcat(1, 2, 3, 4, 5), ml.randn(1, 5))
    loc = ml.sort(ml.rand(1, 5))
    d = deltafun(f, ml.struct('deltaMag', mag, 'deltaLoc', loc))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, d)
    vals = _out_0
    pos = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(vals, 1), ml.exp(ml.ml_neg(1))), ml.inf), tol), 2)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isinf(ml.ml_get(vals, 2))) and ml.ml_bool(ml.ml_gt(ml.ml_get(vals, 2), 0))), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(pos, 1), ml.ml_neg(1)), ml.inf), tol), 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(pos, 2), ml.ml_get(loc, 1)), ml.inf), tol), 5)
    mag = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(2), ml.ml_neg(3), ml.ml_neg(4), ml.ml_neg(5)), ml.rand(1, 5))
    loc = ml.sort(ml.rand(1, 5))
    d = deltafun(f, ml.struct('deltaMag', mag, 'deltaLoc', loc))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, d)
    vals = _out_0
    pos = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isinf(ml.ml_get(vals, 1))) and ml.ml_bool(ml.ml_lt(ml.ml_get(vals, 1), 0))), 6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(vals, 2), ml.exp(1)), ml.inf), tol), 7)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(pos, 1), ml.ml_get(loc, 1)), ml.inf), tol), 8)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(pos, 2), 1), ml.inf), tol), 9)
    mag = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_neg(3), ml.ml_neg(4), 5), ml.rand(1, 5))
    loc = ml.sort(ml.rand(1, 5))
    d = deltafun(f, ml.struct('deltaMag', mag, 'deltaLoc', loc))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, d)
    vals = _out_0
    pos = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isinf(ml.ml_get(vals, 1))) and ml.ml_bool(ml.ml_lt(ml.ml_get(vals, 1), 0))), 10)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isinf(ml.ml_get(vals, 2))) and ml.ml_bool(ml.ml_gt(ml.ml_get(vals, 2), 0))), 11)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(pos, 1), ml.ml_get(loc, 1)), ml.inf), tol), 12)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(pos, 2), ml.ml_get(loc, 2)), ml.inf), tol), 13)
    return pass_
