"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@opDiscretization/extractBlock.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def extractBlock(disc: Any = _UNSET, j: Any = _UNSET, k: Any = _UNSET) -> Any:
    if disc is not _UNSET:
        disc = ml.ml_copy(disc)
    if ml.ml_bool(ml.iscell(ml.ml_getfield(ml.ml_getfield(disc, 'source'), 'blocks'))):
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(disc, 'source'), 'blocks', ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(disc, 'source'), 'blocks', False), j, k))
        disc = ml.ml_setfield(disc, 'source', _nested_tmp)
    if ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_getfield(disc, 'dimAdjust')), 1)):
        disc = ml.ml_setfield(disc, 'dimAdjust', ml.ml_get(ml.ml_getfield(disc, 'dimAdjust', False), j, k))
    disc = ml.ml_setfield(disc, 'dimension', ml.ml_add(ml.ml_getfield(disc, 'dimension'), ml.ml_getfield(disc, 'dimAdjust')))
    disc = ml.ml_setfield(disc, 'dimAdjust', 0)
    if ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_getfield(disc, 'projOrder')), 1)):
        disc = ml.ml_setfield(disc, 'projOrder', ml.ml_get(ml.ml_getfield(disc, 'projOrder', False), j))
    return disc
