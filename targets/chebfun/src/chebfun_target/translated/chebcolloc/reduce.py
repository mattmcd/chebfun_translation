"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc/reduce.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
barymat = LazySymbol('chebfun_target.translated.barymat', 'barymat')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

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
        for k in ml.ml_iter(ml.ml_colon(1, ml.size(A, 2))):
            _out_0, _out_1 = ml.ml_call_nargout(2, reduceOne, disc, ml.ml_get(A, ml.ML_COLON, k), ml.ml_get(r, k), ml.ml_add(dim, ml.ml_get(dimAdjust, k)))
            PA = ml.ml_cell_set(PA, _out_0, k)
            P = ml.ml_cell_set(P, _out_1, k)
        P = ml.blkdiag(*ml.ml_cell_expand(P))
        PA = ml.cell2mat(PA)
        PS = P
        return ml.ml_return_n(_nargout, PA, P, PS)

def reduceOne(disc: Any = _UNSET, A: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if disc is not _UNSET:
            disc = ml.ml_copy(disc)
        PA = ml.ml_empty()
        P = ml.ml_empty()
        domain = ml.ml_getfield(disc, 'domain')
        numInt = ml.ml_getfield(disc, 'numIntervals')
        P = ml.cell(1, numInt)
        for k in ml.ml_iter(ml.ml_colon(1, numInt)):
            disc = ml.ml_setfield(disc, 'domain', ml.ml_get(domain, ml.ml_colon(k, ml.ml_add(k, 1))))
            disc = ml.ml_setfield(disc, 'dimension', ml.ml_sub(ml.ml_get(n, k), m))
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'equationPoints', disc)
            xOut = _out_0
            ignored = _out_1
            ignored = _out_2
            tOut = _out_3
            disc = ml.ml_setfield(disc, 'dimension', ml.ml_get(n, k))
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'functionPoints', disc)
            xIn = _out_0
            ignored = _out_1
            baryWt = _out_2
            tIn = _out_3
            P = ml.ml_cell_set(P, barymat(xOut, xIn, baryWt, tOut, tIn, 1), k)
        P = ml.blkdiag(*ml.ml_cell_expand(P))
        PA = ml.cell(ml.size(A))
        for j in ml.ml_iter(ml.ml_colon(1, ml.numel(A))):
            if ml.ml_bool(ml.ml_eq(ml.size(P, 2), ml.size(ml.ml_cell_get(A, j), 1))):
                PA = ml.ml_cell_set(PA, ml.ml_mtimes(P, ml.ml_cell_get(A, j)), j)
            else:
                PA = ml.ml_cell_set(PA, ml.ml_cell_get(A, j), j)
        PA = ml.cell2mat(PA)
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(m, 0)) and ml.ml_bool(ml.ml_lt(ml.size(ml.ml_cell_get(A, 1), 2), ml.sum(n))))):
            P = ml.eye(ml.size(A, 2))
        return ml.ml_return_n(_nargout, PA, P)
