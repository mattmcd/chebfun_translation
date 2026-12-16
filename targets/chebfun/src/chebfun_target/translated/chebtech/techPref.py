"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/techPref.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def techPref(inPref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (inPref,) if _a is not _UNSET])
    outPref = ml.ml_empty()
    outPref = ml.ml_setfield(outPref, 'chebfuneps', ml.ml_mpower(2, ml.ml_neg(52)))
    outPref = ml.ml_setfield(outPref, 'minSamples', 17)
    outPref = ml.ml_setfield(outPref, 'maxLength', ml.ml_add(ml.ml_mpower(2, 16), 1))
    outPref = ml.ml_setfield(outPref, 'fixedLength', ml.NaN)
    outPref = ml.ml_setfield(outPref, 'extrapolate', ml.false)
    outPref = ml.ml_setfield(outPref, 'sampleTest', ml.true)
    outPref = ml.ml_setfield(outPref, 'refinementFunction', 'nested')
    outPref = ml.ml_setfield(outPref, 'happinessCheck', 'standard')
    outPref = ml.ml_setfield(outPref, 'useTurbo', ml.false)
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        validPrefs = ml.fieldnames(outPref)
        for givenPref in ml.ml_iter(ml.ml_transpose(ml.fieldnames(inPref))):
            givenPref = ml.ml_cell_get(givenPref, 1)
            if ml.ml_bool(ml.ml_not(ml.any(ml.strcmp(givenPref, validPrefs)))):
                ml.warning('CHEBFUN:CHEBTECH:techPref:unknownPref', ml.ml_horzcat("Unrecognized input preference '", givenPref, "'."))
        outPref = chebfunpref.mergeTechPrefs(outPref, inPref)
    return outPref
