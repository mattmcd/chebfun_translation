"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def compose(f: Any = _UNSET, op: Any = _UNSET, g: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, op, g, data, pref) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    if ml.ml_bool(ml.ml_lt(_nargin, 5)):
        pref = f.techPref()
    else:
        pref = f.techPref(pref)
    if ml.ml_bool(ml.ml_lt(_nargin, 4)):
        data = ml.struct()
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(g)))):
        nfuns = 1
    else:
        nfuns = 2
    pref = ml.ml_setfield(pref, 'minSamples', ml.max(ml.ml_getfield(pref, 'minSamples'), ml.length(f)))
    pref = ml.ml_setfield(pref, 'chebfuneps', ml.max(ml.eps, ml.ml_getfield(pref, 'chebfuneps')))
    pref = ml.ml_setfield(pref, 'sampleTest', ml.false)
    if ml.ml_bool(ml.ml_eq(nfuns, 2)):
        pref = ml.ml_setfield(pref, 'minSamples', ml.max(ml.ml_getfield(pref, 'minSamples'), ml.length(g)))
    elif ml.ml_bool(ml.isa(op, 'chebtech')):
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.size(op, 2), 1)) and ml.ml_bool(ml.ml_gt(ml.size(f, 2), 1)))):
            ml.error('CHEBFUN:CHEBTECH:compose:arrval', 'Cannot compose two array-valued CHEBTECH objects.')
        pref = ml.ml_setfield(pref, 'minSamples', ml.max(ml.ml_getfield(pref, 'minSamples'), ml.length(op)))
    if ml.ml_bool(ml.ischar(ml.ml_getfield(pref, 'refinementFunction'))):
        if ml.ml_bool(ml.ml_eq(nfuns, 1)):
            op = (lambda f=f, op=op: (lambda x: ml.feval(op, ml.feval(f, x))))()
        else:
            op = (lambda f=f, g=g, op=op: (lambda x: ml.feval(op, ml.feval(f, x), ml.feval(g, x))))()
    f = f.make(op, data, pref)
    return f
