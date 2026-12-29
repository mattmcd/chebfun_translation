"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_div.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_div() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    u = diskfunv()
    f = ml.ml_dispatch('div', u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_and(ml.isempty(f), ml.isa(f, 'diskfun')), 1)
    F = diskfunv(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'))
    divF = ml.ml_add(ml.diff(ml.ml_get(F, 1), 1, 1), ml.diff(ml.ml_get(F, 2), 2, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(divF, ml.ml_dispatch('divergence', F))), tol), 2)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_mtimes(0, x)), '@(x,y)0*x'))
    u = diskfunv(f, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_dispatch('div', u)), tol), 3)
    f = diskfun(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('laplacian', f), ml.ml_dispatch('divergence', ml.ml_dispatch('gradient', f)))), tol), 4)
    divergenceu = ml.ml_dispatch('divergence', u)
    divu = ml.ml_dispatch('div', u)
    pass_ = ml.ml_set_cow(pass_, ml.isequal(divu, divergenceu), 5)
    return pass_
