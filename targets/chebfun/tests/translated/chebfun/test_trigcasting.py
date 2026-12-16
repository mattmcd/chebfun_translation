"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_trigcasting.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_trigcasting(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    f = chebfun((lambda x: ml.ml_power(ml.cos(ml.ml_mtimes(ml.pi, x)), 2)), ml.ml_horzcat(1, 3), 'trig')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(ml.ml_cell_get(f, 2, 3)), ml.ml_mrdivide(1, 2))), ml.ml_mtimes(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps), 100)), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, 20), 1)), ml.ml_mtimes(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps), 100)), 2)
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(10, x))), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)), 'trig')
    g = chebfun((lambda x: x), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)))
    H = ml.ml_horzcat(f, g)
    tech = ml.ml_getfield(pref, 'tech')
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(H, ml.ML_COLON, 1), 'funs', False), 1), 'tech'), trigtech), 3)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(H, ml.ML_COLON, 2), 'funs', False), 1), 'tech'), tech), 4)
    AH = ml.abs(H)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(AH, ml.ML_COLON, 1), 'funs', False), 1), 'tech'), tech), 5)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(AH, ml.ML_COLON, 2), 'funs', False), 1), 'tech'), tech), 6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(AH, ml.ML_COLON, 1), ml.abs(f)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.ml_dispatch('vscale', f))), 7)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(AH, ml.ML_COLON, 2), ml.abs(g)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.ml_dispatch('vscale', f))), 8)
    G = ml.ml_dispatch('quasi2cheb', H)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(G, ml.ML_COLON, 1), 'funs', False), 1), 'tech'), tech), 9)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(G, ml.ML_COLON, 2), 'funs', False), 1), 'tech'), tech), 10)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(ml.ml_get(G, ml.ML_COLON, 1)), ml.length(ml.ml_get(G, ml.ML_COLON, 2))), 11)
    f = chebfun((lambda x: ml.exp(ml.ml_neg(ml.ml_power(x, 2)))), ml.ml_horzcat(ml.ml_neg(10), 10), 'trig')
    g = chebfun((lambda x: ml.exp(ml.ml_neg(ml.ml_power(x, 2)))), ml.ml_horzcat(ml.ml_neg(10), 10))
    x = chebfun((lambda x: x), ml.ml_horzcat(ml.ml_neg(10), 10))
    xx = ml.ml_colon(ml.ml_neg(3), 7)
    fx = ml.ml_times(f, x)
    gx = ml.ml_times(g, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(fx, xx), ml.ml_get(gx, xx)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.ml_dispatch('vscale', fx))), 12)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(fx, 'funs', False), 1), 'tech'), tech), 13)
    f = chebfun((lambda x: ml.exp(ml.sin(x))), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)), 'trig')
    g = chebfun((lambda x: ml.exp(ml.sin(x))), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)))
    fr = ml.round(f)
    gr = ml.round(g)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(domain(fr), domain(gr)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.ml_dispatch('hscale', f))), 14)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(fr), ml.sum(gr))), ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.ml_dispatch('vscale', f))), 15)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.floor(f), ml.floor(g)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.ml_dispatch('vscale', f))), 16)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ceil(f), ml.ceil(g)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.ml_dispatch('vscale', f))), 17)
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), 'trig')
    g = ml.cumsum(f)
    h = ml.cumsum(ml.ml_add(f, 1e-5))
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), 1), 'tech'), trigtech), 18)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(h, 'funs', False), 1), 'tech'), tech), 19)
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), 'trig')
    g = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))))
    H = ml.ml_horzcat(f, g)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.diff(H, 1, 2)), ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', f)), ml.eps)), 20)
    f = chebfun((lambda x: ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x)))), 'trig')
    h = chebfun((lambda x: ml.ml_add(2, ml.sin(ml.ml_mtimes(ml.pi, x)))))
    g = chebfun((lambda x: ml.exp(x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_power(f, g), ml.ml_power(h, g)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', f)), ml.eps)), 21)
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), 'trig')
    g = chebfun(f, ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(domain(g), ml.ml_horzcat(ml.ml_neg(1), 0, 1)), ml.inf), ml.ml_mtimes(10, ml.eps)), 22)
    return pass_
