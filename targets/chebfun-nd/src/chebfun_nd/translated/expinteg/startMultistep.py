"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@expinteg/startMultistep.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
expinteg = LazySymbol('chebfun_nd.translated.expinteg._class', 'expinteg')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def startMultistep(K: Any = _UNSET, dt: Any = _UNSET, L: Any = _UNSET, Nc: Any = _UNSET, Nv: Any = _UNSET, pref: Any = _UNSET, S: Any = _UNSET, uInit: Any = _UNSET, NuInit: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        uSol = ml.ml_empty()
        NuSol = ml.ml_empty()
        NuNew = ml.ml_empty()
        g = ml.ml_empty()
        g0 = ml.ml_empty()
        uNew = ml.ml_empty()
        M = ml.ml_getfield(pref, 'M')
        q = ml.ml_getfield(K, 'steps')
        errTol = ml.min(1e-2, ml.max(1e-10, ml.ml_mpower(dt, q)))
        nVars = ml.ml_getfield(S, 'numVars')
        N = ml.ml_mrdivide(ml.size(L, 1), nVars)
        dim = ml.ml_dispatch('getDimension', S)
        v2c = ml.ml_dispatch('getVals2CoeffsTransform', S)
        c2v = ml.ml_dispatch('getCoeffs2ValsTransform', S)
        uSol = ml.cell(q, 1)
        NuSol = ml.cell(q, 1)
        uSol = ml.ml_cell_set(uSol, ml.ml_cell_get(uInit, 1), q)
        NuSol = ml.ml_cell_set(NuSol, ml.ml_cell_get(NuInit, 1), q)
        K = expinteg('etdrk2')
        schemeCoeffs = ml.ml_dispatch('computeCoeffs', K, dt, L, M, S)
        uOld = uInit
        NuOld = NuInit
        for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(q, 1))):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'oneStep', K, ml.ml_empty(), schemeCoeffs, Nc, Nv, nVars, S, uOld, NuOld)
            uNew = _out_0
            NuNew = _out_1
            uSol = ml.ml_cell_set(uSol, ml.ml_cell_get(uNew, 1), ml.ml_sub(q, j))
            NuSol = ml.ml_cell_set(NuSol, ml.ml_cell_get(NuNew, 1), ml.ml_sub(q, j))
            uOld = uNew
            NuOld = NuNew
        LR = ml.ml_dispatch('computeLR', S, dt, L, M)
        g = ml.cell(ml.ml_sub(q, 1))
        g0 = ml.cell(ml.ml_sub(q, 1), 1)
        for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(q, 1))):
            g0 = ml.ml_cell_set(g0, expinteg.gammaEval(0, j, LR, N, dim, nVars), j)
            for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(q, 1))):
                g = ml.ml_cell_set(g, expinteg.gammaEval(j, k, LR, N, dim, nVars), j, k)
        if ml.ml_bool(ml.ml_eq(ml.isreal(L), 1)):
            g = ml.cellfun(ml.ml_anon((lambda f: ml.real(f)), '@(f)real(f)'), g, 'UniformOutput', 0)
            g0 = ml.cellfun(ml.ml_anon((lambda f: ml.real(f)), '@(f)real(f)'), g0, 'UniformOutput', 0)
        err = 1
        uOld = uSol
        NuOld = NuSol
        iter = 0
        maxIter = 100
        while ml.ml_bool((ml.ml_bool(ml.ml_gt(err, errTol)) and ml.ml_bool(ml.ml_lt(iter, maxIter)))):
            iter = ml.ml_add(iter, 1)
            err = 0
            for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(q, 1))):
                uNew = ml.ml_cell_set(uNew, ml.ml_add(ml.ml_times(ml.exp(ml.ml_mtimes(ml.ml_mtimes(j, dt), L)), ml.ml_cell_get(uOld, q)), ml.ml_times(ml.ml_mtimes(dt, ml.ml_cell_get(g0, j)), ml.ml_cell_get(NuOld, q))), ml.ml_sub(q, j))
                for l in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(q, 1))):
                    temp = 0
                    for i in ml.ml_iter(ml.ml_colon(0, l)):
                        temp = ml.ml_add(temp, ml.ml_times(ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(1), i), ml.nchoosek(l, i)), ml.ml_cell_get(NuOld, ml.ml_add(ml.ml_sub(q, l), i))))
                    uNew = ml.ml_cell_set(uNew, ml.ml_add(ml.ml_cell_get(uNew, ml.ml_sub(q, j)), ml.ml_times(ml.ml_mtimes(dt, ml.ml_cell_get(g, l, j)), temp)), ml.ml_sub(q, j))
                temp = ml.abs(ml.ml_sub(ml.ml_cell_get(uOld, ml.ml_sub(q, j)), ml.ml_cell_get(uNew, ml.ml_sub(q, j))))
                err = ml.max(err, ml.max(ml.ml_get(temp, ml.ML_COLON)))
                vals = ml.ml_get(c2v, ml.ml_get(ml.ml_cell_get(uNew, ml.ml_sub(q, j)), ml.ml_colon(1, N), ml.ML_COLON, ml.ML_COLON))
                for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(nVars, 1))):
                    idx = ml.ml_add(ml.ml_mtimes(k, N), 1)
                    vals = ml.ml_vertcat(vals, ml.ml_get(c2v, ml.ml_get(ml.ml_cell_get(uNew, ml.ml_sub(q, j)), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON)))
                vals = ml.ml_get(Nv, vals)
                coeffs = ml.ml_get(v2c, ml.ml_get(vals, ml.ml_colon(1, N), ml.ML_COLON, ml.ML_COLON))
                for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(nVars, 1))):
                    idx = ml.ml_add(ml.ml_mtimes(k, N), 1)
                    coeffs = ml.ml_vertcat(coeffs, ml.ml_get(v2c, ml.ml_get(vals, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON)))
                NuNew = ml.ml_cell_set(NuNew, ml.ml_times(Nc, coeffs), ml.ml_sub(q, j))
            uNew = ml.ml_cell_set(uNew, ml.ml_cell_get(uOld, q), q)
            NuNew = ml.ml_cell_set(NuNew, ml.ml_cell_get(NuOld, q), q)
            uOld = uNew
            NuOld = NuNew
        uSol = uNew
        NuSol = NuNew
        if ml.ml_bool(ml.ml_ge(iter, maxIter)):
            ml.warning('Fixed-point iteration might not have converged.')
        if ml.ml_bool(ml.any(ml.isnan(ml.ml_cell_get(uNew, 1)))):
            ml.error('Fixed-point iteration diverged. Try a smaller time-step.')
        return ml.ml_return_n(_nargout, uSol, NuSol)
