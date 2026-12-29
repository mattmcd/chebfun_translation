"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigspec/convertOperator.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def convertOperator(disc: Any = _UNSET, item: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        M = ml.ml_empty()
        S = ml.ml_empty()
        dim = ml.ml_getfield(disc, 'dimension')
        dom = ml.ml_getfield(disc, 'domain')
        tech = ml.ml_getfield(disc, 'returnTech')
        tech = tech()
        valsDisc = ml.ml_getfield(tech, 'returnValsDisc')
        valsDisc = ml.ml_get(valsDisc, item, dim, dom)
        M = ml.ml_dispatch('matrix', valsDisc)
        S = ml.ml_empty()
        M = tech.vals2coeffs(ml.ml_transpose(tech.coeffs2vals(ml.ml_transpose(M))))
        M_flat = ml.ml_get(M, ml.ML_COLON)
        tol = ml.ml_mtimes(ml.norm(M_flat, ml.inf), 1e-10)
        if ml.ml_bool(ml.ml_lt(ml.norm(ml.imag(M_flat), ml.inf), ml.ml_mtimes(10, tol))):
            M = ml.real(M)
        elif ml.ml_bool(ml.ml_lt(ml.norm(ml.real(M_flat), ml.inf), ml.ml_mtimes(10, tol))):
            M = ml.imag(M)
        M = ml.ml_set_cow(M, 0, ml.ml_lt(ml.abs(M), tol))
        if ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(ml.nnz(M), ml.numel(M)), 0.1)):
            M = ml.sparse(M)
        return ml.ml_return_n(_nargout, M, S)
