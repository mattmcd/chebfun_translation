"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@imex/oneStep.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def oneStep(K: Any = _UNSET, dt: Any = _UNSET, schemeCoeffs: Any = _UNSET, gc: Any = _UNSET, gv: Any = _UNSET, nVars: Any = _UNSET, S: Any = _UNSET, uSol: Any = _UNSET, NuSol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if uSol is not _UNSET:
            uSol = ml.ml_copy(uSol)
        if NuSol is not _UNSET:
            NuSol = ml.ml_copy(NuSol)
        q = ml.ml_getfield(K, 'steps')
        N = ml.sqrt(ml.ml_mrdivide(ml.size(ml.ml_cell_get(uSol, 1), 1), nVars))
        v2c = ml.ml_dispatch('getVals2CoeffsTransform', S)
        c2v = ml.ml_dispatch('getCoeffs2ValsTransform', S)
        v = ml.ml_cell_get(uSol, 1)
        Nv = ml.ml_cell_get(NuSol, 1)
        P = ml.ml_getfield(schemeCoeffs, 'precond')
        Lap = ml.ml_getfield(schemeCoeffs, 'linmat')
        if ml.ml_bool(ml.ml_eq(ml.strcmpi(ml.ml_getfield(K, 'scheme'), 'lirk4'), 1)):
            L = ml.ml_cell_get(ml.ml_getfield(schemeCoeffs, 'lufactors', False), 1, 1)
            U = ml.ml_cell_get(ml.ml_getfield(schemeCoeffs, 'lufactors', False), 2, 1)
            La = ml.ml_cell_get(ml.ml_getfield(schemeCoeffs, 'lufactors', False), 1, 2)
            Ua = ml.ml_cell_get(ml.ml_getfield(schemeCoeffs, 'lufactors', False), 2, 2)
            w = ml.ml_mtimes(P, v)
            wa = ml.ml_add(w, ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(dt, P), 1), 4), Nv))
            a = ml.ml_mldivide(Ua, ml.ml_mldivide(La, wa))
            Na = ml.ml_mtimes(gc, vals2coeffs(ml.ml_get(gv, coeffs2vals(a, N, nVars, c2v)), N, nVars, v2c))
            wb = ml.ml_add(ml.ml_add(w, ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(dt, Lap), 1), 2), a)), ml.ml_mtimes(ml.ml_mtimes(dt, P), ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(1), 4), Nv), Na)))
            b = ml.ml_mldivide(Ua, ml.ml_mldivide(La, wb))
            Nb = ml.ml_mtimes(gc, vals2coeffs(ml.ml_get(gv, coeffs2vals(b, N, nVars, c2v)), N, nVars, v2c))
            wc = ml.ml_add(ml.ml_add(w, ml.ml_mtimes(ml.ml_mtimes(dt, Lap), ml.ml_sub(ml.ml_mtimes(ml.ml_mrdivide(17, 50), a), ml.ml_mtimes(ml.ml_mrdivide(1, 25), b)))), ml.ml_mtimes(ml.ml_mtimes(dt, P), ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(13), 100), Nv), ml.ml_mtimes(ml.ml_mrdivide(43, 75), Na)), ml.ml_mtimes(ml.ml_mrdivide(8, 75), Nb))))
            c = ml.ml_mldivide(Ua, ml.ml_mldivide(La, wc))
            Nc = ml.ml_mtimes(gc, vals2coeffs(ml.ml_get(gv, coeffs2vals(c, N, nVars, c2v)), N, nVars, v2c))
            wd = ml.ml_add(ml.ml_add(w, ml.ml_mtimes(ml.ml_mtimes(dt, Lap), ml.ml_add(ml.ml_sub(ml.ml_mtimes(ml.ml_mrdivide(371, 1360), a), ml.ml_mtimes(ml.ml_mrdivide(137, 2720), b)), ml.ml_mtimes(ml.ml_mrdivide(15, 544), c)))), ml.ml_mtimes(ml.ml_mtimes(dt, P), ml.ml_sub(ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(6), 85), Nv), ml.ml_mtimes(ml.ml_mrdivide(42, 85), Na)), ml.ml_mtimes(ml.ml_mrdivide(179, 1360), Nb)), ml.ml_mtimes(ml.ml_mrdivide(15, 272), Nc))))
            d = ml.ml_mldivide(Ua, ml.ml_mldivide(La, wd))
            Nd = ml.ml_mtimes(gc, vals2coeffs(ml.ml_get(gv, coeffs2vals(d, N, nVars, c2v)), N, nVars, v2c))
            we = ml.ml_add(ml.ml_add(w, ml.ml_mtimes(ml.ml_mtimes(dt, Lap), ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_mtimes(ml.ml_mrdivide(25, 24), a), ml.ml_mtimes(ml.ml_mrdivide(49, 48), b)), ml.ml_mtimes(ml.ml_mrdivide(125, 16), c)), ml.ml_mtimes(ml.ml_mrdivide(85, 12), d)))), ml.ml_mtimes(ml.ml_mtimes(dt, P), ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_mtimes(ml.ml_mrdivide(79, 24), Na), ml.ml_mtimes(ml.ml_mrdivide(5, 8), Nb)), ml.ml_mtimes(ml.ml_mrdivide(25, 2), Nc)), ml.ml_mtimes(ml.ml_mrdivide(85, 6), Nd))))
            e = ml.ml_mldivide(Ua, ml.ml_mldivide(La, we))
            Ne = ml.ml_mtimes(gc, vals2coeffs(ml.ml_get(gv, coeffs2vals(e, N, nVars, c2v)), N, nVars, v2c))
            v = ml.ml_add(ml.ml_add(v, ml.ml_mtimes(dt, ml.ml_mldivide(U, ml.ml_mldivide(L, ml.ml_mtimes(Lap, ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_mtimes(ml.ml_mrdivide(25, 24), a), ml.ml_mtimes(ml.ml_mrdivide(49, 48), b)), ml.ml_mtimes(ml.ml_mrdivide(125, 16), c)), ml.ml_mtimes(ml.ml_mrdivide(85, 12), d)), ml.ml_mtimes(ml.ml_mrdivide(1, 4), e))))))), ml.ml_mtimes(dt, ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_mtimes(ml.ml_mrdivide(25, 24), Na), ml.ml_mtimes(ml.ml_mrdivide(49, 48), Nb)), ml.ml_mtimes(ml.ml_mrdivide(125, 16), Nc)), ml.ml_mtimes(ml.ml_mrdivide(85, 12), Nd)), ml.ml_mtimes(ml.ml_mrdivide(1, 4), Ne))))
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(ml.ml_getfield(K, 'scheme'), 'imexbdf4'), 1)):
            L = ml.ml_cell_get(ml.ml_getfield(schemeCoeffs, 'lufactors', False), 1, 1)
            U = ml.ml_cell_get(ml.ml_getfield(schemeCoeffs, 'lufactors', False), 2, 1)
            v = ml.ml_mldivide(U, ml.ml_mldivide(L, ml.ml_mtimes(P, ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_mtimes(48, ml.ml_cell_get(uSol, 1)), ml.ml_mtimes(36, ml.ml_cell_get(uSol, 2))), ml.ml_mtimes(16, ml.ml_cell_get(uSol, 3))), ml.ml_mtimes(3, ml.ml_cell_get(uSol, 4))), ml.ml_mtimes(ml.ml_mtimes(ml.ml_pos(48), dt), ml.ml_cell_get(NuSol, 1))), ml.ml_mtimes(ml.ml_mtimes(72, dt), ml.ml_cell_get(NuSol, 2))), ml.ml_mtimes(ml.ml_mtimes(48, dt), ml.ml_cell_get(NuSol, 3))), ml.ml_mtimes(ml.ml_mtimes(12, dt), ml.ml_cell_get(NuSol, 4))))))
        Nv = ml.ml_mtimes(gc, vals2coeffs(ml.ml_get(gv, coeffs2vals(v, N, nVars, c2v)), N, nVars, v2c))
        if ml.ml_bool(ml.ml_eq(q, 1)):
            uSol = ml.ml_cell_set(uSol, v, 1)
        else:
            uSol = ml.ml_transpose(ml.ml_cell((v, ml.ml_cell_get(uSol, ml.ml_colon(1, ml.ml_sub(ml.ml_end(uSol, 0, 1), 1))))))
        if ml.ml_bool(ml.ml_eq(q, 1)):
            NuSol = ml.ml_cell_set(NuSol, Nv, 1)
        else:
            NuSol = ml.ml_transpose(ml.ml_cell((Nv, ml.ml_cell_get(NuSol, ml.ml_colon(1, ml.ml_sub(ml.ml_end(NuSol, 0, 1), 1))))))
        return ml.ml_return_n(_nargout, uSol, NuSol)

def coeffs2vals(coeffs: Any = _UNSET, N: Any = _UNSET, nVars: Any = _UNSET, c2v: Any = _UNSET) -> Any:
    vals = ml.ml_empty()
    vals = ml.ml_get(c2v, ml.ml_get(coeffs, ml.ml_colon(1, ml.ml_mpower(N, 2))))
    for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(nVars, 1))):
        idx = ml.ml_add(ml.ml_mtimes(k, ml.ml_mpower(N, 2)), 1)
        vals = ml.ml_vertcat(vals, ml.ml_get(c2v, ml.ml_get(coeffs, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, ml.ml_mpower(N, 2)), 1)))))
    return vals

def vals2coeffs(vals: Any = _UNSET, N: Any = _UNSET, nVars: Any = _UNSET, v2c: Any = _UNSET) -> Any:
    coeffs = ml.ml_empty()
    coeffs = ml.ml_get(v2c, ml.ml_get(vals, ml.ml_colon(1, N), ml.ML_COLON))
    for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(nVars, 1))):
        idx = ml.ml_add(ml.ml_mtimes(k, N), 1)
        coeffs = ml.ml_vertcat(coeffs, ml.ml_get(v2c, ml.ml_get(vals, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON)))
    return coeffs
