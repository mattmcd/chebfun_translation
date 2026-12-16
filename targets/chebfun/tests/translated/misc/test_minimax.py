"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_minimax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
minimax = LazySymbol('chebfun_target.translated.minimax', 'minimax')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_minimax(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    seedRNG(6178)
    xx = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    x = chebfun((lambda x: x), ml.ml_horzcat(ml.ml_neg(1), 1))
    f = ml.ml_add(ml.abs(x), x)
    pexact = ml.ml_add(0.5, x)
    pbest = minimax(f, 1)
    err = ml.norm(ml.ml_sub(pbest, pexact))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, 1e-10), 1)
    f = ml.exp(ml.sin(ml.exp(x)))
    pcf = ml.ml_dispatch('cf', f, 7)
    pbest = minimax(f, 7)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(pcf, pbest)), 0.0003), 2)
    f = ml.ml_rdivide(ml.ml_times(ml.ml_add(x, 3), ml.ml_sub(x, 0.5)), ml.ml_sub(ml.ml_power(x, 2), 4))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, minimax, f, 2, 2, 'tol', 1e-12, 'maxIter', 20)
    rbest = _out_2
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, xx), ml.ml_get(rbest, xx)), ml.inf), 1e-10), 3)
    x = chebfun((lambda x: x), ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    f = ml.ml_rdivide(ml.ml_times(ml.ml_times(ml.ml_sub(x, 3), ml.ml_add(x, 0.2)), ml.ml_sub(x, 0.7)), ml.ml_times(ml.ml_sub(x, 1.5), ml.ml_add(x, 2.1)))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, minimax, f, 3, 2)
    rbest = _out_2
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, xx), ml.ml_get(rbest, xx)), ml.inf), 1e-10), 4)
    x = chebfun((lambda x: x))
    f = ml.abs(x)
    pbest = minimax(f, 3)
    pbest_exact = ml.ml_add(ml.ml_power(x, 2), ml.ml_mrdivide(1, 8))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(pbest, xx), ml.ml_get(pbest_exact, xx)), ml.inf), ml.ml_mtimes(10, ml.eps)), 5)
    f = ml.ml_mtimes(0, x)
    pbest = minimax(f, 2)
    pbest_exact = ml.ml_mtimes(0, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(pbest, xx), ml.ml_get(pbest_exact, xx)), ml.inf), ml.ml_mtimes(10, ml.eps)), 6)
    f = ml.abs(x)
    _out_0, _out_1 = ml.ml_call_nargout(2, minimax, f, 0, 0)
    p = _out_0
    q = _out_1
    err = ml.norm(ml.ml_sub(f, ml.ml_rdivide(p, q)), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(err, 0.5)), 1e-10), 7)
    _out_0, _out_1 = ml.ml_call_nargout(2, minimax, f, 2, 2)
    p = _out_0
    q = _out_1
    err = ml.norm(ml.ml_sub(f, ml.ml_rdivide(p, q)), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(err, 0.043689)), 1e-3), 8)
    f = ml.ml_power(x, 3)
    try:
        _out_0, _out_1 = ml.ml_call_nargout(2, minimax, f, 0, 2)
        pass_ = ml.ml_set(pass_, 1, 9)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.false, 9)
    f1 = chebfun('exp(x)')
    p1 = minimax(f1, 7)
    err1 = ml.norm(ml.ml_sub(f1, p1), ml.inf)
    f2 = chebfun('1e100*exp(x)')
    p2 = minimax(f2, 7)
    err2 = ml.norm(ml.ml_sub(f2, p2), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(err1, ml.ml_mrdivide(err2, 1e100))), 1e-3), 10)
    f1 = chebfun('exp(x)')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, minimax, f1, 1, 3)
    r1 = _out_2
    sample1 = ml.ml_sub(ml.ml_get(r1, 0.3), ml.ml_get(f1, 0.3))
    f2 = chebfun('1e-100*exp(x)')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, minimax, f2, 1, 3)
    r2 = _out_2
    sample2 = ml.ml_sub(ml.ml_get(r2, 0.3), ml.ml_get(f2, 0.3))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(sample1, ml.ml_mtimes(sample2, 1e100))), 1e-3), 11)
    x = chebfun('x', ml.ml_mtimes(1e30, ml.ml_horzcat(ml.ml_neg(1), 2)))
    f = ml.abs(x)
    p = minimax(f, 30)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_sub(ml.ml_mrdivide(ml.norm(ml.ml_sub(f, p), ml.inf), 1e30), 0.0135210), 0.01), 12)
    x = chebfun('x')
    f = ml.abs(x)
    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, minimax, f, 30, 30, 'silent')
    err = _out_3
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_mrdivide(ml.abs(ml.ml_sub(err, 2.1739878e-7)), 2.1739878e-7), 1e-3), 13)
    f = chebfun('exp(x)')
    _out_0, _out_1 = ml.ml_call_nargout(2, minimax, f, 7)
    p = _out_0
    err = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(ml.ml_sub(f, p), ml.inf), err)), 1e-14), 14)
    _out_0, _out_1 = ml.ml_call_nargout(2, minimax, 'exp(x)', 5)
    p1 = _out_0
    err1 = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, minimax, (lambda x: ml.exp(x)), 5)
    p2 = _out_0
    err2 = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, minimax, chebfun('exp(x)'), 5)
    p3 = _out_0
    err3 = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(err1, err2)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(err1, err3)), 1e-15))), 15)
    x = chebfun('x')
    f = ml.sqrt(ml.abs(ml.ml_sub(x, 0.1)))
    _out_0, _out_1 = ml.ml_call_nargout(2, minimax, f, 5)
    p = _out_0
    err = _out_1
    xx = ml.linspace(ml.ml_neg(1), 1, 10000)
    norme1 = ml.max(ml.abs(ml.ml_sub(ml.ml_get(f, xx), ml.ml_get(p, xx))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_mrdivide(ml.abs(ml.ml_sub(err, norme1)), err), 1e-4), 16)
    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, minimax, f, 4, 4, 'silent')
    r = _out_2
    err = _out_3
    norme2 = ml.max(ml.abs(ml.ml_sub(ml.ml_get(f, xx), ml.ml_get(r, xx))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_mrdivide(ml.abs(ml.ml_sub(err, norme2)), err), 1e-4), 17)
    x = chebfun('x')
    f = ml.ml_mtimes(1e40, ml.abs(x))
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, minimax, f, 5, 5)
    p = _out_0
    q = _out_1
    rh = _out_2
    err = _out_3
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, 1e38), 18)
    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, minimax, (lambda x: ml.sqrt(x)), ml.ml_horzcat(0, 1), 4, 4)
    p = _out_0
    q = _out_1
    status = _out_4
    zer1 = ml.roots(p, 'all')
    zer1 = ml.sort(zer1)
    zer2 = ml.sort(ml.ml_getfield(status, 'zer'))
    pol1 = ml.roots(q, 'all')
    pol1 = ml.sort(pol1)
    pol2 = ml.sort(ml.ml_getfield(status, 'pol'))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(ml.norm(ml.ml_sub(zer1, zer2), ml.Inf), ml.norm(zer1, ml.Inf)), 1e-5)) and ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(ml.norm(ml.ml_sub(pol1, pol2), ml.Inf), ml.norm(pol1, ml.Inf)), 1e-5))), 19)
    _out_0, _out_1 = ml.ml_call_nargout(2, minimax, ml.exp, 5)
    p1 = _out_0
    err1 = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, minimax, (lambda x: ml.exp(x)), 5)
    p2 = _out_0
    err2 = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_eq(err1, err2), 20)
    return pass_
