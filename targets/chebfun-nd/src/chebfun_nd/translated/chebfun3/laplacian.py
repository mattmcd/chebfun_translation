"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/laplacian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def laplacian(f: Any = _UNSET) -> Any:
    L = ml.ml_empty()
    diff1 = ml.diff(f, 2, 1)
    diff2 = ml.diff(f, 2, 2)
    diff3 = ml.diff(f, 2, 3)
    vscales = ml.ml_add(ml.ml_add(ml.ml_dispatch('vscale', diff1), ml.ml_dispatch('vscale', diff2)), ml.ml_dispatch('vscale', diff3))
    if ml.ml_bool(ml.ml_eq(vscales, 0)):
        L = chebfun3(0)
    else:
        m = 51
        LVals = ml.ml_add(ml.ml_add(ml.ml_dispatch('sample', diff1, m, m, m), ml.ml_dispatch('sample', diff2, m, m, m)), ml.ml_dispatch('sample', diff3, m, m, m))
        LVscale = ml.max(ml.abs(ml.ml_get(LVals, ml.ML_COLON)))
        kappa = ml.ml_mrdivide(vscales, LVscale)
        pref = chebfunpref()
        eps = ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps')
        tol = ml.ml_mtimes(eps, kappa)
        L = chebfun3((lambda diff1=diff1, diff2=diff2, diff3=diff3: ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.feval(diff1, x, y, z), ml.feval(diff2, x, y, z)), ml.feval(diff3, x, y, z))), '@(x,y,z)feval(diff1,x,y,z)+feval(diff2,x,y,z)+feval(diff3,x,y,z)'))(), ml.ml_getfield(f, 'domain'), 'eps', tol)
    return L
