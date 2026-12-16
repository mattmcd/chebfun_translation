"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@valsDiscretization/mldivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mldivide(disc: Any = _UNSET, A: Any = _UNSET, b: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if disc is not _UNSET:
            disc = ml.ml_copy(disc)
        v = ml.ml_empty()
        if ml.ml_bool(ml.ml_dispatch('isFactored', disc)):
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.deal, *ml.ml_cell_expand(ml.ml_getfield(disc, 'mldivideData')))
            L = _out_0
            U = _out_1
            p = _out_2
            s = _out_3
        else:
            s = ml.ml_rdivide(1, ml.max(1, ml.max(ml.abs(A), ml.ml_empty(), 2)))
            A = ml.bsxfun(ml.ml_times, s, A)
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.lu, A, 'vector')
            L = _out_0
            U = _out_1
            p = _out_2
            disc = ml.ml_setfield(disc, 'mldivideData', ml.ml_cell((L, U, p, s)))
        sb = ml.ml_times(s, b)
        v = ml.ml_mldivide(U, ml.ml_mldivide(L, ml.ml_get(sb, p)))
        return ml.ml_return_n(_nargout, v, disc)
