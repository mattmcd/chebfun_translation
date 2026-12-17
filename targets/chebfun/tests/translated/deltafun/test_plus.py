"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plus(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    data1 = ml.ml_empty()
    data2 = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    a = ml.ml_neg(4)
    b = 4
    proximityTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'proximityTol')
    deltaTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    f1 = fun.constructor((lambda x: ml.sin(x)), ml.struct('domain', ml.ml_horzcat(a, b)))
    d1 = ml.ml_mtimes(0.9, ml.ml_add(a, ml.ml_mtimes(ml.ml_sub(b, a), ml.rand(3, 3))))
    l1 = ml.ml_mtimes(0.9, ml.ml_add(a, ml.ml_mtimes(ml.ml_sub(b, a), ml.rand(1, 3))))
    f2 = fun.constructor((lambda x: ml.cos(x)), ml.struct('domain', ml.ml_horzcat(a, b)))
    d2 = ml.ml_mtimes(0.9, ml.ml_add(a, ml.ml_mtimes(ml.ml_sub(b, a), ml.rand(3, 3))))
    l2 = ml.ml_mtimes(0.9, ml.ml_add(a, ml.ml_mtimes(ml.ml_sub(b, a), ml.rand(1, 3))))
    df1 = deltafun(f1, ml.struct('deltaMag', d1, 'deltaLoc', l1))
    df2 = deltafun(f2, ml.struct('deltaMag', d2, 'deltaLoc', l1))
    pass_ = ml.ml_set(pass_, ml.isempty(ml.ml_add(deltafun(), deltafun())), 1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isempty(ml.ml_add(deltafun(), df1))) and ml.ml_bool(ml.isempty(ml.ml_add(df1, deltafun())))), 2)
    s = ml.ml_add(df1, df2)
    A = ml.ml_add(d1, d2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, l1)
    l1 = _out_0
    idx = _out_1
    A = ml.ml_get(A, ml.ML_COLON, idx)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_getfield(s, 'deltaMag'), A), ml.inf), 0)) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_getfield(s, 'deltaLoc'), ml.sort(l1)), ml.inf), 0)))) and ml.ml_bool(ml.ml_dispatch('iszero', ml.ml_sub(ml.ml_add(f1, f2), ml.ml_getfield(s, 'funPart'))))), 3)
    l = ml.rand(1, 5)
    d = ml.rand(3, 5)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, l)
    sl = _out_0
    idx = _out_1
    A = ml.ml_get(d, ml.ML_COLON, idx)
    s = ml.ml_add(deltafun(f1, ml.struct('deltaMag', d, 'deltaLoc', l)), deltafun(f1, ml.struct('deltaMag', A, 'deltaLoc', sl)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_getfield(s, 'deltaMag'), ml.ml_mtimes(2, A)), ml.inf), 0)) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_getfield(s, 'deltaLoc'), sl), ml.inf), 0)))) and ml.ml_bool(ml.ml_dispatch('iszero', ml.ml_sub(ml.ml_mtimes(2, f1), ml.ml_getfield(s, 'funPart'))))), 4)
    data1 = ml.ml_setfield(data1, 'deltaMag', ml.ml_horzcat(1, 2, 3, 4))
    data1 = ml.ml_setfield(data1, 'deltaLoc', ml.ml_horzcat(ml.ml_neg(0.25), 0.5, ml.ml_neg(0.5), ml.ml_neg(0.8)))
    df1 = deltafun(f1, data1)
    data2 = ml.ml_setfield(data2, 'deltaMag', ml.ml_horzcat(1, 2, 3, 4))
    data2 = ml.ml_setfield(data2, 'deltaLoc', ml.ml_horzcat(ml.ml_neg(0.25), 0.6, ml.ml_neg(0.5), ml.ml_neg(0.7)))
    df2 = deltafun(f2, data2)
    s = ml.ml_add(df1, df2)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_getfield(s, 'deltaLoc'), ml.ml_horzcat(ml.ml_neg(0.8), ml.ml_neg(0.7), ml.ml_neg(0.5), ml.ml_neg(0.25), 0.5, 0.6)), ml.inf), 0)) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_getfield(s, 'deltaMag'), ml.ml_horzcat(4, 4, 6, 2, 2, 2)), ml.inf), 0))), 5)
    return pass_
