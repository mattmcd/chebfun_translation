"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/dispData.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def dispData(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        name = ml.ml_empty()
        data = ml.ml_empty()
        exps = ml.ml_empty()
        numFuns = ml.numel(ml.ml_getfield(f, 'funs'))
        exps = ml.zeros(numFuns, 2)
        for j in ml.ml_iter(ml.ml_colon(1, numFuns)):
            infoJ = ml.ml_dispatch('dispData', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), j))
            if ml.ml_bool(ml.ml_not(ml.isempty(infoJ))):
                numInfo = ml.numel(infoJ)
                for k in ml.ml_iter(ml.ml_colon(1, numInfo)):
                    infoJK = ml.ml_cell_get(infoJ, k)
                    if ml.ml_bool(ml.strcmpi('exponents', ml.ml_getfield(infoJK, 'name'))):
                        exps = ml.ml_set_cow(exps, ml.ml_getfield(infoJK, 'data'), j, ml.ML_COLON)
        name = ' '
        data = ml.cell(j, 1)
        if ml.ml_bool(ml.any(ml.ml_get(exps, ml.ML_COLON))):
            name = '  endpoint exponents'
            for j in ml.ml_iter(ml.ml_colon(1, numFuns)):
                data = ml.ml_cell_set(data, ml.ml_horzcat('        ', '[', ml.num2str(ml.ml_get(exps, j, 1), '%2.2g'), '      ', ml.num2str(ml.ml_get(exps, j, 2), '%2.2g'), ']', '  '), j)
        elif ml.ml_bool(ml.ml_not(ml.isempty(infoJ))):
            name = ml.ml_getfield(ml.ml_cell_get(infoJ, 1), 'name')
        return ml.ml_return_n(_nargout, name, data)
