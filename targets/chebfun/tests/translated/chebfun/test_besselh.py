"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_besselh.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_besselh(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(6178)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    nu = 1.663
    f = chebfun((lambda x: ml.exp(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    h = ml.besselh(nu, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, xr), ml.besselh(nu, ml.exp(xr))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', h))), 1)
    h2 = ml.besselh(nu, 1, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(h, h2)), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', h)), ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', h2))))), 2)
    h3 = ml.besselh(nu, 1, f, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(h, h3)), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', h)), ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', h3))))), 3)
    h = ml.besselh(nu, 2, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, xr), ml.besselh(nu, 2, ml.exp(xr))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', h))), 4)
    h = ml.besselh(nu, 1, f, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, xr), ml.besselh(nu, 1, ml.exp(xr), 1)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', h))), 5)
    f_op = (lambda x: ml.ml_horzcat(ml.exp(ml.ml_neg(x)), ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(ml.ml_sub(x, 0.1), 2))))))
    f = chebfun(f_op, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    h = ml.besselh(nu, f)
    err = ml.ml_sub(ml.feval(h, xr), ml.besselh(nu, ml.ml_get(f_op, xr)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.eps), ml.ml_dispatch('vscale', h))), 6)
    h2 = ml.besselh(nu, 1, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(h, h2)), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', h)), ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', h2))))), 7)
    h3 = ml.besselh(nu, 1, f, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(h, h3)), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', h)), ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', h3))))), 8)
    h = ml.besselh(nu, 2, f)
    err = ml.ml_sub(ml.feval(h, xr), ml.besselh(nu, 2, ml.ml_get(f_op, xr)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', h))), 9)
    h = ml.besselh(nu, 1, f, 1)
    err = ml.ml_sub(ml.feval(h, xr), ml.besselh(nu, 1, ml.ml_get(f_op, xr), 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', h))), 10)
    pref = ml.ml_setfield(pref, 'splitting', 1)
    f_op = scalar_test_fn
    f = chebfun(f_op, ml.ml_horzcat(ml.ml_neg(1), 0, 0.5, 1), pref)
    h = ml.besselh(nu, 1, f, 0, pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, xr), ml.besselh(nu, 1, ml.ml_get(f_op, xr), 0)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', h))), 11)
    try:
        f = chebfun((lambda x: x), pref)
        h = ml.besselh(nu, f)
        pass_ = ml.ml_set(pass_, ml.false, 12)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:besselh:zero'), 12)
    return pass_

def scalar_test_fn(x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    y = ml.zeros(ml.size(x))
    y = ml.ml_set(y, ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), 1j), ml.ml_get(x, ml.ml_le(x, 0)))), ml.ml_le(x, 0))
    y = ml.ml_set(y, ml.exp(ml.ml_get(x, ml.ml_gt(x, 0))), ml.ml_gt(x, 0))
    return y
