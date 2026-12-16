"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_qr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
legpoly = LazySymbol('chebfun_target.translated.legpoly', 'legpoly')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_qr(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    for n in ml.ml_iter(ml.ml_colon(1, 4)):
        _switch_val = n
        if ml.ml_bool(ml.ml_eq(_switch_val, 1)):
            testclass = chebtech1()
            method = 'householder'
        elif ml.ml_bool(ml.ml_eq(_switch_val, 2)):
            testclass = chebtech1()
            method = 'built-in'
        elif ml.ml_bool(ml.ml_eq(_switch_val, 3)):
            testclass = chebtech2()
            method = 'householder'
        elif ml.ml_bool(ml.ml_eq(_switch_val, 4)):
            testclass = chebtech2()
            method = 'built-in'
        f = testclass.make((lambda x: ml.sin(x)), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_one_qr(f, x, method), n, ml.ml_colon(1, 2))
        pass_ = ml.ml_set(pass_, test_one_qr_with_perm(f, x, method), n, ml.ml_colon(3, 4))
        f = testclass.make((lambda x: ml.ml_horzcat(ml.cos(x), ml.exp(x))), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_one_qr(f, x, method), n, ml.ml_colon(5, 6))
        pass_ = ml.ml_set(pass_, test_one_qr_with_perm(f, x, method), n, ml.ml_colon(7, 8))
        f = testclass.make((lambda x: ml.ml_horzcat(ml.ones(ml.size(x)), x, ml.ml_power(x, 2), ml.ml_power(x, 3), ml.ml_power(x, 4), ml.ml_power(x, 5), ml.ml_power(x, 6), ml.ml_power(x, 7))), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_one_qr(f, x, method), n, ml.ml_colon(9, 10))
        pass_ = ml.ml_set(pass_, test_one_qr_with_perm(f, x, method), n, ml.ml_colon(11, 12))
        f = testclass.make((lambda x: ml.ml_horzcat(ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(1j, ml.ml_power(x, 2)))), ml.sinh(ml.ml_mtimes(ml.ml_sub(1, 1j), x)), ml.ml_sub(ml.exp(x), ml.ml_power(x, 3)))), ml.ml_empty(), pref)
        pass_ = ml.ml_set(pass_, test_one_qr(f, x, method), n, ml.ml_colon(13, 14))
        pass_ = ml.ml_set(pass_, test_one_qr_with_perm(f, x, method), n, ml.ml_colon(15, 16))
        N = ml.size(f, 2)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.qr, f, ml.ml_empty(), method)
        Q1 = _out_0
        R1 = _out_1
        E1 = _out_2
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.qr, f, 'vector', method)
        Q2 = _out_0
        R2 = _out_1
        E2 = _out_2
        err = ml.ml_sub(ml.ml_get(E1, ml.ML_COLON, E2), ml.eye(N))
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_get(err, ml.ML_COLON), 0)), n, 17)
        f = testclass.make((lambda x: ml.ml_horzcat(x, x, x)), ml.ml_empty(), pref)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, f, ml.ml_empty(), method)
        Q = _out_0
        R = _out_1
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(Q), 3))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(R), 3)))), n, 18)
        I = ml.eye(3)
        pass_ = ml.ml_set(pass_, 1, n, 19)
        f = testclass.make((lambda x: ml.ml_horzcat(x, ml.ml_power(x, 2), ml.ml_power(x, 3))), ml.ml_empty(), pref)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, f, ml.ml_empty(), method)
        Q = _out_0
        R = _out_1
        pass_ = ml.ml_set(pass_, ml.isequal(ml.size(ml.ml_dispatch('vscale', Q)), ml.ml_horzcat(1, 3)), n, 20)
    n = 4999
    L = legpoly(ml.ml_colon(n, ml.ml_add(n, 1)))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, L)
    Q = _out_0
    R = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_mtimes(ml.ones(4, 1), ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(Q, ml.diag(ml.sqrt(ml.ml_rdivide(1, ml.ml_add(ml.ml_colon(n, ml.ml_add(n, 1)), 0.5))))), L)), ml.ml_mtimes(5e4, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps))))), ml.ML_COLON, 21)
    n = 10000
    L = legpoly(ml.ml_colon(n, ml.ml_add(n, 5)))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, L)
    Q = _out_0
    R = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_mtimes(ml.ones(4, 1), ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(Q, ml.diag(ml.sqrt(ml.ml_rdivide(1, ml.ml_add(ml.ml_colon(n, ml.ml_add(n, 5)), 0.5))))), L)), ml.ml_mtimes(5e4, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps))))), ml.ML_COLON, 22)
    return pass_

def test_one_qr(f: Any = _UNSET, x: Any = _UNSET, method: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    N = ml.size(f, 2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, f, method)
    Q = _out_0
    R = _out_1
    ip = ml.ml_dispatch('innerProduct', Q, Q)
    result = ml.ml_set(result, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ip, ml.eye(N))))), ml.ml_mtimes(1e3, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))), 1)
    err = ml.ml_sub(ml.ml_mtimes(Q, R), f)
    result = ml.ml_set(result, ml.ml_lt(ml.norm(ml.feval(err, x), ml.inf), ml.ml_mtimes(1e3, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))), 2)
    return result

def test_one_qr_with_perm(f: Any = _UNSET, x: Any = _UNSET, method: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    N = ml.size(f, 2)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.qr, f, method)
    Q = _out_0
    R = _out_1
    E = _out_2
    ip = ml.ml_dispatch('innerProduct', Q, Q)
    result = ml.ml_set(result, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ip, ml.eye(N))))), ml.ml_mtimes(1e3, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))), 1)
    err = ml.ml_sub(ml.ml_mtimes(Q, R), ml.ml_mtimes(f, E))
    result = ml.ml_set(result, ml.ml_lt(ml.norm(ml.feval(err, x), ml.inf), ml.ml_mtimes(1e3, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))), 2)
    return result
