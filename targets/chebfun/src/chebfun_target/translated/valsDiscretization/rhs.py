"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@valsDiscretization/rhs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rhs(disc: Any = _UNSET, f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    b = ml.ml_empty()
    xOut = ml.ml_dispatch('equationPoints', disc)
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'blocks')))):
        if ml.ml_bool(ml.ml_not(ml.isnumeric(ml.ml_cell_get(ml.ml_getfield(f, 'blocks', False), k)))):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'blocks'), ml.feval(ml.ml_cell_get(ml.ml_getfield(f, 'blocks', False), k), xOut), k)
            f = ml.ml_setfield(f, 'blocks', _nested_tmp)
    b = ml.cell2mat(ml.ml_getfield(f, 'blocks'))
    L = ml.ml_getfield(disc, 'source')
    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(L, 'constraint')))):
        b = ml.ml_vertcat(ml.ml_getfield(ml.ml_getfield(L, 'constraint'), 'values'), b)
    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(L, 'continuity')))):
        b = ml.ml_vertcat(ml.ml_getfield(ml.ml_getfield(L, 'continuity'), 'values'), b)
    return b
