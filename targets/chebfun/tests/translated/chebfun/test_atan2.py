"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_atan2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_atan2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    a = ml.ml_mtimes(ml.ml_neg(2.25), ml.pi)
    b = ml.ml_mtimes(2.25, ml.pi)
    x = chebfun((lambda x: x), ml.ml_horzcat(a, b), pref)
    f = ml.ml_add(0.5, ml.ml_times(ml.sin(x), ml.exp(ml.ml_mtimes(ml.ml_neg(0.1), ml.ml_power(x, 2)))))
    g = ml.ml_times(ml.cos(x), ml.ml_add(1, ml.ml_power(x, 2)))
    h = ml.atan2(f, g)
    tol = ml.ml_mtimes(10, ml.eps)
    xx = ml.linspace(ml.ml_mtimes(0.99, a), ml.ml_mtimes(0.99, b), 100)
    ff = ml.feval(f, xx)
    gg = ml.feval(g, xx)
    hh = ml.atan2(ff, gg)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, xx), hh), ml.inf), ml.ml_mtimes(1e2, tol)), 1)
    ends = ml.ml_get(ml.ml_getfield(h, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(h, 'domain', False), 0, 1)))
    fi = ml.feval(f, ends)
    gi = ml.feval(g, ends)
    hi = ml.ml_transpose(ml.atan2(fi, gi))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hi, ml.ml_get(ml.ml_getfield(h, 'pointValues', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(h, 'pointValues', False), 0, 1))))), ml.ml_mtimes(2, tol)), 2)
    h = ml.atan2(g, f)
    tol = ml.ml_mtimes(ml.ml_mtimes(1e3, ml.eps), ml.ml_dispatch('vscale', h))
    hh = ml.atan2(gg, ff)
    err = ml.norm(ml.ml_sub(ml.feval(h, xx), hh), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    ends = ml.ml_get(ml.ml_getfield(h, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(h, 'domain', False), 0, 1)))
    hi = ml.ml_transpose(ml.atan2(ml.feval(g, ends), ml.feval(f, ends)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hi, ml.ml_get(ml.ml_getfield(h, 'pointValues', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(h, 'pointValues', False), 0, 1))))), tol), 4)
    x = chebfun('x')
    f = ml.ml_mtimes(0, x)
    g = ml.sin(ml.ml_mtimes(4, x))
    h = ml.atan2(f, g)
    tol = ml.ml_mtimes(10, ml.eps)
    xx = ml.linspace(ml.ml_neg(0.99), 0.99, 100)
    ff = ml.feval(f, xx)
    gg = ml.feval(g, xx)
    hh = ml.atan2(ff, gg)
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.norm(ml.ml_sub(ml.feval(h, xx), hh), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), 5)
    h = ml.atan2(g, f)
    tol = ml.ml_mtimes(10, ml.eps)
    hh = ml.atan2(gg, ff)
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.norm(ml.ml_sub(ml.feval(h, xx), hh), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), 6)
    return pass_
