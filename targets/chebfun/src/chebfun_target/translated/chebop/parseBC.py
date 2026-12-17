"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/parseBC.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def parseBC(N: Any = _UNSET, BC: Any = _UNSET, type: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    numIn = ml.nargin(N)
    if ml.ml_bool(ml.isempty(BC)):
        result = ml.ml_empty()
    elif ml.ml_bool(ml.isnumeric(BC)):
        result = (lambda BC=BC: (lambda *_varargin: (lambda varargin: setupNumericalConditions(BC, varargin))([list(_varargin)] if _varargin else [])))()
    elif ml.ml_bool(ml.isa(BC, 'function_handle')):
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(numIn, 0)) or ml.ml_bool((ml.ml_bool(ml.ml_eq(numIn, 1)) and ml.ml_bool(ml.ml_eq(ml.nargin(BC), 1)))))) or ml.ml_bool((ml.ml_bool(ml.strcmp(type, 'lrbc')) and ml.ml_bool(ml.ml_eq(ml.nargin(BC), ml.ml_sub(numIn, 1))))))) or ml.ml_bool((ml.ml_bool(ml.strcmp(type, 'lrbc')) and ml.ml_bool(ml.ml_eq(ml.nargin(BC), ml.ml_neg(1))))))) or ml.ml_bool((ml.ml_bool(ml.strcmp(type, 'bc')) and ml.ml_bool(ml.ml_eq(ml.nargin(BC), numIn)))))) or ml.ml_bool((ml.ml_bool(ml.strcmp(type, 'bc')) and ml.ml_bool(ml.ml_eq(ml.nargin(BC), ml.ml_add(numIn, 1))))))):
            if ml.ml_bool((ml.ml_bool(ml.ml_getfield(N, 'vectorize')) and ml.ml_bool(ml.ml_not(ml.strcmp(ml.func2str(BC), ml.vectorize(BC)))))):
                result = N.vectorizeOp(BC)
            else:
                result = BC
        else:
            ml.error('CHEBFUN:CHEBOP:parseBC:inputs', 'Number of inputs to BCs do not match operator.')
    elif ml.ml_bool(ml.strcmpi(BC, 'neumann')):
        if ml.ml_bool(ml.ml_le(numIn, 2)):
            result = (lambda u: ml.diff(u))
        else:
            ml.error('CHEBFUN:CHEBOP:parseBC:neuman', 'Can only assign scalar BCs to scalar problems.')
    elif ml.ml_bool(ml.strcmpi(BC, 'dirichlet')):
        if ml.ml_bool(ml.ml_le(numIn, 2)):
            result = (lambda u: u)
        else:
            ml.error('CHEBFUN:CHEBOP:parseBC:dirichlet', 'Can only assign scalar BCs to scalar problems.')
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.iscell(BC)) and ml.ml_bool(ml.ml_eq(ml.length(BC), 2)))) and ml.ml_bool(ml.ischar(ml.ml_cell_get(BC, 2))))) and ml.ml_bool(ml.isnumeric(ml.ml_cell_get(BC, 1))))):
        ml.warning('CHEBFUN:CHEBOP:parseBC:keywordbc', ml.ml_horzcat('Keyword/value specifications of boundary conditions are ', 'deprecated and may be removed in future versions of Chebfun.'))
        if ml.ml_bool((ml.ml_bool(ml.strcmpi(ml.ml_cell_get(BC, 2), 'neumann')) and ml.ml_bool(ml.ml_le(numIn, 2)))):
            result = (lambda BC=BC: (lambda u: ml.ml_sub(ml.diff(u), ml.ml_cell_get(BC, 1))))()
        elif ml.ml_bool((ml.ml_bool(ml.strcmpi(ml.ml_cell_get(BC, 2), 'dirichlet')) and ml.ml_bool(ml.ml_le(numIn, 2)))):
            result = (lambda BC=BC: (lambda u: ml.ml_sub(u, ml.ml_cell_get(BC, 1))))()
        else:
            ml.error('CHEBFUN:CHEBOP:parseBC:cell', 'Unable to parse cell input to set BC.')
    else:
        ml.error('CHEBFUN:CHEBOP:parseBC:unknown', 'Unsupported format of BCs.')
    return result

def setupNumericalConditions(BC: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    out = ml.ml_empty()
    u = ml.ml_cell_get(varargin, 1)
    if ml.ml_bool(ml.ml_eq(ml.length(u), 1)):
        u = ml.ml_cell_get(u, 1)
        out = ml.ml_sub(u, ml.ml_get(BC, 1))
        for bcCounter in ml.ml_iter(ml.ml_colon(2, ml.length(BC))):
            out = ml.ml_vertcat(out, ml.ml_sub(ml.diff(u, ml.ml_sub(bcCounter, 1)), ml.ml_get(BC, bcCounter)))
    else:
        ml.assert_(ml.ml_eq(ml.length(u), ml.length(BC)), 'CHEBFUN:CHEBOP:parseBC:numberOfConditions', ml.ml_horzcat('The number of initial/final conditions appears to be greater than', ' the number of variables in problem. Specifying boundary ', 'conditions as a vector for systems is only supported for first ', 'order systems.'))
        out = ml.ml_sub(ml.ml_cell_get(u, 1), ml.ml_get(BC, 1))
        for bcCounter in ml.ml_iter(ml.ml_colon(2, ml.length(BC))):
            out = ml.ml_vertcat(out, ml.ml_sub(ml.ml_cell_get(u, bcCounter), ml.ml_get(BC, bcCounter)))
    return out
