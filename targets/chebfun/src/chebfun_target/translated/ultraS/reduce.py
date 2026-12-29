"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ultraS/reduce.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def reduce(disc: Any = _UNSET, A: Any = _UNSET, S: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        PA = ml.ml_empty()
        P = ml.ml_empty()
        PS = ml.ml_empty()
        r = ml.ml_getfield(disc, 'projOrder')
        dim = ml.ml_getfield(disc, 'dimension')
        dimAdjust = ml.ml_get(ml.ml_getfield(disc, 'dimAdjust', False), 1, ml.ML_COLON)
        if ml.ml_bool(ml.ml_eq(ml.numel(dimAdjust), 1)):
            dimAdjust = ml.repmat(dimAdjust, 1, ml.size(A, 2))
        PA = ml.cell(1, ml.size(A, 2))
        P = ml.cell(1, ml.size(A, 2))
        PS = ml.cell(1, ml.size(A, 2))
        for i in ml.ml_iter(ml.ml_colon(1, ml.size(A, 2))):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, reduceOne, disc, ml.ml_get(A, ml.ML_COLON, i), ml.ml_get(S, ml.ML_COLON, i), ml.ml_get(r, i), ml.ml_add(dim, ml.ml_get(dimAdjust, i)))
            PA = ml.ml_cell_set(PA, _out_0, i)
            P = ml.ml_cell_set(P, _out_1, i)
            PS = ml.ml_cell_set(PS, _out_2, i)
        P = ml.blkdiag(*ml.ml_cell_expand(P))
        PA = ml.cell2mat(PA)
        PS = ml.cell2mat(PS)
        return ml.ml_return_n(_nargout, PA, P, PS)

def reduceOne(disc: Any = _UNSET, A: Any = _UNSET, S: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if A is not _UNSET:
            A = ml.ml_copy(A)
        if S is not _UNSET:
            S = ml.ml_copy(S)
        PA = ml.ml_empty()
        P = ml.ml_empty()
        PS = ml.ml_empty()
        P = ml.speye(ml.sum(n))
        v = ml.ml_empty()
        nn = ml.cumsum(ml.ml_horzcat(0, n))
        for k in ml.ml_iter(ml.ml_colon(1, ml.ml_getfield(disc, 'numIntervals'))):
            v = ml.ml_horzcat(v, ml.ml_sub(ml.ml_add(ml.ml_get(nn, k), ml.ml_get(n, k)), ml.ml_colon(0, ml.ml_sub(m, 1))))
        P = ml.ml_set_cow(P, ml.ml_empty(), v, ml.ML_COLON)
        PA = A
        PS = S
        for j in ml.ml_iter(ml.ml_colon(1, ml.numel(PA))):
            if ml.ml_bool(ml.ml_eq(ml.size(P, 2), ml.size(ml.ml_cell_get(A, j), 1))):
                _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(PA, j), ml.ml_empty(), ml.ml_transpose(v), ml.ML_COLON)
                PA = ml.ml_cell_set(PA, _nested_tmp, j)
                _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(PS, j), ml.ml_empty(), ml.ml_transpose(v), ml.ML_COLON)
                PS = ml.ml_cell_set(PS, _nested_tmp, j)
            else:
                PA = ml.ml_cell_set(PA, ml.ml_cell_get(A, j), j)
                PS = ml.ml_cell_set(PS, ml.ml_cell_get(S, j), j)
        PA = ml.cell2mat(PA)
        PS = ml.cell2mat(PS)
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(m, 0)) and ml.ml_bool(ml.ml_lt(ml.size(ml.ml_cell_get(A, 1), 2), ml.sum(n))))):
            P = ml.eye(ml.size(A, 2))
        return ml.ml_return_n(_nargout, PA, P, PS)
