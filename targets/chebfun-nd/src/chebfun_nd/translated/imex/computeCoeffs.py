"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@imex/computeCoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def computeCoeffs(K: Any = _UNSET, dt: Any = _UNSET, Lap: Any = _UNSET, _unused_0: Any = _UNSET, S: Any = _UNSET) -> Any:
    schemeCoeffs = ml.ml_empty()
    P = ml.ml_empty()
    Q = ml.ml_empty()
    lufactors = ml.ml_empty()
    nVars = ml.ml_getfield(S, 'numVars')
    N = ml.sqrt(ml.ml_mrdivide(ml.size(Lap, 1), nVars))
    if ml.ml_bool(ml.ml_eq(ml.isa(S, 'spinopsphere'), 1)):
        m = N
        n = N
        P = ml.speye(ml.ml_add(m, 1))
        P = ml.ml_get(P, ml.ML_COLON, ml.ml_colon(1, m))
        P = ml.ml_set_cow(P, 0.5, 1, 1)
        P = ml.ml_set_cow(P, 0.5, ml.ml_add(m, 1), 1)
        Q = ml.speye(ml.ml_add(ml.ml_add(m, 1), 4))
        Q = ml.ml_get(Q, ml.ml_colon(3, ml.ml_add(m, 2)), ml.ML_COLON)
        Q = ml.ml_set_cow(Q, 1, 1, 3)
        Q = ml.ml_set_cow(Q, 1, 1, ml.ml_add(m, 3))
        Msin2 = ml.toeplitz(ml.ml_horzcat(ml.ml_mrdivide(1, 2), 0, ml.ml_mrdivide(ml.ml_neg(1), 4), ml.zeros(1, ml.ml_add(m, 2))))
        Msin2 = ml.sparse(ml.ml_get(Msin2, ml.ML_COLON, ml.ml_colon(3, ml.ml_add(m, 3))))
        Tsin2 = ml.round(ml.ml_mtimes(ml.ml_mtimes(Q, Msin2), P), 15)
        In = ml.speye(n)
        Tsin2 = ml.kron(In, Tsin2)
        schemeCoeffs = ml.ml_setfield(schemeCoeffs, 'precond', ml.kron(ml.speye(nVars), Tsin2))
    if ml.ml_bool(ml.ml_eq(ml.strcmpi(ml.ml_getfield(K, 'scheme'), 'lirk4'), 1)):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.lu, ml.ml_getfield(schemeCoeffs, 'precond'))
        L = _out_0
        U = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.lu, ml.ml_sub(ml.ml_getfield(schemeCoeffs, 'precond'), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(1, 4), dt), Lap)))
        La = _out_0
        Ua = _out_1
        lufactors = ml.cell(2, 2)
        lufactors = ml.ml_cell_set(lufactors, L, 1, 1)
        lufactors = ml.ml_cell_set(lufactors, U, 2, 1)
        lufactors = ml.ml_cell_set(lufactors, La, 1, 2)
        lufactors = ml.ml_cell_set(lufactors, Ua, 2, 2)
    elif ml.ml_bool(ml.ml_eq(ml.strcmpi(ml.ml_getfield(K, 'scheme'), 'imexbdf4'), 1)):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.lu, ml.ml_sub(ml.ml_mtimes(25, ml.ml_getfield(schemeCoeffs, 'precond')), ml.ml_mtimes(ml.ml_mtimes(12, dt), Lap)))
        L = _out_0
        U = _out_1
        lufactors = ml.cell(2, 1)
        lufactors = ml.ml_cell_set(lufactors, L, 1, 1)
        lufactors = ml.ml_cell_set(lufactors, U, 2, 1)
    schemeCoeffs = ml.ml_setfield(schemeCoeffs, 'linmat', Lap)
    schemeCoeffs = ml.ml_setfield(schemeCoeffs, 'lufactors', lufactors)
    return schemeCoeffs
