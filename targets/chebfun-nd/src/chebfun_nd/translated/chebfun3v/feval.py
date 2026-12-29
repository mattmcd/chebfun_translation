"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(F: Any = _UNSET, x: Any = _UNSET, y: Any = _UNSET, z: Any = _UNSET) -> Any:
    vals = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        vals = ml.ml_empty()
        return vals
    nF = ml.ml_getfield(F, 'nComponents')
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(x)) and ml.ml_bool(ml.isnumeric(y)))) and ml.ml_bool(ml.isnumeric(z)))):
        vals = ml.zeros(nF, ml.length(x))
        for jj in ml.ml_iter(ml.ml_colon(1, nF)):
            vals = ml.ml_set_cow(vals, ml.feval(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), x, y, z), jj, ml.ML_COLON)
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(x)) and ml.ml_bool(ml.strcmpi(y, ':')))) and ml.ml_bool(ml.strcmpi(z, ':')))) or ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmpi(x, ':')) and ml.ml_bool(ml.isnumeric(y)))) and ml.ml_bool(ml.strcmpi(z, ':')))))) or ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmpi(x, ':')) and ml.ml_bool(ml.strcmpi(y, ':')))) and ml.ml_bool(ml.isnumeric(z)))))):
        vals = chebfun2v()
        vals = ml.ml_setfield(vals, 'nComponents', nF)
        vals = ml.ml_setfield(vals, 'isTransposed', ml.ml_getfield(F, 'isTransposed'))
        for jj in ml.ml_iter(ml.ml_colon(1, nF)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(vals, 'components'), ml.feval(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), x, y, z), jj)
            vals = ml.ml_setfield(vals, 'components', _nested_tmp)
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(x)) and ml.ml_bool(ml.isnumeric(y)))) and ml.ml_bool(ml.strcmpi(z, ':')))) or ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(x)) and ml.ml_bool(ml.strcmpi(y, ':')))) and ml.ml_bool(ml.isnumeric(z)))))) or ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmpi(x, ':')) and ml.ml_bool(ml.isnumeric(y)))) and ml.ml_bool(ml.isnumeric(z)))))):
        vals = chebfun(ml.zeros(ml.length(x), nF))
        for jj in ml.ml_iter(ml.ml_colon(1, nF)):
            vals = ml.ml_set_cow(vals, ml.feval(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), x, y, z), ml.ML_COLON, jj)
    return vals
