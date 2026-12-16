"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_lebesgue.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
lebesgue = LazySymbol('chebfun_target.translated.lebesgue', 'lebesgue')
legpts = LazySymbol('chebfun_target.translated.legpts', 'legpts')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_lebesgue(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    xk = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_getfield(pref, 'chebfuneps')
    _out_0, _out_1 = ml.ml_call_nargout(2, lebesgue, chebpts(3))
    L = _out_0
    C = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(C, ml.ml_mrdivide(5, 4))), ml.ml_mtimes(10, tol)), 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, lebesgue, legpts(3), ml.ml_horzcat(ml.ml_neg(1), 1))
    L = _out_0
    C = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(C, ml.ml_mrdivide(7, 3))), ml.ml_mtimes(11, tol)), 2)
    _out_0, _out_1 = ml.ml_call_nargout(2, lebesgue, ml.linspace(5, 9, 3), 5, 9)
    L = _out_0
    C = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(C, ml.ml_mrdivide(5, 4))), ml.ml_mtimes(10, tol)), 3)
    L = lebesgue(ml.ml_horzcat(1, 2), ml.ml_horzcat(0, 7))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(L, ml.inf), 11)), ml.ml_mtimes(100, tol)), 4)
    _out_0, _out_1 = ml.ml_call_nargout(2, lebesgue, ml.ml_horzcat(ml.ml_neg(1), 0, 1), ml.ml_horzcat(ml.ml_neg(1), 2))
    L = _out_0
    C = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_horzcat(7, 7), ml.ml_horzcat(C, ml.max(L))), ml.inf), ml.ml_mtimes(100, tol)), 5)
    s = ml.linspace(0.25, 1, 17)
    s = ml.ml_horzcat(ml.ml_neg(s), s)
    _out_0, _out_1 = ml.ml_call_nargout(2, lebesgue, s)
    L = _out_0
    C = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_gt(ml.min(L), 0.999), 6)
    if ml.ml_bool(ml.isa(pref.tech(), 'chebtech')):
        f = lebesgue(ml.linspace(ml.ml_neg(1), 1, 40))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.length(f), 1560), 7)
    else:
        pass_ = ml.ml_set(pass_, ml.true, 7)
    _out_0, _out_1 = ml.ml_call_nargout(2, lebesgue, trigpts(3), 'trig')
    L = _out_0
    C = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(C, ml.ml_mrdivide(5, 3))), ml.ml_mtimes(10, tol)), 8)
    xk = ml.linspace(ml.ml_neg(ml.pi), ml.pi, 4)
    xk = ml.ml_set(xk, ml.ml_empty(), ml.ml_end(xk, 0, 1))
    _out_0, _out_1 = ml.ml_call_nargout(2, lebesgue, xk, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
    L = _out_0
    C = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(C, ml.ml_mrdivide(5, 3))), ml.ml_mtimes(10, tol)), 9)
    _out_0, _out_1 = ml.ml_call_nargout(2, lebesgue, ml.linspace(ml.ml_neg(ml.pi), ml.pi, 4), ml.ml_neg(ml.pi), ml.pi, 'trig')
    L = _out_0
    C = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(C, ml.ml_mrdivide(5, 3))), ml.ml_mtimes(10, tol)), 10)
    try:
        pass_ = ml.ml_set(pass_, ml.false, 11)
        lebesgue(trigpts(4), 'trig')
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:lebesgue:trigLebesgue:evenLengthGrid'), 11)
    return pass_
