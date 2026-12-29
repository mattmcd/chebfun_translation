"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/divergence.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def divergence(F: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        f = chebfun3()
        return f
    if ml.ml_bool(ml.ml_eq(ml.ml_getfield(F, 'nComponents'), 2)):
        Fc = ml.ml_getfield(F, 'components')
        f = ml.ml_add(ml.diff(ml.ml_cell_get(Fc, 1), 1, 1), ml.diff(ml.ml_cell_get(Fc, 2), 1, 2))
    elif ml.ml_bool(ml.ml_eq(ml.ml_getfield(F, 'nComponents'), 3)):
        Fc = ml.ml_getfield(F, 'components')
        diff1 = ml.diff(ml.ml_cell_get(Fc, 1), 1, 1)
        diff2 = ml.diff(ml.ml_cell_get(Fc, 2), 1, 2)
        diff3 = ml.diff(ml.ml_cell_get(Fc, 3), 1, 3)
        vscales = ml.ml_horzcat(ml.ml_add(ml.ml_dispatch('vscale', diff1), ml.ml_dispatch('vscale', diff2)), ml.ml_dispatch('vscale', diff3))
        m = 51
        LVals = ml.ml_add(ml.ml_add(ml.ml_dispatch('sample', diff1, m, m, m), ml.ml_dispatch('sample', diff2, m, m, m)), ml.ml_dispatch('sample', diff3, m, m, m))
        LVscale = ml.max(ml.abs(ml.ml_get(LVals, ml.ML_COLON)))
        if ml.ml_bool(ml.ml_eq(ml.sum(vscales), 0)):
            f = chebfun3(0)
        else:
            kappa = ml.ml_mrdivide(ml.sum(vscales), LVscale)
            pref = ml.ml_getfield(chebfunpref(), 'cheb3Prefs')
            eps = ml.ml_getfield(pref, 'chebfun3eps')
            tol = ml.ml_mtimes(eps, kappa)
            f = chebfun3((lambda diff1=diff1, diff2=diff2, diff3=diff3: ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.feval(diff1, x, y, z), ml.feval(diff2, x, y, z)), ml.feval(diff3, x, y, z))), '@(x,y,z)feval(diff1,x,y,z)+feval(diff2,x,y,z)+feval(diff3,x,y,z)'))(), ml.ml_getfield(ml.ml_cell_get(Fc, 1), 'domain'), 'eps', tol)
    else:
        ml.error('CHEBFUN:CHEBFUN3V:divergence:notSupported', 'Two or three components are needed.')
    return f
