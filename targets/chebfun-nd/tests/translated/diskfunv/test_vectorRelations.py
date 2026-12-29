"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_vectorRelations.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_vectorRelations() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(3e7, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_add(y, 0.1), x))), '@(x,y)cos((y+.1).*x)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('div', ml.ml_dispatch('grad', f)), ml.ml_dispatch('laplacian', f)), ml.inf), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_dispatch('div', ml.ml_dispatch('curl', f)), ml.inf), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_dispatch('curl', ml.ml_dispatch('grad', f)), ml.inf), tol), 3)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_add(y, x)), ml.sin(ml.ml_mtimes(ml.pi, x)))), '@(x,y)cos(y+x).*sin(pi*x)'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y)sin(pi*x.*y)'))
    F = diskfunv(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('divgrad', F), ml.ml_add(ml.ml_dispatch('diffx', f, 2), ml.ml_dispatch('diffy', g, 2)))), tol), 4)
    return pass_
