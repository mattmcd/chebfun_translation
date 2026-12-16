"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_polyfit.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_polyfit(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(7681)
    F = chebfun((lambda x: ml.ml_add(ml.ml_power(x, 2), ml.ml_mtimes(3, ml.ml_power(x, 4)))), ml.ml_horzcat(ml.ml_neg(1), 1))
    p = ml.polyfit(F, 5)
    err = ml.norm(ml.ml_sub(p, F))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', p))), 1)
    F = chebfun((lambda x: ml.ml_add(ml.ml_power(x, 2), ml.ml_mtimes(3, ml.ml_power(x, 4)))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1))
    p = ml.polyfit(F, 6)
    err = ml.norm(ml.ml_sub(p, F))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', p))), 2)
    F = chebfun((lambda x: ml.ml_add(ml.ml_power(x, 2), ml.ml_mtimes(3, ml.ml_power(x, 4)))), ml.ml_horzcat(ml.ml_neg(1), 1))
    p = ml.polyfit(F, 4)
    err = ml.norm(ml.ml_sub(p, F))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', p))), 3)
    F = chebfun((lambda x: ml.ml_add(ml.ml_power(x, 2), ml.ml_mtimes(3, ml.ml_power(x, 4)))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1))
    p = ml.polyfit(F, 5)
    err = ml.norm(ml.ml_sub(p, F))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', p))), 4)
    F = ml.ml_transpose(chebfun((lambda x: ml.ml_add(ml.ml_power(x, 2), ml.ml_mtimes(3, ml.ml_power(x, 4)))), ml.ml_horzcat(ml.ml_neg(1), 1)))
    p = ml.polyfit(F, 4)
    err = ml.norm(ml.ml_sub(p, F))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', p))), 5)
    F = ml.ml_transpose(chebfun((lambda x: ml.ml_add(ml.ml_power(x, 2), ml.ml_mtimes(3, ml.ml_power(x, 4)))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1)))
    p = ml.polyfit(F, 4)
    err = ml.norm(ml.ml_sub(p, F))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', p))), 6)
    F = chebfun((lambda x: ml.ml_mtimes(3, ml.ml_power(x, 2))), ml.ml_horzcat(0, 100, 500))
    p = ml.polyfit(F, 2)
    err = ml.norm(ml.ml_sub(p, F))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', p))), 7)
    F = chebfun((lambda x: ml.ml_horzcat(ml.ml_mtimes(3, ml.ml_power(x, 3)), ml.ml_add(ml.ml_power(x, 2), ml.ml_mtimes(3, ml.ml_power(x, 4))))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1))
    p = ml.polyfit(F, 4)
    err = ml.norm(ml.ml_sub(p, F))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', p))), 8)
    n = 4
    f = chebfun((lambda n=n: (lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, n), ml.pi), x))))(), ml.ml_horzcat(0, 1), 'trig')
    p = ml.polyfit(f, n)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_dispatch('isPeriodicTech', p)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(p, f)), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', f))))), 9)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(p), ml.ml_add(ml.ml_mtimes(2, n), 1)), 10)
    p = ml.polyfit(f, ml.ml_sub(n, 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(p), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', f))), 11)
    y = chebfun((lambda x: ml.ml_add(ml.cos(ml.ml_mtimes(20, x)), ml.exp(ml.cos(x)))), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)), 'trig')
    f = ml.polyfit(y, 20)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.length(f), ml.length(y))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(f, y), ml.inf), 1e-12))), 12)
    f = ml.polyfit(y, 19)
    g = chebfun((lambda x: ml.cos(ml.ml_mtimes(20, x))), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)), 'trig')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_add(f, g), y), ml.inf), 1e-12), 13)
    y = chebfun((lambda x: ml.sqrt(ml.ml_add(x, 1))), 'splitting', 'on')
    f = ml.polyfit(y, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, 0.942809041582063), ml.inf), ml.ml_mtimes(10, ml.eps)), 14)
    return pass_
