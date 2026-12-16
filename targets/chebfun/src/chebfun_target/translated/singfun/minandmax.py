"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/minandmax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def minandmax(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        vals = ml.ml_empty()
        pos = ml.ml_empty()
        tol = ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'blowupPrefs'), 'exponentTol')
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.any(ml.ml_getfield(f, 'exponents')))) or ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_getfield(f, 'exponents')), tol))))):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, ml.ml_getfield(f, 'smoothPart'))
            vals = _out_0
            pos = _out_1
        else:
            minF = ml.ml_empty()
            maxF = ml.ml_empty()
            minLoc = ml.ml_empty()
            maxLoc = ml.ml_empty()
            if ml.ml_bool(ml.ml_lt(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 1), ml.ml_neg(tol))):
                fVal = ml.feval(f, ml.ml_neg(1))
                if ml.ml_bool(ml.ml_eq(fVal, ml.inf)):
                    maxF = ml.inf
                    maxLoc = ml.ml_neg(1)
                elif ml.ml_bool(ml.ml_eq(fVal, ml.ml_neg(ml.inf))):
                    minF = ml.ml_neg(ml.inf)
                    minLoc = ml.ml_neg(1)
                else:
                    ml.error('CHEBFUN:SINGFUN:minandmax:boundedness', ml.ml_horzcat("Function has a singularity but isn't infinite at the left ", 'endpoint'))
            if ml.ml_bool(ml.ml_lt(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2), ml.ml_neg(tol))):
                fVal = ml.feval(f, 1)
                if ml.ml_bool(ml.ml_eq(fVal, ml.inf)):
                    maxF = ml.inf
                    maxLoc = 1
                elif ml.ml_bool(ml.ml_eq(fVal, ml.ml_neg(ml.inf))):
                    minF = ml.ml_neg(ml.inf)
                    minLoc = 1
                else:
                    ml.error('CHEBFUN:SINGFUN:minandmax:boundedness', ml.ml_horzcat("Function has a singularity but isn't infinite at the right ", 'endpoint'))
            if ml.ml_bool((ml.ml_bool(ml.isempty(minF)) or ml.ml_bool(ml.isempty(maxF)))):
                fp = ml.diff(f)
                r = ml.roots(fp)
                r = ml.unique(ml.ml_vertcat(ml.ml_neg(1), r, 1))
                if ml.ml_bool(ml.isempty(maxF)):
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.feval(f, r))
                    maxF = _out_0
                    maxIndex = _out_1
                    maxLoc = ml.ml_get(r, maxIndex)
                if ml.ml_bool(ml.isempty(minF)):
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.feval(f, r))
                    minF = _out_0
                    minIndex = _out_1
                    minLoc = ml.ml_get(r, minIndex)
            vals = ml.ml_vertcat(minF, maxF)
            pos = ml.ml_vertcat(minLoc, maxLoc)
        return ml.ml_return_n(_nargout, vals, pos)
