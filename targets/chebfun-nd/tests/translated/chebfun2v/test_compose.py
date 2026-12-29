"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_compose(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    F = chebfun2v((lambda x, y: x), (lambda x, y: y), ml.ml_horzcat(0, 1, 0, 1))
    g = chebfun2((lambda x, y: ml.ml_add(x, y)))
    h = ml.compose(F, g)
    h_true = chebfun2((lambda x, y: ml.ml_add(x, y)), ml.ml_horzcat(0, 1, 0, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, h_true)), tol), 1)
    F = chebfun2v((lambda x, y: x), (lambda x, y: y))
    G = chebfun2v((lambda x, y: ml.ml_add(x, y)), (lambda x, y: ml.ml_sub(x, y)))
    H = ml.compose(F, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, G)), tol), 2)
    F = chebfun2v((lambda x, y: x), (lambda x, y: y))
    G = chebfun2v((lambda x, y: ml.ml_add(x, y)), (lambda x, y: ml.ml_sub(x, y)), (lambda x, y: ml.ml_times(x, y)))
    H = ml.compose(F, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, G)), tol), 3)
    F = chebfun2v((lambda x, y: x), (lambda x, y: y), (lambda x, y: ml.ml_add(x, y)))
    g = chebfun3((lambda x, y, z: ml.ml_add(ml.ml_add(x, y), z)), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(2), 2))
    h = ml.compose(F, g)
    h_true = chebfun2((lambda x, y: ml.ml_add(ml.ml_mtimes(2, x), ml.ml_mtimes(2, y))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, h_true)), tol), 4)
    F = chebfun2v((lambda x, y: x), (lambda x, y: y), (lambda x, y: ml.ml_add(x, y)))
    G = chebfun3v((lambda x, y, z: ml.ml_add(x, y)), (lambda x, y, z: ml.ml_sub(z, x)), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(2), 2))
    H = ml.compose(F, G)
    H_true = chebfun2v((lambda x, y: ml.ml_add(x, y)), (lambda x, y: y))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, H_true)), tol), 5)
    F = chebfun2v((lambda x, y: x), (lambda x, y: y), (lambda x, y: ml.ml_add(x, y)))
    G = chebfun3v((lambda x, y, z: ml.ml_add(x, y)), (lambda x, y, z: ml.ml_sub(x, y)), (lambda x, y, z: z), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(2), 2))
    H = ml.compose(F, G)
    H_true = chebfun2v((lambda x, y: ml.ml_add(x, y)), (lambda x, y: ml.ml_sub(x, y)), (lambda x, y: ml.ml_add(x, y)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, H_true)), tol), 6)
    f1 = chebfun2((lambda x, y: ml.ml_times(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.sin(ml.ml_mtimes(ml.pi, y)))), 'trig')
    f2 = chebfun2((lambda x, y: ml.ml_times(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, y)))), 'trig')
    F = ml.ml_vertcat(f1, f2)
    g = chebfun2((lambda x, y: ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2))))
    h = ml.ml_get(g, F)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', h), 7)
    G = chebfun2v((lambda x, y: ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2))), (lambda x, y: x))
    H = ml.ml_get(G, F)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', H), 8)
    F = ml.ml_vertcat(f1, f2, f1)
    g = chebfun3((lambda x, y, z: ml.ml_add(ml.ml_times(ml.exp(x), ml.cos(y)), 1)))
    h = ml.ml_get(g, F)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', h), 9)
    G = chebfun3v((lambda x, y, z: ml.exp(x)), (lambda x, y, z: ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2))), (lambda x, y, z: ml.ml_sub(z, 2)))
    H = ml.ml_get(G, F)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', H), 10)
    return pass_
