"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@valsDiscretization/instantiate.m via matlab-backends (NumPy)."""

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
            for j in ml.ml_iter(ml.ml_colon(1, ml.size(data, 1))):
                for k in ml.ml_iter(ml.ml_colon(1, ml.size(data, 2))):
                    discJK = ml.ml_dispatch('extractBlock', disc, j, k)
                    M = ml.ml_cell_set(M, ml.ml_dispatch('instantiate', discJK), j, k)
        else:
            M = instantiateOne(disc, data)
        S = ml.ml_cell()
        return ml.ml_return_n(_nargout, M, S)

def instantiateOne(disc: Any = _UNSET, item: Any = _UNSET) -> Any:
    if disc is not _UNSET:
        disc = ml.ml_copy(disc)
    A = ml.ml_empty()
    if ml.ml_bool(ml.isa(item, 'linBlock')):
        disc = ml.ml_setfield(disc, 'source', item)
        A = ml.ml_get(ml.ml_getfield(ml.ml_getfield(disc, 'source'), 'stack', False), disc)
    elif ml.ml_bool(ml.isa(item, 'chebfun')):
        A = disc.toValues(item)
    elif ml.ml_bool(ml.isnumeric(item)):
        A = item
    else:
        ml.error('CHEBFUN:VALSDISCRETIZATION:instantiate:instantiateOne', 'Unrecognized item.')
    return A
