"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_happinessCheck.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_happinessCheck(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    p = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    inputPref = pref
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        pref = inputPref
        tol = ml.ml_mtimes(10, ml.ml_getfield(pref, 'chebfuneps'))
        x = testclass.chebpts(33)
        f = (lambda x: ml.sin(x))
        g = testclass.make(ml.ml_get(f, x))
        values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', g, f, values, ml.ml_empty(), pref)
        ishappy = _out_0
        tail = _out_1
        pass_ = ml.ml_set(pass_, ml.ml_eq(tail, 14), n, 1)
        pass_ = ml.ml_set(pass_, ishappy, n, 2)
        f = (lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x)))
        g = testclass.make(ml.ml_get(f, x))
        values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', g, f, values, ml.ml_empty(), pref)
        ishappy = _out_0
        tail = _out_1
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(tail, 15)), 2), n, 3)
        pass_ = ml.ml_set(pass_, ishappy, n, 4)
        k = 32
        m = ml.ml_mrdivide(k, 2)
        x = testclass.chebpts(ml.ml_add(k, 1))
        f = (lambda k=k, m=m: (lambda x: ml.cos(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, k), m), ml.acos(x)))))()
        pref = ml.ml_setfield(pref, 'sampleTest', 0)
        g = testclass.make(ml.ml_get(f, x))
        values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', g, f, values, ml.ml_empty(), pref)
        ishappy = _out_0
        tail = _out_1
        if ml.ml_bool(ml.ml_eq(n, 1)):
            pass_ = ml.ml_set(pass_, (ml.ml_bool(ishappy) and ml.ml_bool(ml.ml_eq(tail, 15))), n, 5)
        else:
            pass_ = ml.ml_set(pass_, (ml.ml_bool(ishappy) and ml.ml_bool(ml.ml_eq(tail, 17))), n, 5)
        pref = ml.ml_setfield(pref, 'sampleTest', 1)
        g = testclass.make(ml.ml_get(f, x))
        values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', g, f, values, ml.ml_empty(), pref)
        ishappy = _out_0
        tail = _out_1
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ishappy)) and ml.ml_bool(ml.ml_eq(tail, 33))), n, 6)
        pref = ml.ml_setfield(pref, 'chebfuneps', ml.ml_mpower(2, ml.ml_neg(52)))
        pref = ml.ml_setfield(pref, 'happinessCheck', 'strict')
        f = (lambda x: ml.sin(ml.ml_mtimes(10, ml.ml_sub(x, 0.1))))
        g1 = testclass.make(ml.ml_get(f, testclass.chebpts(39)))
        values1 = g1.coeffs2vals(ml.ml_getfield(g1, 'coeffs'))
        ishappy1 = ml.ml_dispatch('happinessCheck', g1, f, values1, ml.ml_empty(), pref)
        g2 = testclass.make(ml.ml_get(f, testclass.chebpts(41)))
        values2 = g2.coeffs2vals(ml.ml_getfield(g2, 'coeffs'))
        ishappy2 = ml.ml_dispatch('happinessCheck', g2, f, values2, ml.ml_empty(), pref)
        pref = ml.ml_setfield(pref, 'happinessCheck', 'classic')
        ishappy3 = ml.ml_dispatch('happinessCheck', g1, f, values1, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_not(ishappy1)) and ml.ml_bool(ishappy2))) and ml.ml_bool(ishappy3)), n, 7)
        pref = ml.ml_setfield(pref, 'chebfuneps', ml.ml_mpower(2, ml.ml_neg(52)))
        pref = ml.ml_setfield(pref, 'happinessCheck', 'strict')
        f = (lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(10, ml.ml_sub(x, 0.1))), ml.exp(x)))
        g1 = testclass.make(ml.ml_get(f, testclass.chebpts(39)))
        values1 = g1.coeffs2vals(ml.ml_getfield(g1, 'coeffs'))
        ishappy1 = ml.ml_dispatch('happinessCheck', g1, f, values1, ml.ml_empty(), pref)
        g2 = testclass.make(ml.ml_get(f, testclass.chebpts(41)))
        values2 = g2.coeffs2vals(ml.ml_getfield(g2, 'coeffs'))
        ishappy2 = ml.ml_dispatch('happinessCheck', g2, f, values2, ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ishappy1)) and ml.ml_bool(ishappy2)), n, 8)
        p = pref
        p = ml.ml_setfield(p, 'happinessCheck', (lambda *_a: ml.ml_dispatch('classicCheck', *_a)))
        f1 = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), ml.ml_empty(), p)
        p = ml.ml_setfield(p, 'happinessCheck', (lambda *_a: ml.ml_dispatch('plateauCheck', *_a)))
        f2 = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), ml.ml_empty(), p)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(f1, f2)), ml.ml_mtimes(10, ml.eps)), n, 9)
    return pass_
