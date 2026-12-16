"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_tweakDomain.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_tweakDomain(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, test, ml.ml_horzcat(ml.ml_add(ml.ml_neg(1), ml.eps), 1), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    df = _out_0
    dg = _out_1
    j = _out_2
    k = _out_3
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(df, dg))) and ml.ml_bool(ml.ml_eq(j, 1)))) and ml.ml_bool(ml.ml_eq(k, 1))), 1)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, test, ml.ml_horzcat(ml.ml_neg(1), 1), ml.ml_horzcat(ml.ml_neg(1), ml.ml_add(1, ml.eps)), pref)
    df = _out_0
    dg = _out_1
    j = _out_2
    k = _out_3
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(df, dg))) and ml.ml_bool(ml.ml_eq(j, 2)))) and ml.ml_bool(ml.ml_eq(k, 2))), 2)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, test, ml.ml_horzcat(ml.ml_neg(1), 0, 1), ml.ml_horzcat(ml.ml_neg(1), ml.eps, 1), pref)
    df = _out_0
    dg = _out_1
    j = _out_2
    k = _out_3
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(df, dg))) and ml.ml_bool(ml.ml_eq(j, 2)))) and ml.ml_bool(ml.ml_eq(k, 2))), 3)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, test, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), ml.ml_horzcat(ml.ml_neg(1), ml.eps, 1), pref)
    df = _out_0
    dg = _out_1
    j = _out_2
    k = _out_3
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(dg, ml.ml_horzcat(ml.ml_neg(1), 0, 1)))) and ml.ml_bool(ml.ml_eq(j, 3)))) and ml.ml_bool(ml.ml_eq(k, 2))), 4)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, test, ml.ml_horzcat(ml.ml_neg(1), ml.ml_add(0.5, ml.eps), 1), ml.ml_horzcat(ml.ml_neg(1), ml.ml_sub(0.5, ml.eps), 1), pref)
    df = _out_0
    dg = _out_1
    j = _out_2
    k = _out_3
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(df, dg))) and ml.ml_bool(ml.ml_eq(j, 2)))) and ml.ml_bool(ml.ml_eq(k, 2))), 5)
    a = ml.ml_horzcat(ml.ml_sub(ml.ml_neg(1), ml.eps), ml.ml_neg(0.5), ml.ml_add(ml.ml_neg(0.2), ml.eps), ml.eps, 0.4, 0.7, 1)
    b = ml.ml_horzcat(ml.ml_neg(1), ml.ml_add(ml.ml_neg(0.2), ml.eps), ml.eps, ml.ml_add(0.4, ml.ml_mtimes(2, ml.eps)), 0.5, ml.ml_add(1, ml.eps))
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, test, a, b, pref)
    df = _out_0
    dg = _out_1
    j = _out_2
    k = _out_3
    df2 = ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), ml.ml_add(ml.ml_neg(0.2), ml.eps), ml.eps, ml.ml_add(0.4, ml.eps), 0.7, 1)
    dg2 = ml.ml_horzcat(ml.ml_neg(1), ml.ml_add(ml.ml_neg(0.2), ml.eps), ml.eps, ml.ml_add(0.4, ml.eps), 0.5, 1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(df, df2))) and ml.ml_bool(ml.all(ml.ml_eq(dg, dg2))))) and ml.ml_bool(ml.all(ml.ml_eq(j, ml.ml_horzcat(1, 5, 7)))))) and ml.ml_bool(ml.all(ml.ml_eq(k, ml.ml_horzcat(1, 4, 6))))), 6)
    return pass_

def test(df: Any = _UNSET, dg: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        j = ml.ml_empty()
        k = ml.ml_empty()
        f = chebfun(1, df, pref)
        g = chebfun(1, dg, pref)
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tweakDomain', f, g)
        f = _out_0
        g = _out_1
        j = _out_2
        k = _out_3
        df = ml.ml_getfield(f, 'domain')
        dg = ml.ml_getfield(g, 'domain')
        return ml.ml_return_n(_nargout, df, dg, j, k)
