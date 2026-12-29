"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinopsphere/discretize.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def discretize(S: Any = _UNSET, N: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        L = ml.ml_empty()
        Nc = ml.ml_empty()
        P = ml.ml_empty()
        Q = ml.ml_empty()
        inputs = ml.ml_empty()
        funcL = ml.ml_getfield(S, 'lin')
        nVars = ml.nargin(funcL)
        func = ml.functions(funcL)
        wrk = ml.ml_cell_get(ml.ml_getfield(func, 'workspace', False), 1)
        names = ml.fieldnames(wrk)
        if ml.ml_bool(ml.ml_eq(ml.isempty(names), 0)):
            lengthNames = ml.size(names, 1)
            for k in ml.ml_iter(ml.ml_colon(1, lengthNames)):
                ml.eval(ml.sprintf('%s = wrk.(names{k});', ml.ml_cell_get(names, k)))
        m = N
        n = N
        Dm = ml.spdiags(ml.ml_mtimes(1j, ml.ml_ctranspose(ml.ml_horzcat(0, ml.ml_colon(ml.ml_add(ml.ml_mrdivide(ml.ml_neg(m), 2), 1), ml.ml_sub(ml.ml_mrdivide(m, 2), 1))))), 0, m, n)
        D2m = ml.spdiags(ml.ml_neg(ml.ml_power(ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(m), 2), ml.ml_sub(ml.ml_mrdivide(m, 2), 1)), ml.ml_ctranspose(2))), 0, m, n)
        D2n = ml.spdiags(ml.ml_neg(ml.ml_power(ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(n), 2), ml.ml_sub(ml.ml_mrdivide(n, 2), 1)), ml.ml_ctranspose(2))), 0, m, n)
        Im = ml.speye(m)
        In = ml.speye(n)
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
        Mcossin = ml.toeplitz(ml.ml_horzcat(0, 0, ml.ml_mrdivide(1j, 4), ml.zeros(1, ml.ml_add(m, 2))))
        Mcossin = ml.sparse(ml.ml_get(Mcossin, ml.ML_COLON, ml.ml_colon(3, ml.ml_add(m, 3))))
        Tcossin = ml.round(ml.ml_mtimes(ml.ml_mtimes(Q, Mcossin), P), 15)
        lapmat = ml.ml_add(ml.kron(In, ml.ml_add(ml.ml_mtimes(Tsin2, D2m), ml.ml_mtimes(Tcossin, Dm))), ml.kron(D2n, Im))
        strL = ml.func2str(funcL)
        str_ = ml.strrep(strL, 'laplacian', '')
        str_ = ml.strrep(str_, 'lap', '')
        func = ml.eval(str_)
        inputs = ml.cell(1, nVars)
        for k in ml.ml_iter(ml.ml_colon(1, nVars)):
            inputs = ml.ml_cell_set(inputs, 1, k)
        A = ml.feval(func, *ml.ml_cell_expand(inputs))
        L = ml.cell(nVars, 1)
        for k in ml.ml_iter(ml.ml_colon(1, nVars)):
            L = ml.ml_cell_set(L, ml.ml_mtimes(ml.ml_get(A, k), lapmat), k)
        L = ml.blkdiag(*ml.ml_cell_expand(L))
        Nc = 1
        return ml.ml_return_n(_nargout, L, Nc)
