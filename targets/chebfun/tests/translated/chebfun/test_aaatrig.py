"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_aaatrig.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
aaatrig = LazySymbol('chebfun_target.translated.aaatrig', 'aaatrig')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_aaatrig(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(pref, 'chebfuneps'))
    ml.warning('off', 'CHEBFUN:aaatrig:Froissart')
    for j in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(j, 1)):
            form = 'odd'
        else:
            form = 'even'
        Z = ml.linspace(0, ml.ml_mtimes(2, ml.pi), 1000)
        F = ml.exp(ml.cos(Z))
        _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, aaatrig, F, Z, form)
        r = _out_0
        zj = _out_4
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F, ml.ml_get(r, Z)), ml.inf), ml.ml_mtimes(2, tol)), 1, j)
        pass_ = ml.ml_set(pass_, ml.isnan(ml.ml_get(r, ml.nan)), 2, j)
        pass_ = ml.ml_set(pass_, ml.isnan(ml.ml_get(r, ml.inf)), 3, j)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_not(ml.isinf(ml.ml_get(r, ml.ml_mtimes(ml.ml_vertcat(1j, ml.ml_neg(1j)), ml.inf))))), 4, j)
        m1 = ml.length(zj)
        _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, aaatrig, F, Z, form, 'mmax', ml.ml_sub(m1, 1))
        r = _out_0
        zj = _out_4
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(zj), ml.ml_sub(m1, 1)), 4, j)
        _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, aaatrig, F, Z, form, 'tol', 1e-3)
        r = _out_0
        zj = _out_4
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.length(zj), m1), 5, j)
        Z = ml.linspace(0, ml.ml_mtimes(2, ml.pi), 1000)
        F = (lambda z: ml.ml_rdivide(ml.ml_times(ml.sin(ml.ml_mtimes(3, z)), ml.cos(ml.ml_mtimes(7, z))), ml.sin(ml.ml_sub(ml.ml_mtimes(2, z), 1j))))
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, aaatrig, F, Z, form, 'cleanup', 0)
        r = _out_0
        pol = _out_1
        res = _out_2
        zer = _out_3
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, Z), ml.ml_get(r, Z)), ml.inf), ml.ml_mtimes(10, tol)), 6, j)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.min(ml.abs(ml.ml_sub(zer, ml.ml_mrdivide(ml.pi, 2)))), tol), 7, j)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.min(ml.abs(ml.real(ml.ml_sub(ml.ml_sub(pol, 0.5j), ml.ml_mrdivide(ml.pi, 2))))), tol), 8, j)
        Z = ml.ml_horzcat(0, 1)
        F = ml.ml_horzcat(1, 2)
        r = aaatrig(F, Z, form)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F, ml.ml_get(r, Z)), ml.inf), tol), 9, j)
        Z = ml.linspace(0.3, 1.5)
        F = ml.ml_rdivide(ml.exp(Z), ml.ml_add(1, 1j))
        r1 = aaatrig(F, Z, form)
        r2 = aaatrig(ml.ml_mtimes(ml.ml_mpower(2, 311), F), Z, form)
        r3 = aaatrig(ml.ml_mtimes(ml.ml_mpower(2, ml.ml_neg(311)), F), Z, form)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_get(r1, 0.2j), ml.ml_mtimes(ml.ml_mpower(2, ml.ml_neg(311)), ml.ml_get(r2, 0.2j))), 10, j)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_get(r1, 1.4), ml.ml_mtimes(ml.ml_mpower(2, 311), ml.ml_get(r3, 1.4))), 11, j)
        ml.rng(0)
        Z = ml.ml_add(ml.ml_mtimes(ml.pi, ml.randn(10000, 1)), ml.ml_mtimes(1j, ml.randn(10000, 1)))
        f = (lambda z: ml.ml_rdivide(ml.log(ml.ml_sub(5, ml.tan(ml.ml_mrdivide(z, 2)))), ml.ml_add(1, ml.ml_power(ml.tan(ml.ml_mrdivide(z, 2)), 2))))
        r = aaatrig(ml.ml_get(f, Z), Z, form)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(r, 0), ml.ml_get(f, 0))), tol), 12, j)
        Z = ml.linspace(ml.ml_neg(1), 1, 10001)
        r1 = aaatrig((lambda x: ml.abs(ml.tan(ml.ml_mrdivide(x, 2)))), Z, form)
        r2 = aaatrig('abs(tan(x/2))', Z, form)
        x = ml.ml_add(ml.ml_neg(1), ml.ml_mtimes(2, ml.rand(1)))
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_get(r1, x), ml.ml_get(r2, x)), 13, j)
        Z = ml.linspace(ml.ml_neg(1), 1)
        r = aaatrig(ml.gamma(Z), Z, form, 'cleanup', 0)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(r, 0.63), ml.gamma(0.63))), 1e-3), 14, j)
        X = ml.linspace(0, ml.pi)
        F = ml.ml_rdivide(ml.sin(X), X)
        r = aaatrig(F, X, form)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(r, 2), ml.ml_mrdivide(ml.sin(2), 2))), 1e-3), 15, j)
        X = ml.linspace(ml.ml_neg(1.337), 2, 537)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, aaatrig, ml.ml_times(ml.cot(ml.ml_mrdivide(X, 2)), ml.exp(ml.ml_mtimes(1j, ml.tan(ml.ml_mrdivide(X, 2))))), X)
        r = _out_0
        pol = _out_1
        res = _out_2
        ii = ml.find(ml.ml_lt(ml.abs(ml.mod(ml.real(pol), ml.ml_mtimes(2, ml.pi))), 1e-8))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(res, ii), 2)), 1e-10), 16, j)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, aaatrig, ml.ml_times(ml.tan(ml.ml_mrdivide(X, 2)), ml.log(ml.ml_add(5, ml.sin(X)))), X)
        r = _out_0
        pol = _out_1
        res = _out_2
        ii = ml.find(ml.ml_lt(ml.abs(ml.ml_sub(pol, ml.pi)), 1e-8))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_get(res, ii), ml.ml_mtimes(2, ml.log(5)))), 1e-8), 17, j)
        xx = ml.linspace(ml.ml_neg(1), 1)
        r = aaatrig(ml.tanh, xx, form)
        err1 = ml.norm(ml.ml_sub(ml.tanh(xx), ml.ml_get(r, xx)), ml.inf)
        r = aaatrig(ml.tanh, xx, form, 'mmax', 40)
        err2 = ml.norm(ml.ml_sub(ml.tanh(xx), ml.ml_get(r, xx)), ml.inf)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mrdivide(err2, err1), 1)), 1.01), 18, j)
        Z = ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2j, ml.pi), ml.ml_ctranspose(ml.ml_colon(1, 500))), 500))
        F = ml.log(ml.ml_sub(2, ml.ml_power(ml.sin(Z), 4)))
        n = 15
        r = aaatrig(F, Z, form, 'mmax', ml.ml_add(n, 1), 'lawson', 0)
        err1 = ml.norm(ml.ml_sub(F, ml.ml_get(r, Z)), ml.inf)
        r = aaatrig(F, Z, form, 'mmax', ml.ml_add(n, 1))
        err2 = ml.norm(ml.ml_sub(F, ml.ml_get(r, Z)), ml.inf)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mrdivide(err2, err1), 1)), 1.01), 19, j)
        Za = chebpts(1000, ml.ml_horzcat(ml.ml_neg(3), ml.ml_neg(1)))
        Zb = chebpts(1000, ml.ml_horzcat(1, 3))
        Z = ml.ml_vertcat(Za, Zb)
        F = ml.ml_vertcat(ml.sign(Za), ml.sign(Zb))
        n = 12
        r = aaatrig(F, Z, form, 'mmax', ml.ml_add(n, 1), 'lawson', 0)
        err1 = ml.norm(ml.ml_sub(F, ml.ml_get(r, Z)), ml.inf)
        r = aaatrig(F, Z, form, 'mmax', ml.ml_add(n, 1))
        err2 = ml.norm(ml.ml_sub(F, ml.ml_get(r, Z)), ml.inf)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mrdivide(err2, err1), 1)), 1.01), 20, j)
        Z = ml.linspace(ml.ml_neg(1), 1, 1000)
        F = ml.exp(Z)
        _out_0, _out_1 = ml.ml_call_nargout(2, aaatrig, F, Z, form, 'degree', 3)
        r = _out_0
        pol = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, aaatrig, F, Z, form, 'mmax', 4)
        r2 = _out_0
        pol2 = _out_1
        pass_ = ml.ml_set(pass_, ml.ml_le(ml.numel(pol), 4), 21, j)
        pass_ = ml.ml_set(pass_, ml.ml_le(ml.numel(pol2), 4), 22, j)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(r, Z), ml.ml_get(r2, Z))), 1e-10), 23, j)
    ml.warning('on', 'CHEBFUN:aaatrig:Froissart')
    pass_ = ml.ml_transpose(ml.ml_get(pass_, ml.ML_COLON))
    return pass_
