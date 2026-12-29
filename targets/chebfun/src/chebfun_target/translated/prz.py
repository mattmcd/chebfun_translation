"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/prz.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def prz(zj: Any = _UNSET, fj: Any = _UNSET, wj: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if zj is not _UNSET:
            zj = ml.ml_copy(zj)
        if fj is not _UNSET:
            fj = ml.ml_copy(fj)
        if wj is not _UNSET:
            wj = ml.ml_copy(wj)
        pol = ml.ml_empty()
        res = ml.ml_empty()
        zer = ml.ml_empty()
        B = ml.ml_empty()
        ix = ml.find(ml.ml_eq(wj, 0))
        wj = ml.ml_set_cow(wj, ml.ml_empty(), ix)
        fj = ml.ml_set_cow(fj, ml.ml_empty(), ix)
        zj = ml.ml_set_cow(zj, ml.ml_empty(), ix)
        m = ml.length(wj)
        B = ml.eye(ml.ml_add(m, 1))
        B = ml.ml_set_cow(B, 0, 1, 1)
        E = ml.ml_vertcat(ml.ml_horzcat(0, ml.ml_transpose(wj)), ml.ml_horzcat(ml.ones(m, 1), ml.diag(zj)))
        pol = ml.eig(E, B)
        pol = ml.ml_get(pol, ml.ml_not(ml.isinf(pol)))
        N = (lambda fj=fj, wj=wj, zj=zj: (lambda t: ml.ml_mtimes(ml.ml_rdivide(1, ml.bsxfun(ml.ml_sub, t, ml.ml_transpose(zj))), ml.ml_times(fj, wj))))()
        Ddiff = (lambda wj=wj, zj=zj: (lambda t: ml.ml_mtimes(ml.ml_neg(ml.ml_power(ml.ml_rdivide(1, ml.bsxfun(ml.ml_sub, t, ml.ml_transpose(zj))), 2)), wj)))()
        res = ml.ml_rdivide(ml.ml_get(N, pol), ml.ml_get(Ddiff, pol))
        E = ml.ml_vertcat(ml.ml_horzcat(0, ml.ml_transpose(ml.ml_times(wj, fj))), ml.ml_horzcat(ml.ones(m, 1), ml.diag(zj)))
        zer = ml.eig(E, B)
        zer = ml.ml_get(zer, ml.ml_not(ml.isinf(zer)))
        return ml.ml_return_n(_nargout, pol, res, zer)
