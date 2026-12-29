"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/biharmonic.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def biharmonic(f: Any = _UNSET) -> Any:
    B = ml.ml_empty()
    diff4x = ml.diff(f, 4, 1)
    diff4y = ml.diff(f, 4, 2)
    diff4z = ml.diff(f, 4, 3)
    diff2x2y = ml.ml_mtimes(2, ml.diff(ml.diff(f, 2, 1), 2, 2))
    diff2x2z = ml.ml_mtimes(2, ml.diff(ml.diff(f, 2, 1), 2, 3))
    diff2y2z = ml.ml_mtimes(2, ml.diff(ml.diff(f, 2, 2), 2, 3))
    vscales = ml.ml_horzcat(ml.ml_dispatch('vscale', diff4x), ml.ml_dispatch('vscale', diff4y), ml.ml_dispatch('vscale', diff4z), ml.ml_dispatch('vscale', diff2x2y), ml.ml_dispatch('vscale', diff2x2z), ml.ml_dispatch('vscale', diff2y2z))
    m = 51
    BVals = ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_dispatch('sample', diff4x, m, m, m), ml.ml_dispatch('sample', diff4y, m, m, m)), ml.ml_dispatch('sample', diff4z, m, m, m)), ml.ml_dispatch('sample', diff2x2y, m, m, m)), ml.ml_dispatch('sample', diff2x2z, m, m, m)), ml.ml_dispatch('sample', diff2y2z, m, m, m))
    BVscale = ml.max(ml.abs(ml.ml_get(BVals, ml.ML_COLON)))
    kappa = ml.ml_mrdivide(ml.sum(vscales), BVscale)
    pref = ml.ml_getfield(chebfunpref(), 'cheb3Prefs')
    eps = ml.ml_getfield(pref, 'chebfun3eps')
    tol = ml.ml_mtimes(eps, kappa)
    B = chebfun3((lambda diff2x2y=diff2x2y, diff2x2z=diff2x2z, diff2y2z=diff2y2z, diff4x=diff4x, diff4y=diff4y, diff4z=diff4z: ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.feval(diff4x, x, y, z), ml.feval(diff4y, x, y, z)), ml.feval(diff4z, x, y, z)), ml.feval(diff2x2y, x, y, z)), ml.feval(diff2x2z, x, y, z)), ml.feval(diff2y2z, x, y, z))), '@(x,y,z)feval(diff4x,x,y,z)+feval(diff4y,x,y,z)+feval(diff4z,x,y,z)+feval(diff2x2y,x,y,z)+feval(diff2x2z,x,y,z)+feval(diff2y2z,x,y,z)'))(), ml.ml_getfield(f, 'domain'), 'eps', tol)
    return B
