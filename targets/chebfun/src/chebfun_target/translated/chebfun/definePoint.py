"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/definePoint.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def definePoint(f: Any = _UNSET, s: Any = _UNSET, v: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(s)):
        return f
    if ml.ml_bool(ml.ml_eq(ml.numel(f), 1)):
        f = columnDefinePoint(f, s, v)
    else:
        if ml.ml_bool(ml.ml_eq(ml.size(v, ml.ml_sub(2, ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed'))), 1)):
            v = ml.repmat(v, 1, ml.ml_dispatch('numColumns', f))
        if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
            v = ml.ml_transpose(v)
        for k in ml.ml_iter(ml.numel(f)):
            f = ml.ml_set_cow(f, columnDefinePoint(ml.ml_get(f, k), s, ml.ml_get(v, ml.ML_COLON, k)), k)
    return f

def columnDefinePoint(f: Any = _UNSET, s: Any = _UNSET, v: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(v)):
        ml.error('CHEBFUN:CHEBFUN:definePoint:columnDefinePoint:conversion', 'Cannot assign empty values to points.')
    elif ml.ml_bool(ml.ml_not(ml.isa(v, 'numeric'))):
        ml.error('CHEBFUN:CHEBFUN:definePoint:columnDefinePoint:conversion', ml.ml_horzcat('Conversion to numeric from ', ml.class_(v), ' is not possible.'))
    elif ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.min(s), ml.ml_get(ml.ml_getfield(f, 'domain', False), 1))) or ml.ml_bool(ml.ml_gt(ml.max(s), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)))))):
        ml.error('CHEBFUN:CHEBFUN:definePoint:columnDefinePoint:outbounds', 'Cannot introduce points outside the domain.')
    if ml.ml_bool(ml.ml_not(ml.ml_getfield(f, 'isTransposed'))):
        dim = 2
    else:
        dim = 1
    numCols = ml.size(f, dim)
    if ml.ml_bool(ml.ml_eq(ml.length(v), 1)):
        v = ml.repmat(v, ml.numel(s), numCols)
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.size(v, 2), numCols)) and ml.ml_bool(ml.ml_eq(ml.size(v, 1), 1)))):
        v = ml.repmat(v, ml.numel(s), 1)
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(numCols, 1)) and ml.ml_bool(ml.ml_eq(ml.min(ml.size(v)), 1)))) and ml.ml_bool(ml.ml_eq(ml.length(v), ml.length(s))))):
        v = ml.ml_get(v, ml.ML_COLON)
    elif ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.numel(s), ml.size(v, 1))) or ml.ml_bool(ml.ml_ne(numCols, ml.size(v, 2))))):
        ml.error('CHEBFUN:CHEBFUN:definePoint:columnDefinePoint:dimensions', 'Subscripted assignment dimension mismatch.')
    sNew = ml.ml_ctranspose(ml.ml_vertcat(ml.ml_get(ml.ml_getfield(f, 'domain', False), 1), ml.ml_get(s, ml.ML_COLON), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))))
    sNew = ml.unique(sNew)
    f = ml.ml_dispatch('restrict', f, sNew)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ismember, s, ml.ml_getfield(f, 'domain'))
    mem = _out_0
    loc = _out_1
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'pointValues'), ml.ml_get(v, mem, ml.ML_COLON), loc, ml.ML_COLON)
    f = ml.ml_setfield(f, 'pointValues', _nested_tmp)
    return f
