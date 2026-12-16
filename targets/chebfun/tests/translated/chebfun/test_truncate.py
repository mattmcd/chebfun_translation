"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_truncate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_truncate(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    x = chebfun('x', pref)
    f = ml.sign(x)
    g = ml.ml_dispatch('truncate', f, 10)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(g), 10), 1)
    c = ml.chebcoeffs(g)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(c, ml.ml_end(c, 0, 1)), ml.ml_mrdivide(4, ml.ml_mtimes(9, ml.pi)))), ml.ml_mtimes(10, ml.eps)), 2)
    G = chebfun((lambda x: ml.sign(x)), 'trunc', 10, pref)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(g), 10), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, G), ml.inf), ml.ml_mtimes(10, ml.eps)), 4)
    c = ml.chebcoeffs(g)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(c, ml.ml_end(c, 0, 1)), ml.ml_mrdivide(4, ml.ml_mtimes(9, ml.pi)))), ml.ml_mtimes(10, ml.eps)), 5)
    f = chebfun((lambda x: ml.exp(ml.sin(ml.ml_mtimes(ml.pi, x)))), 'trig', pref)
    g = ml.ml_dispatch('truncate', f, 10)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(g), 10), 6)
    tech = ml.get(ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), 1), 'tech')
    pass_ = ml.ml_set(pass_, ml.isa(tech(), 'trigtech'), 7)
    f = chebfun('exp(sin(t))', ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)))
    p = chebfun(f, 'trunc', 31, 'trig')
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(domain(p), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)))), 8)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, p)), ml.ml_mtimes(100, ml.eps)), 9)
    return pass_
