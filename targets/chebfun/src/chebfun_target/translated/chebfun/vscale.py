"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/vscale.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vscale(F: Any = _UNSET, supString: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (F, supString) if _a is not _UNSET])
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        out = ml.ml_empty()
        return out
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        ignoreBreaks = 1
    else:
        _switch_val = supString
        if ml.ml_switch_match(_switch_val, 'ess-sup'):
            ignoreBreaks = 1
        elif ml.ml_switch_match(_switch_val, 'sup'):
            ignoreBreaks = 0
        else:
            ml.error('CHEBFUN:CHEBFUN:vscale:unknownFlag', 'unknown flag passed.')
    out = 0
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
        v = ml.get(ml.ml_get(F, k), 'vscale-local')
        out = ml.max(out, ml.max(ml.ml_get(v, ml.ML_COLON)))
        if ml.ml_bool(ml.ml_not(ignoreBreaks)):
            out = ml.max(out, ml.max(ml.abs(ml.ml_get(ml.ml_getfield(ml.ml_get(F, k), 'pointValues', False), ml.ML_COLON))))
    return out
