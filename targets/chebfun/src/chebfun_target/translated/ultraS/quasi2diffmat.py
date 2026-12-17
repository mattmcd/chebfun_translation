"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ultraS/quasi2diffmat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def quasi2diffmat(disc: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if disc is not _UNSET:
            disc = ml.ml_copy(disc)
        L = ml.ml_empty()
        S = ml.ml_empty()
        c = ml.fliplr(ml.ml_getfield(disc, 'coeffs'))
        if ml.ml_bool(ml.isempty(ml.ml_getfield(disc, 'outputSpace'))):
            disc = ml.ml_setfield(disc, 'outputSpace', ml.ml_sub(ml.size(c, 2), 1))
        dim = ml.ml_getfield(disc, 'dimension')
        L = ml.sparse(ml.sum(dim), ml.sum(dim))
        for j in ml.ml_iter(ml.ml_colon(1, ml.size(c, 2))):
            L = ml.ml_add(L, ml.ml_mtimes(ml.ml_mtimes(ml.ml_dispatch('convert', disc, ml.ml_sub(j, 1)), ml.ml_dispatch('mult', disc, ml.ml_cell_get(c, j), ml.ml_sub(j, 1))), ml.diff(disc, ml.ml_sub(j, 1))))
        if ml.ml_bool(ml.ml_gt(_nargout, 1)):
            S = ml.ml_dispatch('convert', disc, 0)
        return ml.ml_return_n(_nargout, L, S)
