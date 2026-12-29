"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/set.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def set(N: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if N is not _UNSET:
        N = ml.ml_copy(N)
    if ml.ml_bool(ml.isempty(N)):
        N = ml.ml_empty()
        return N
    rect = ml.ml_getfield(N, 'domain')
    propertyArgIn = varargin
    while ml.ml_bool(ml.ml_ge(ml.length(propertyArgIn), 2)):
        prop = ml.ml_cell_get(propertyArgIn, 1)
        val = ml.ml_cell_get(propertyArgIn, 2)
        propertyArgIn = ml.ml_get(propertyArgIn, ml.ml_colon(3, ml.ml_end(propertyArgIn, 0, 1)))
        _switch_val = prop
        if ml.ml_bool(ml.ml_eq(_switch_val, 'dom')) or ml.ml_bool(ml.ml_eq(_switch_val, 'domain')):
            if ml.ml_bool(ml.isa(val, 'double')):
                N = ml.ml_setfield(N, 'domain', val)
        elif ml.ml_switch_match(_switch_val, 'bc'):
            N = ml.ml_setfield(N, 'lbc', chebop2.createBC(val, ml.ml_get(rect, ml.ml_colon(3, 4))))
            N = ml.ml_setfield(N, 'rbc', ml.ml_getfield(N, 'lbc'))
            N = ml.ml_setfield(N, 'ubc', chebop2.createBC(val, ml.ml_get(rect, ml.ml_colon(1, 2))))
            N = ml.ml_setfield(N, 'dbc', ml.ml_getfield(N, 'ubc'))
        elif ml.ml_switch_match(_switch_val, 'lbc'):
            N = ml.ml_setfield(N, 'lbc', chebop2.createBC(val, ml.ml_get(rect, ml.ml_colon(3, 4))))
        elif ml.ml_switch_match(_switch_val, 'rbc'):
            N = ml.ml_setfield(N, 'rbc', chebop2.createBC(val, ml.ml_get(rect, ml.ml_colon(3, 4))))
        elif ml.ml_switch_match(_switch_val, 'ubc'):
            N = ml.ml_setfield(N, 'ubc', chebop2.createBC(val, ml.ml_get(rect, ml.ml_colon(1, 2))))
        elif ml.ml_switch_match(_switch_val, 'dbc'):
            N = ml.ml_setfield(N, 'dbc', chebop2.createBC(val, ml.ml_get(rect, ml.ml_colon(1, 2))))
        elif ml.ml_switch_match(_switch_val, 'op'):
            if ml.ml_bool(ml.isa(val, 'function_handle')):
                pass
            else:
                ml.error('CHEBFUN:CHEBOP2:set:opType', 'Operator must be a function handle.')
            N = ml.ml_setfield(N, 'op', val)
        elif ml.ml_switch_match(_switch_val, 'xorder'):
            N = ml.ml_setfield(N, 'xorder', val)
        elif ml.ml_switch_match(_switch_val, 'yorder'):
            N = ml.ml_setfield(N, 'yorder', val)
        elif ml.ml_switch_match(_switch_val, 'coeffs'):
            N = ml.ml_setfield(N, 'coeffs', val)
        elif ml.ml_switch_match(_switch_val, 'U'):
            N = ml.ml_setfield(N, 'U', val)
        elif ml.ml_switch_match(_switch_val, 'S'):
            N = ml.ml_setfield(N, 'S', val)
        elif ml.ml_switch_match(_switch_val, 'V'):
            N = ml.ml_setfield(N, 'V', val)
        elif ml.ml_switch_match(_switch_val, 'rhs'):
            N = ml.ml_setfield(N, 'rhs', val)
        else:
            ml.error('CHEBFUN:CHEBOP2:set:unknownProp', 'Unknown CHEBOP2 property.')
    return N
