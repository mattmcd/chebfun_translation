"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@imex/startMultistep.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
imex = LazySymbol('chebfun_nd.translated.imex._class', 'imex')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def startMultistep(K: Any = _UNSET, dt: Any = _UNSET, L: Any = _UNSET, Nc: Any = _UNSET, Nv: Any = _UNSET, _unused_0: Any = _UNSET, S: Any = _UNSET, uInit: Any = _UNSET, NuInit: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        uSol = ml.ml_empty()
        NuSol = ml.ml_empty()
        q = ml.ml_getfield(K, 'steps')
        nVars = ml.ml_getfield(S, 'numVars')
        uSol = ml.cell(q, 1)
        NuSol = ml.cell(q, 1)
        uSol = ml.ml_cell_set(uSol, ml.ml_cell_get(uInit, 1), q)
        NuSol = ml.ml_cell_set(NuSol, ml.ml_cell_get(NuInit, 1), q)
        K = imex('lirk4')
        schemeCoeffs = ml.ml_dispatch('computeCoeffs', K, dt, L, ml.ml_empty(), S)
        uOld = uInit
        NuOld = NuInit
        for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(q, 1))):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'oneStep', K, dt, schemeCoeffs, Nc, Nv, nVars, S, uOld, NuOld)
            uNew = _out_0
            NuNew = _out_1
            uSol = ml.ml_cell_set(uSol, ml.ml_cell_get(uNew, 1), ml.ml_sub(q, j))
            NuSol = ml.ml_cell_set(NuSol, ml.ml_cell_get(NuNew, 1), ml.ml_sub(q, j))
            uOld = uNew
            NuOld = NuNew
        return ml.ml_return_n(_nargout, uSol, NuSol)
