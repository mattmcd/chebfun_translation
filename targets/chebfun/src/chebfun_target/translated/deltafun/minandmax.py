"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/minandmax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def minandmax(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        vals = ml.ml_empty()
        pos = ml.ml_empty()
        if ml.ml_bool(ml.isempty(f)):
            vals = ml.ml_empty()
            pos = ml.ml_empty()
            return ml.ml_return_n(_nargout, vals, pos)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, ml.ml_getfield(f, 'funPart'))
        vals = _out_0
        pos = _out_1
        f = ml.ml_dispatch('simplifyDeltas', f)
        if ml.ml_bool(ml.isa(f, 'deltafun')):
            deltaMag = ml.ml_getfield(f, 'deltaMag')
            deltaFuns = ml.ml_get(deltaMag, 1, ml.ML_COLON)
            deltaLoc = ml.ml_getfield(f, 'deltaLoc')
            posIdx = ml.find(ml.ml_gt(deltaFuns, 0))
            negIdx = ml.find(ml.ml_lt(deltaFuns, 0))
            if ml.ml_bool(ml.ml_not(ml.isempty(posIdx))):
                vals = ml.ml_set_cow(vals, ml.Inf, 2)
                loc = ml.ml_get(deltaLoc, posIdx)
                pos = ml.ml_set_cow(pos, ml.ml_get(loc, 1), 2)
            if ml.ml_bool(ml.ml_not(ml.isempty(negIdx))):
                vals = ml.ml_set_cow(vals, ml.ml_neg(ml.Inf), 1)
                loc = ml.ml_get(deltaLoc, negIdx)
                pos = ml.ml_set_cow(pos, ml.ml_get(loc, 1), 1)
        return ml.ml_return_n(_nargout, vals, pos)
