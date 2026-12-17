"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@coeffsDiscretization/instantiate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def instantiate(disc: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        M = ml.ml_empty()
        S = ml.ml_empty()
        data = ml.ml_getfield(disc, 'source')
        if ml.ml_bool(ml.isa(data, 'chebmatrix')):
            data = ml.ml_getfield(data, 'blocks')
        if ml.ml_bool(ml.iscell(data)):
            M = ml.cell(ml.size(data))
            S = ml.cell(ml.size(data))
            for j in ml.ml_iter(ml.ml_colon(1, ml.size(data, 1))):
                for k in ml.ml_iter(ml.ml_colon(1, ml.size(data, 2))):
                    discJK = ml.ml_dispatch('extractBlock', disc, j, k)
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'instantiate', discJK)
                    M = ml.ml_cell_set(M, _out_0, j, k)
                    S = ml.ml_cell_set(S, _out_1, j, k)
            return ml.ml_return_n(_nargout, M, S)
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, instantiateOne, disc, data)
            M = _out_0
            S = _out_1
        return ml.ml_return_n(_nargout, M, S)

def instantiateOne(disc: Any = _UNSET, item: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        M = ml.ml_empty()
        S = ml.ml_empty()
        if ml.ml_bool(ml.isa(item, 'operatorBlock')):
            if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(disc, 'coeffs')))):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'quasi2diffmat', disc)
                M = _out_0
                S = _out_1
            else:
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'convertOperator', disc, item)
                M = _out_0
                S = _out_1
        elif ml.ml_bool(ml.isa(item, 'functionalBlock')):
            _out_0, _out_1 = ml.ml_call_nargout(2, convertFunctional, disc, item)
            M = _out_0
            S = _out_1
        elif ml.ml_bool(ml.isa(item, 'chebfun')):
            M = ml.ml_dispatch('toValues', disc, item)
            if ml.ml_bool(ml.ml_getfield(item, 'isTransposed')):
                M = ml.ml_transpose(M)
            S = ml.zeros(ml.size(M))
        elif ml.ml_bool(ml.isnumeric(item)):
            M = item
            S = 1
        else:
            ml.error('COEFFSDISCRETIZATION:instantiate:inputType', 'Unrecognized item type.')
        return ml.ml_return_n(_nargout, M, S)

def convertFunctional(disc: Any = _UNSET, item: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        M = ml.ml_empty()
        S = ml.ml_empty()
        tmp = ml.ml_empty()
        dim = ml.ml_getfield(disc, 'dimension')
        dom = ml.ml_getfield(disc, 'domain')
        tech = ml.ml_getfield(disc, 'returnTech')
        tech = tech()
        valsDisc = ml.ml_getfield(tech, 'returnValsDisc')
        valsDisc = ml.ml_get(valsDisc, item, dim, dom)
        M = ml.ml_dispatch('matrix', valsDisc)
        cumsumDim = ml.ml_horzcat(0, ml.cumsum(dim))
        tmp = ml.cell(1, ml.ml_sub(ml.numel(dom), 1))
        for l in ml.ml_iter(ml.ml_colon(1, ml.numel(tmp))):
            Ml = ml.ml_get(M, ml.ml_add(ml.ml_get(cumsumDim, l), ml.ml_colon(1, ml.ml_get(dim, l))))
            Ml = ml.rot90(Ml)
            tmp = ml.ml_cell_set(tmp, ml.rot90(tech.coeffs2vals(Ml), ml.ml_neg(1)), l)
        M = ml.cell2mat(tmp)
        S = ml.zeros(ml.size(M))
        return ml.ml_return_n(_nargout, M, S)
