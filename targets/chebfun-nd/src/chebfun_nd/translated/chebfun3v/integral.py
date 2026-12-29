"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/integral.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def integral(F: Any = _UNSET, curve: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    pref = ml.ml_empty()
    if ml.ml_bool(ml.ml_ne(ml.ml_getfield(F, 'nComponents'), 3)):
        ml.warning('CHEBFUN:CHEBFUN3V:integral', 'three components are needed as a chebfun3v.')
    else:
        pref = chebfunpref()
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'chebfuneps', ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', curve)))
        pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
        cX = ml.ml_get(curve, ml.ML_COLON, 1)
        cY = ml.ml_get(curve, ml.ML_COLON, 2)
        cZ = ml.ml_get(curve, ml.ML_COLON, 3)
        P_handle = (lambda F=F, cX=cX, cY=cY, cZ=cZ: ml.ml_anon((lambda t: ml.feval(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), ml.ml_get(cX, t), ml.ml_get(cY, t), ml.ml_get(cZ, t))), '@(t)feval(F.components{1},cX(t),cY(t),cZ(t))'))()
        Q_handle = (lambda F=F, cX=cX, cY=cY, cZ=cZ: ml.ml_anon((lambda t: ml.feval(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2), ml.ml_get(cX, t), ml.ml_get(cY, t), ml.ml_get(cZ, t))), '@(t)feval(F.components{2},cX(t),cY(t),cZ(t))'))()
        R_handle = (lambda F=F, cX=cX, cY=cY, cZ=cZ: ml.ml_anon((lambda t: ml.feval(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 3), ml.ml_get(cX, t), ml.ml_get(cY, t), ml.ml_get(cZ, t))), '@(t)feval(F.components{3},cX(t),cY(t),cZ(t))'))()
        P = chebfun(P_handle, ml.ml_getfield(curve, 'domain'), pref)
        Q = chebfun(Q_handle, ml.ml_getfield(curve, 'domain'), pref)
        R = chebfun(R_handle, ml.ml_getfield(curve, 'domain'), pref)
        dc = ml.diff(curve)
        v = ml.sum(ml.ml_add(ml.ml_add(ml.ml_times(P, ml.ml_get(dc, ml.ML_COLON, 1)), ml.ml_times(Q, ml.ml_get(dc, ml.ML_COLON, 2))), ml.ml_times(R, ml.ml_get(dc, ml.ML_COLON, 3))))
    return v
