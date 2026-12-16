"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/compose.m via matlab-backends (NumPy)."""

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
    pref = ml.ml_setfield(pref, 'chebfuneps', ml.max(ml.ml_getfield(pref, 'chebfuneps'), ml.eps))
    pref = ml.ml_setfield(pref, 'sampleTest', ml.false)
    if ml.ml_bool(ml.ml_eq(nfuns, 2)):
        if ml.ml_bool(ml.ml_ne(ml.size(f, 2), ml.size(g, 2))):
            ml.error('CHEBFUN:TRIGTECH:compose:dim', 'Matrix dimensions must agree.')
        pref = ml.ml_setfield(pref, 'minSamples', ml.max(ml.ml_getfield(pref, 'minSamples'), ml.length(g)))
    elif ml.ml_bool(ml.isa(op, 'trigtech')):
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.size(op, 2), 1)) and ml.ml_bool(ml.ml_gt(ml.size(f, 2), 1)))):
            ml.error('CHEBFUN:TRIGTECH:compose:arrval', 'Cannot compose two array-valued TRIGTECH objects.')
        if ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_get(ml.ml_getfield(f, 'values', False), ml.ML_COLON), ml.inf), ml.ml_add(1, ml.ml_mtimes(2, ml.eps)))):
            ml.error('CHEBFUN:TRIGTECH:compose:range', 'The range of f is not contained in the domain of g.')
        pref = ml.ml_setfield(pref, 'minSamples', ml.max(ml.ml_getfield(pref, 'minSamples'), ml.length(op)))
    if ml.ml_bool(ml.ischar(ml.ml_getfield(pref, 'refinementFunction'))):
        if ml.ml_bool(ml.ml_eq(nfuns, 1)):
            op = (lambda f=f, op=op: (lambda x: ml.feval(op, ml.feval(f, x))))()
        else:
            op = (lambda f=f, g=g, op=op: (lambda x: ml.feval(op, ml.feval(f, x), ml.feval(g, x))))()
    f = f.make(op, data, pref)
    if ml.ml_bool(ml.ml_not(ml.ml_getfield(f, 'ishappy'))):
        ml.warning('TRIGTECH:TRIGTECH:compose:convfail', ml.ml_horzcat('Composition with ', ml.func2str(op), ' failed to converge with ', ml.int2str(ml.length(f)), ' points.'))
    return f
