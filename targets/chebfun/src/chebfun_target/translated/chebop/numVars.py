"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/numVars.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def numVars(N: Any = _UNSET) -> Any:
    nVars = ml.ml_empty()
    narginN = ml.nargin(N)
    if ml.ml_bool(ml.ml_gt(narginN, 2)):
        nVars = ml.ml_sub(narginN, 1)
    elif ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'numVars')))):
        nVars = ml.ml_getfield(N, 'numVars')
    else:
        NopString = ml.func2str(ml.ml_getfield(N, 'op'))
        firstRightPar = ml.min(ml.strfind(NopString, ')'))
        if ml.ml_bool(ml.isempty(firstRightPar)):
            ml.warning('CHEBFUN:CHEBOP:numVars:numberOfArguments', ml.ml_horzcat('Unable to determine the number of variable that the ', 'chebop\\noperates on. Assuming problem is a scalar problem,', ' results might be\\nunreliable. Please specify the number', ' of variables that the operator\\n', 'operates on via CHEBOP.numVars.'))
            nVars = 1
        else:
            if ml.ml_bool(ml.ml_eq(narginN, 1)):
                firstLeftPar = ml.min(ml.strfind(NopString, '('))
                variableName = ml.ml_get(NopString, ml.ml_colon(ml.ml_add(firstLeftPar, 1), ml.ml_sub(firstRightPar, 1)))
            else:
                firstLeftComma = ml.min(ml.strfind(NopString, ','))
                variableName = ml.ml_get(NopString, ml.ml_colon(ml.ml_add(firstLeftComma, 1), ml.ml_sub(firstRightPar, 1)))
            expression = ml.ml_horzcat(variableName, '{[1-9]+}')
            match = ml.regexp(NopString, expression, 'match')
            if ml.ml_bool(ml.isempty(match)):
                nVars = 1
            else:
                match = ml.strrep(match, ml.ml_horzcat(variableName, '{'), '')
                match = ml.strrep(match, '}', '')
                indx = ml.str2double(match)
                nVars = ml.max(indx)
    return nVars
