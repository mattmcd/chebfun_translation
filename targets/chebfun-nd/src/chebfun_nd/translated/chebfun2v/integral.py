"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/integral.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def integral(F: Any = _UNSET, c: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    pref = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(ml.ml_getfield(F, 'nComponents'), 3)):
        ml.warning('CHEBFUN:CHEBFUN2V:integral:thirdComponent', 'Ignoring third component of chebfun2v.')
    pref = chebfunpref()
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'chebfuneps', ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', c)))
    pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
    F1_handle = (lambda F=F, c=c: ml.ml_anon((lambda t: ml.feval(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), ml.real(ml.ml_get(c, t)), ml.imag(ml.ml_get(c, t)))), '@(t)feval(F.components{1},real(c(t)),imag(c(t)))'))()
    F2_handle = (lambda F=F, c=c: ml.ml_anon((lambda t: ml.feval(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2), ml.real(ml.ml_get(c, t)), ml.imag(ml.ml_get(c, t)))), '@(t)feval(F.components{2},real(c(t)),imag(c(t)))'))()
    F1 = chebfun(F1_handle, ml.ml_getfield(c, 'domain'), pref)
    F2 = chebfun(F2_handle, ml.ml_getfield(c, 'domain'), pref)
    dc = ml.diff(c)
    v = ml.sum(ml.ml_add(ml.ml_times(F1, ml.real(dc)), ml.ml_times(F2, ml.imag(dc))))
    return v
