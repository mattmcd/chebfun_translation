"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_turbo.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_turbo(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    c_ex1 = ml.ml_empty()
    c_ex2 = ml.ml_empty()
    c_exact = ml.ml_empty()
    prefTurbo = ml.ml_empty()
    prefTurboFixed = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    prefTurbo = pref
    prefTurbo = ml.ml_setfield(prefTurbo, 'useTurbo', ml.true)
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f_plain = testclass.make(ml.exp, ml.ml_empty(), pref)
        f_turbo = testclass.make(ml.exp, ml.ml_empty(), prefTurbo)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f_turbo), ml.ml_mtimes(2, ml.length(f_plain))), n, 1)
        pass_ = ml.ml_set(pass_, ml.isreal(f_turbo), n, 2)
        rho = ml.ml_mpower(ml.exp(ml.ml_mrdivide(ml.abs(ml.log(ml.eps)), ml.length(f_plain))), ml.ml_mrdivide(2, 3))
        k = ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(ml.length(f_turbo), 1), 1))
        c_turbo = ml.ml_getfield(f_turbo, 'coeffs')
        c_exact = ml.ml_mtimes(2, ml.besseli(k, 1))
        c_exact = ml.ml_set(c_exact, ml.ml_mrdivide(ml.ml_get(c_exact, 1), 2), 1)
        err = ml.abs(ml.ml_sub(c_turbo, c_exact))
        tol = ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_power(rho, ml.ml_neg(k)))
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(err, tol)), n, 3)
        f_plain = testclass.make((lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_rdivide(1, ml.ml_add(x, 5)))), ml.ml_empty(), pref)
        f_turbo = testclass.make((lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_rdivide(1, ml.ml_add(x, 5)))), ml.ml_empty(), prefTurbo)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f_turbo), ml.ml_mtimes(2, ml.length(f_plain))), n, 4)
        pass_ = ml.ml_set(pass_, ml.isreal(f_turbo), n, 5)
        rho = ml.ml_mpower(ml.exp(ml.ml_mrdivide(ml.abs(ml.log(ml.eps)), ml.length(f_plain))), ml.ml_mrdivide(2, 3))
        k = ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(ml.length(f_turbo), 1), 1))
        c_turbo = ml.ml_getfield(f_turbo, 'coeffs')
        c_ex1 = ml.ml_mtimes(2, ml.besseli(k, 1))
        c_ex1 = ml.ml_set(c_ex1, ml.ml_mrdivide(ml.ml_get(c_ex1, 1), 2), 1)
        c_ex2 = ml.ml_rdivide(ml.ml_mtimes(ml.ml_mrdivide(1, ml.sqrt(6)), ml.ml_power(ml.ml_neg(1), k)), ml.ml_power(ml.ml_add(5, ml.sqrt(24)), k))
        c_ex2 = ml.ml_set(c_ex2, ml.ml_mrdivide(1, ml.ml_mtimes(2, ml.sqrt(6))), 1)
        c_exact = ml.ml_horzcat(c_ex1, c_ex2)
        err = ml.abs(ml.ml_sub(c_turbo, c_exact))
        tol = ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_power(rho, ml.ml_neg(k)))
        pass_ = ml.ml_set(pass_, ml.all(ml.all(ml.bsxfun(ml.ml_lt, err, tol))), n, 6)
        prefTurboFixed = prefTurbo
        prefTurboFixed = ml.ml_setfield(prefTurboFixed, 'fixedLength', 75)
        f_plain = testclass.make(ml.exp, ml.ml_empty(), pref)
        f_turbo = testclass.make(ml.exp, ml.ml_empty(), prefTurboFixed)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f_turbo), 75), n, 7)
        rho = ml.ml_mpower(ml.exp(ml.ml_mrdivide(ml.abs(ml.log(ml.eps)), ml.length(f_plain))), ml.ml_mrdivide(2, 3))
        k = ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(ml.length(f_turbo), 1), 1))
        c_turbo = ml.ml_getfield(f_turbo, 'coeffs')
        c_exact = ml.ml_mtimes(2, ml.besseli(k, 1))
        c_exact = ml.ml_set(c_exact, ml.ml_mrdivide(ml.ml_get(c_exact, 1), 2), 1)
        err = ml.abs(ml.ml_sub(c_turbo, c_exact))
        tol = ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_power(rho, ml.ml_neg(k)))
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(err, tol)), n, 8)
        f_plain = testclass.make((lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_rdivide(1, ml.ml_add(x, 5)))), ml.ml_empty(), pref)
        f_turbo = testclass.make((lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_rdivide(1, ml.ml_add(x, 5)))), ml.ml_empty(), prefTurboFixed)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f_turbo), 75), n, 9)
        rho = ml.ml_mpower(ml.exp(ml.ml_mrdivide(ml.abs(ml.log(ml.eps)), ml.length(f_plain))), ml.ml_mrdivide(2, 3))
        k = ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(ml.length(f_turbo), 1), 1))
        c_turbo = ml.ml_getfield(f_turbo, 'coeffs')
        c_ex1 = ml.ml_mtimes(2, ml.besseli(k, 1))
        c_ex1 = ml.ml_set(c_ex1, ml.ml_mrdivide(ml.ml_get(c_ex1, 1), 2), 1)
        c_ex2 = ml.ml_rdivide(ml.ml_mtimes(ml.ml_mrdivide(1, ml.sqrt(6)), ml.ml_power(ml.ml_neg(1), k)), ml.ml_power(ml.ml_add(5, ml.sqrt(24)), k))
        c_ex2 = ml.ml_set(c_ex2, ml.ml_mrdivide(1, ml.ml_mtimes(2, ml.sqrt(6))), 1)
        c_exact = ml.ml_horzcat(c_ex1, c_ex2)
        err = ml.abs(ml.ml_sub(c_turbo, c_exact))
        tol = ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_power(rho, ml.ml_neg(k)))
        pass_ = ml.ml_set(pass_, ml.all(ml.all(ml.bsxfun(ml.ml_lt, err, tol))), n, 10)
    return pass_
