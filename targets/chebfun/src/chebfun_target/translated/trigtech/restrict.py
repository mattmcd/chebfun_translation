"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/restrict.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def restrict(f: Any = _UNSET, s: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    data = ml.ml_empty()
    pref = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        F = f
        return F
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.ml_get(s, 1), ml.ml_neg(1))) or ml.ml_bool(ml.ml_gt(ml.ml_get(s, ml.ml_end(s, 0, 1)), 1)))) or ml.ml_bool(ml.any(ml.ml_le(ml.diff(s), 0))))):
        ml.error('TRIGTECH:restrict:badinterval', 'Not a valid interval.')
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(s), 2)) and ml.ml_bool(ml.all(ml.ml_eq(s, ml.ml_horzcat(ml.ml_neg(1), 1)))))):
        F = f
        return F
    numInts = ml.ml_sub(ml.numel(s), 1)
    if ml.ml_bool(ml.ml_gt(numInts, 1)):
        ml.error('CHEBFUN:TRIGTECH:restrict:multIntervals', 'Cannot restrict a TRIGTECH to multiple intervals.')
    op = (lambda f=f, s=s: (lambda x: ml.feval(f, ml.ml_mtimes(ml.ml_mtimes(0.5, ml.ml_horzcat(ml.ml_sub(1, x), ml.ml_add(1, x))), ml.ml_vertcat(ml.ml_get(s, 1), ml.ml_get(s, ml.ml_end(s, 0, 1)))))))()
    data = ml.ml_setfield(data, 'vscale', ml.ml_dispatch('vscale', f))
    pref = ml.ml_getfield(f, 'techPref')
    pref = ml.ml_setfield(pref, 'minSamples', ml.min(ml.length(f), ml.ml_getfield(pref, 'minSamples')))
    F = f.make(op, data, pref)
    if ml.ml_bool((ml.ml_bool(ml.ml_getfield(f, 'ishappy')) and ml.ml_bool(ml.ml_not(ml.ml_getfield(F, 'ishappy'))))):
        ml.error('CHEBFUN:TRIGTECH:restrict:notPeriodic', 'Restrict failed. Perhaps f is not periodic in [s(1), s(2)]?')
    return F
