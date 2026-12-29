"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/vertcat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vertcat(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if varargin is not _UNSET:
        varargin = ml.ml_copy(varargin)
    out = ml.ml_empty()
    numElements = ml.ml_empty()
    isCheb = ml.cellfun('isclass', varargin, 'chebfun')
    chebfun1 = ml.ml_cell_get(varargin, ml.find(isCheb, 1, 'first'))
    if ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(ml.ml_getfield(ml.ml_get(chebfun1, 1), 'isTransposed'), ml.cellfun((lambda f: ml.double(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed'))), ml.ml_get(varargin, isCheb)))))):
        ml.error('CHEBFUN:CHEBFUN:vertcat:transpose', 'Dimensions of matrices being concatenated are not consistent. ')
    numElements = ml.cellfun((lambda u: ml.numel(u)), varargin)
    numElements = ml.ml_set_cow(numElements, ml.cellfun((lambda u: ml.min(ml.size(u))), ml.ml_get(varargin, isCheb)), isCheb)
    if ml.ml_bool(ml.any(ml.ml_gt(numElements, 1))):
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
            varargin = ml.ml_cell_set(varargin, chebmatrix(ml.num2cell(ml.ml_cell_get(varargin, k))), k)
        out = ml.ml_vertcat(*(varargin[0] if varargin else ()))
        ml.warning('CHEBFUN:CHEBFUN:vertcat:join', ml.ml_horzcat('Vertical concatenation of CHEBFUN objects now produces a CHEBMATRIX\\n', 'The V4 behaviour can be reproduced using the JOIN() method.'))
        ml.warning('off', 'CHEBFUN:CHEBFUN:vertcat:join')
        return out
    if ml.ml_bool(ml.ml_getfield(ml.ml_get(chebfun1, 1), 'isTransposed')):
        args = ml.cellfun(ml.ml_transpose, varargin, 'UniformOutput', ml.false)
        out = ml.ml_ctranspose(ml.ml_horzcat(*ml.ml_cell_expand(args)))
    else:
        out = chebmatrix(ml.ml_transpose(varargin))
    return out
