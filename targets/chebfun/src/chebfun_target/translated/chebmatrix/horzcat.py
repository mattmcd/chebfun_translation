"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/horzcat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def horzcat(*_varargin: Any) -> Any:
    _nargin = 0 + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    if varargin is not _UNSET:
        varargin = ml.ml_copy(varargin)
    C = ml.ml_empty()
    B = ml.ml_empty()
    blocks = ml.ml_empty()
    isemp = ml.cellfun(ml.isempty, varargin)
    varargin = ml.ml_set_cow(varargin, ml.ml_empty(), isemp)
    _nargin = ml.length(varargin)
    blocks = ml.cell(1, _nargin)
    for n in ml.ml_iter(ml.ml_colon(1, _nargin)):
        item = ml.ml_cell_get(varargin, n)
        if ml.ml_bool(ml.isa(item, 'chebmatrix')):
            blocks = ml.ml_cell_set(blocks, ml.ml_getfield(item, 'blocks'), n)
        elif ml.ml_bool((ml.ml_bool(ml.isa(item, 'linBlock')) or ml.ml_bool(ml.isa(item, 'chebfun')))):
            blocks = ml.ml_cell_set(blocks, ml.ml_cell((item,)), n)
        elif ml.ml_bool(ml.ml_not(ml.isempty(item))):
            blocks = ml.ml_cell_set(blocks, ml.num2cell(item), n)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.cellfun, ml.size, blocks)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.all(ml.ml_eq(m, ml.ml_get(m, 1)))):
        B = ml.cell(ml.ml_get(m, 1), ml.sum(n))
    else:
        ml.error('CHEBFUN:CHEBMATRIX:horzcat:sizeMismatch', 'Incompatible row sizes.')
    cs = ml.ml_horzcat(0, ml.cumsum(n))
    for j in ml.ml_iter(ml.ml_colon(1, _nargin)):
        B = ml.ml_set_cow(B, ml.ml_cell_get(blocks, j), ml.ML_COLON, ml.ml_add(ml.ml_get(cs, j), ml.ml_colon(1, ml.ml_get(n, j))))
    C = chebmatrix(B)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'blockSizes', C)
    row = _out_0
    col = _out_1
    if ml.ml_bool(ml.any(ml.any(ml.bsxfun(ml.ml_ne, ml.ml_get(row, ml.ML_COLON, 1), row)))):
        ml.error('CHEBFUN:CHEBMATRIX:horzcat:blockSizeMismatch', 'Block row sizes must be the same.')
    return C
