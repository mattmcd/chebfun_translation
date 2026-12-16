"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/bndfun/test_feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_feval(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    seedRNG(7681)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom), ml.rand(1000, 1)), ml.ml_get(dom, 1))
    f = bndfun((lambda x: ml.ml_sub(ml.exp(x), 1)), ml.struct('domain', dom), pref)
    f_exact = (lambda x: ml.ml_sub(ml.exp(x), 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.get(f, 'vscale')), ml.eps)), 1)
    f = bndfun((lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2)))), ml.struct('domain', dom), pref)
    f_exact = (lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.get(f, 'vscale')), ml.eps)), 2)
    f = bndfun((lambda x: ml.cos(ml.ml_mtimes(1e4, x))), ml.struct('domain', dom), pref)
    f_exact = (lambda x: ml.cos(ml.ml_mtimes(1e4, x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x)), ml.inf), ml.ml_mtimes(1e5, ml.eps)), 3)
    z = ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), 6))
    f = bndfun((lambda z=z: (lambda t: ml.sinh(ml.ml_mtimes(t, z))))(), ml.struct('domain', dom), pref)
    f_exact = (lambda z=z: (lambda t: ml.sinh(ml.ml_mtimes(t, z))))()
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)), 4)
    err = ml.ml_sub(ml.feval(f, ml.ml_transpose(x)), ml.ml_get(f_exact, ml.ml_transpose(x)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(err), ml.ml_horzcat(1, 1000)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)))), 5)
    x_mtx = ml.reshape(x, ml.ml_horzcat(100, 10))
    err = ml.ml_sub(ml.feval(f, x_mtx), ml.ml_get(f_exact, x_mtx))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(err), ml.ml_horzcat(100, 10)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)))), 6)
    x_3mtx = ml.reshape(x, ml.ml_horzcat(10, 10, 10))
    err = ml.ml_sub(ml.feval(f, x_3mtx), ml.ml_get(f_exact, x_3mtx))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(err), ml.ml_horzcat(10, 10, 10)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)))), 7)
    f = bndfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.ml_power(x, 2), ml.exp(ml.ml_mtimes(1j, x)))), ml.struct('domain', dom), pref)
    f_exact = (lambda x: ml.ml_horzcat(ml.sin(x), ml.ml_power(x, 2), ml.exp(ml.ml_mtimes(1j, x))))
    err = ml.ml_sub(ml.feval(f, x), ml.ml_get(f_exact, x))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.max(ml.abs(err)), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps))), 8)
    f = bndfun((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)))), ml.struct('domain', dom), pref)
    x2 = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 0, 5), ml.ml_horzcat(ml.ml_neg(1.75), 0.5, 4.75))
    fx = ml.feval(f, x2)
    f_exact = ml.ml_vertcat(ml.ml_horzcat(0, 0, 0, ml.ml_neg(1), 1, ml.ml_neg(1)), ml.ml_mrdivide(ml.ml_horzcat(1, ml.sqrt(2), 1, 1, 0, ml.ml_neg(1)), ml.sqrt(2)))
    pass_ = ml.ml_set(pass_, ml.all(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(fx, f_exact)), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.get(f, 'vscale'), ml.eps)))))), 9)
    pow = ml.ml_neg(0.5)
    op = (lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow), ml.sin(x))))()
    pref = ml.ml_setfield(pref, 'blowup', ml.true)
    data = ml.ml_setfield(data, 'domain', dom)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(pow, 0))
    f = bndfun(op, data, pref)
    fval = ml.feval(f, x)
    vals_exact = ml.feval(op, x)
    err = ml.ml_sub(fval, vals_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.norm(vals_exact, ml.inf))), 10)
    return pass_
