"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/bndfun/test_qr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_qr(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    seedRNG(6178)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom), ml.rand(100, 1)), ml.ml_get(dom, 1))
    f = bndfun((lambda x: ml.sin(x)), ml.struct('domain', dom), pref)
    pass_ = ml.ml_set(pass_, test_one_qr(f, x), ml.ml_colon(1, 2))
    pass_ = ml.ml_set(pass_, test_one_qr_with_perm(f, x), ml.ml_colon(3, 4))
    f = bndfun((lambda x: ml.ml_horzcat(ml.cos(x), ml.exp(x))), ml.struct('domain', dom), pref)
    pass_ = ml.ml_set(pass_, test_one_qr(f, x), ml.ml_colon(5, 6))
    pass_ = ml.ml_set(pass_, test_one_qr_with_perm(f, x), ml.ml_colon(7, 8))
    f = bndfun((lambda x: ml.ml_horzcat(ml.ones(ml.size(x)), x, ml.ml_power(x, 2), ml.ml_power(x, 3), ml.ml_power(x, 4), ml.ml_power(x, 5), ml.ml_power(x, 6), ml.ml_power(x, 7))), ml.struct('domain', dom), pref)
    pass_ = ml.ml_set(pass_, test_one_qr(f, x), ml.ml_colon(9, 10))
    pass_ = ml.ml_set(pass_, test_one_qr_with_perm(f, x), ml.ml_colon(11, 12))
    f = bndfun((lambda x: ml.ml_horzcat(ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(1j, ml.ml_power(x, 2)))), ml.sinh(ml.ml_mtimes(ml.ml_sub(1, 1j), x)), ml.ml_sub(ml.exp(x), ml.ml_power(x, 3)))), ml.struct('domain', dom), pref)
    pass_ = ml.ml_set(pass_, test_one_qr(f, x), ml.ml_colon(13, 14))
    pass_ = ml.ml_set(pass_, test_one_qr_with_perm(f, x), ml.ml_colon(15, 16))
    N = ml.size(f, 2)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.qr, f)
    Q1 = _out_0
    R1 = _out_1
    E1 = _out_2
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.qr, f, 'vector')
    Q2 = _out_0
    R2 = _out_1
    E2 = _out_2
    err = ml.ml_sub(ml.ml_get(E1, ml.ML_COLON, E2), ml.eye(N))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_get(err, ml.ML_COLON), 0)), 17)
    f = bndfun((lambda x: ml.ml_horzcat(x, x, x)), ml.struct('domain', dom), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, f)
    Q = _out_0
    R = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(Q), 3))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(R), 3)))), 18)
    I = ml.eye(3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('innerProduct', Q, Q), I), ml.inf), ml.max(ml.ml_mtimes(ml.get(f, 'vscale'), ml.eps))), 19)
    return pass_

def test_one_qr(f: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    N = ml.size(f, 2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, f)
    Q = _out_0
    R = _out_1
    ip = ml.ml_dispatch('innerProduct', Q, Q)
    result = ml.ml_set(result, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ip, ml.eye(N))))), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(f, 'vscale'), ml.eps)))), 1)
    err = ml.ml_sub(ml.ml_mtimes(Q, R), f)
    result = ml.ml_set(result, ml.ml_lt(ml.norm(ml.feval(err, x), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.get(f, 'vscale'), ml.eps)))), 2)
    return result

def test_one_qr_with_perm(f: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    N = ml.size(f, 2)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.qr, f)
    Q = _out_0
    R = _out_1
    E = _out_2
    ip = ml.ml_dispatch('innerProduct', Q, Q)
    result = ml.ml_set(result, ml.ml_lt(ml.max(ml.max(ml.abs(ml.ml_sub(ip, ml.eye(N))))), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(f, 'vscale'), ml.eps)))), 1)
    err = ml.ml_sub(ml.ml_mtimes(Q, R), ml.ml_mtimes(f, E))
    result = ml.ml_set(result, ml.ml_lt(ml.norm(ml.feval(err, x), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.get(f, 'vscale'), ml.eps)))), 2)
    return result
