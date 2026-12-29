"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@expinteg/oneStep.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def oneStep(K: Any = _UNSET, _unused_0: Any = _UNSET, schemeCoeffs: Any = _UNSET, Nc: Any = _UNSET, Nv: Any = _UNSET, nVars: Any = _UNSET, S: Any = _UNSET, uSol: Any = _UNSET, NuSol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if uSol is not _UNSET:
            uSol = ml.ml_copy(uSol)
        if NuSol is not _UNSET:
            NuSol = ml.ml_copy(NuSol)
        NvSol = ml.ml_empty()
        vSol = ml.ml_empty()
        s = ml.ml_getfield(K, 'stages')
        q = ml.ml_getfield(K, 'steps')
        N = ml.ml_mrdivide(ml.size(ml.ml_cell_get(uSol, 1), 1), nVars)
        v2c = ml.ml_dispatch('getVals2CoeffsTransform', S)
        c2v = ml.ml_dispatch('getCoeffs2ValsTransform', S)
        A = ml.ml_getfield(schemeCoeffs, 'A')
        B = ml.ml_getfield(schemeCoeffs, 'B')
        E = ml.ml_getfield(schemeCoeffs, 'E')
        U = ml.ml_getfield(schemeCoeffs, 'U')
        V = ml.ml_getfield(schemeCoeffs, 'V')
        vSol = ml.cell(s, 1)
        NvSol = ml.cell(s, 1)
        vSol = ml.ml_cell_set(vSol, ml.ml_cell_get(uSol, 1), 1)
        NvSol = ml.ml_cell_set(NvSol, ml.ml_cell_get(NuSol, 1), 1)
        for i in ml.ml_iter(ml.ml_colon(2, s)):
            vSol = ml.ml_cell_set(vSol, ml.ml_times(ml.ml_cell_get(E, i), ml.ml_cell_get(vSol, 1)), i)
            for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(i, 1))):
                if ml.ml_bool(ml.ml_eq(ml.isempty(ml.ml_cell_get(A, i, j)), 0)):
                    vSol = ml.ml_cell_set(vSol, ml.ml_add(ml.ml_cell_get(vSol, i), ml.ml_times(ml.ml_cell_get(A, i, j), ml.ml_cell_get(NvSol, j))), i)
            for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(q, 1))):
                if ml.ml_bool(ml.ml_eq(ml.isempty(ml.ml_cell_get(U, i, j)), 0)):
                    vSol = ml.ml_cell_set(vSol, ml.ml_add(ml.ml_cell_get(vSol, i), ml.ml_times(ml.ml_cell_get(U, i, j), ml.ml_cell_get(NuSol, ml.ml_add(j, 1)))), i)
            vals = ml.ml_get(c2v, ml.ml_get(ml.ml_cell_get(vSol, i), ml.ml_colon(1, N), ml.ML_COLON, ml.ML_COLON))
            for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(nVars, 1))):
                idx = ml.ml_add(ml.ml_mtimes(k, N), 1)
                vals = ml.ml_vertcat(vals, ml.ml_get(c2v, ml.ml_get(ml.ml_cell_get(vSol, i), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON)))
            vals = ml.ml_get(Nv, vals)
            coeffs = ml.ml_get(v2c, ml.ml_get(vals, ml.ml_colon(1, N), ml.ML_COLON, ml.ML_COLON))
            for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(nVars, 1))):
                idx = ml.ml_add(ml.ml_mtimes(k, N), 1)
                coeffs = ml.ml_vertcat(coeffs, ml.ml_get(v2c, ml.ml_get(vals, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON)))
            NvSol = ml.ml_cell_set(NvSol, ml.ml_times(Nc, coeffs), i)
        sol = ml.ml_times(ml.ml_cell_get(E, ml.ml_add(s, 1)), ml.ml_cell_get(vSol, 1))
        for i in ml.ml_iter(ml.ml_colon(1, s)):
            if ml.ml_bool(ml.ml_eq(ml.isempty(ml.ml_cell_get(B, i)), 0)):
                sol = ml.ml_add(sol, ml.ml_times(ml.ml_cell_get(B, i), ml.ml_cell_get(NvSol, i)))
        for i in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(q, 1))):
            if ml.ml_bool(ml.ml_eq(ml.isempty(ml.ml_cell_get(V, i)), 0)):
                sol = ml.ml_add(sol, ml.ml_times(ml.ml_cell_get(V, i), ml.ml_cell_get(NuSol, ml.ml_add(i, 1))))
        if ml.ml_bool(ml.ml_eq(q, 1)):
            uSol = ml.ml_cell_set(uSol, sol, 1)
        else:
            uSol = ml.ml_transpose(ml.ml_cell((sol, ml.ml_cell_get(uSol, ml.ml_colon(1, ml.ml_sub(ml.ml_end(uSol, 0, 1), 1))))))
        vals = ml.ml_get(c2v, ml.ml_get(ml.ml_cell_get(uSol, 1), ml.ml_colon(1, N), ml.ML_COLON, ml.ML_COLON))
        for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(nVars, 1))):
            idx = ml.ml_add(ml.ml_mtimes(k, N), 1)
            vals = ml.ml_vertcat(vals, ml.ml_get(c2v, ml.ml_get(ml.ml_cell_get(uSol, 1), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON)))
        vals = ml.ml_get(Nv, vals)
        coeffs = ml.ml_get(v2c, ml.ml_get(vals, ml.ml_colon(1, N), ml.ML_COLON, ml.ML_COLON))
        for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(nVars, 1))):
            idx = ml.ml_add(ml.ml_mtimes(k, N), 1)
            coeffs = ml.ml_vertcat(coeffs, ml.ml_get(v2c, ml.ml_get(vals, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON)))
        Nsol = ml.ml_times(Nc, coeffs)
        if ml.ml_bool(ml.ml_eq(q, 1)):
            NuSol = ml.ml_cell_set(NuSol, Nsol, 1)
        else:
            NuSol = ml.ml_transpose(ml.ml_cell((Nsol, ml.ml_cell_get(NuSol, ml.ml_colon(1, ml.ml_sub(ml.ml_end(NuSol, 0, 1), 1))))))
        return ml.ml_return_n(_nargout, uSol, NuSol)
