"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/atPoint.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
linBlock = LazySymbol('chebfun_target.translated.linBlock._class', 'linBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def atPoint(A: Any = _UNSET, x: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    out = ml.ml_empty()
    out = ml.ml_getfield(A, 'blocks')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'blockSizes', A)
    m = _out_0
    n = _out_1
    for i in ml.ml_iter(ml.find(ml.isinf(ml.ml_ctranspose(ml.ml_get(m, ml.ML_COLON, 1))))):
        for j in ml.ml_iter(ml.ml_colon(1, ml.size(A, 2))):
            item = ml.ml_cell_get(out, i, j)
            if ml.ml_bool(ml.isa(item, 'chebfun')):
                out = ml.ml_cell_set(out, ml.ml_get(item, x), i, j)
            elif ml.ml_bool(ml.isa(item, 'linBlock')):
                out = ml.ml_cell_set(out, ml.ml_mtimes(linBlock.feval(x, ml.ml_getfield(item, 'domain'), *(varargin[0] if varargin else ())), item), i, j)
    if ml.ml_bool(ml.cellfun(ml.isnumeric, out)):
        out = ml.cell2mat(out)
    else:
        out = chebmatrix(out)
    return out
