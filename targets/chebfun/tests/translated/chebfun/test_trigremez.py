"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_trigremez.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_trigremez(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = 1.0e-12
    p = ml.ml_dispatch('trigremez', chebfun())
    pass_ = ml.ml_set(pass_, ml.isempty(p), 1)
    fh = (lambda x: ml.ml_add(ml.cos(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), x)), 1))
    f = chebfun(fh, ml.ml_horzcat(0, 2), 'trig')
    n = 1
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'trigremez', f, n)
    p = _out_0
    errMax = _out_1
    status = _out_2
    err = ml.ml_sub(f, p)
    pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_dispatch('isPeriodicTech', p), ml.ml_eq(ml.length(p), ml.ml_add(ml.ml_mtimes(2, n), 1))), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.abs(ml.ml_get(err, ml.ml_getfield(status, 'xk'))), errMax), ml.inf), ml.ml_mtimes(100, tol)), 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(p, 1), ml.inf), ml.ml_mtimes(100, tol)), 3)
    n = 4
    f = chebfun(f)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'trigremez', f, n)
    p = _out_0
    errMax = _out_1
    status = _out_2
    err = ml.ml_sub(f, p)
    pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_dispatch('isPeriodicTech', p), ml.ml_eq(ml.length(p), ml.ml_add(ml.ml_mtimes(2, n), 1))), 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.abs(ml.ml_get(err, ml.ml_getfield(status, 'xk'))), errMax), ml.inf), ml.ml_mtimes(100, tol)), 5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(p, f), ml.inf), ml.ml_mtimes(100, tol)), 6)
    a = 1
    b = 5
    s = ml.ml_add(a, ml.ml_mtimes(0.7, ml.ml_sub(b, a)))
    fh = (lambda a=a, b=b, s=s: (lambda x: ml.ml_add(ml.ml_times(ml.ml_rdivide(ml.ml_sub(s, x), ml.ml_sub(s, a)), ml.ml_lt(x, s)), ml.ml_times(ml.ml_rdivide(ml.ml_sub(x, s), ml.ml_sub(b, s)), ml.ml_ge(x, s)))))()
    f = chebfun((lambda fh=fh: (lambda x: ml.ml_get(fh, x)))(), ml.ml_horzcat(a, b), 'splitting', 'on')
    n = 2
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'trigremez', f, n)
    p = _out_0
    errMax = _out_1
    status = _out_2
    err = ml.ml_sub(p, f)
    xk = ml.ml_getfield(status, 'xk')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.abs(ml.ml_get(err, xk)), errMax), ml.inf), ml.ml_mtimes(100, tol)), 7)
    m = 2
    n = 2
    x = chebfun('x')
    f = ml.abs(x)
    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, ml.ml_dispatch, 'trigremez', f, m, n)
    p = _out_0
    q = _out_1
    r = _out_2
    err = _out_3
    status = _out_4
    pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_eq(ml.length(p), ml.ml_add(ml.ml_mtimes(2, m), 1)), ml.ml_eq(ml.length(q), ml.ml_add(ml.ml_mtimes(2, n), 1))), 8)
    xk = ml.ml_getfield(status, 'xk')
    equi_err = ml.ml_sub(ml.ml_get(f, xk), ml.ml_get(r, xk))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.std(ml.abs(equi_err)), tol), 9)
    if ml.ml_bool(ml.ml_lt(ml.ml_get(equi_err, 1), 0)):
        equi_err = ml.ml_neg(equi_err)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.sign(ml.ml_get(equi_err, ml.ml_colon(1, ml.ml_end(equi_err, 0, 1), 2))), 1)), 10)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.sign(ml.ml_get(equi_err, ml.ml_colon(2, ml.ml_end(equi_err, 0, 1), 2))), ml.ml_neg(1))), 11)
    m = 6
    n = 6
    x = chebfun('x')
    f = ml.exp(ml.sin(ml.ml_mtimes(ml.pi, x)))
    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, ml.ml_dispatch, 'trigremez', f, m, n)
    p = _out_0
    q = _out_1
    r = _out_2
    err = _out_3
    status = _out_4
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.ml_rdivide(p, q)), ml.inf), tol), 12)
    pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_eq(ml.length(p), ml.ml_add(ml.ml_mtimes(2, m), 1)), ml.ml_eq(ml.length(q), ml.ml_add(ml.ml_mtimes(2, n), 1))), 13)
    return pass_
