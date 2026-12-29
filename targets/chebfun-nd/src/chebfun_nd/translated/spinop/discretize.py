"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop/discretize.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def discretize(S: Any = _UNSET, N: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        L = ml.ml_empty()
        Nc = ml.ml_empty()
        pref = ml.ml_empty()
        dom = ml.ml_getfield(S, 'domain')
        funcL = ml.ml_getfield(S, 'lin')
        funcNc = ml.ml_getfield(S, 'nonlinearPartCoeffs')
        nVars = ml.nargin(funcL)
        func = ml.functions(funcL)
        wrk = ml.ml_cell_get(ml.ml_getfield(func, 'workspace', False), 1)
        names = ml.fieldnames(wrk)
        if ml.ml_bool(ml.ml_eq(ml.isempty(names), 0)):
            lengthNames = ml.size(names, 1)
            for k in ml.ml_iter(ml.ml_colon(1, lengthNames)):
                ml.eval(ml.sprintf('%s = wrk.(names{k});', ml.ml_cell_get(names, k)))
        pref = cheboppref()
        pref = ml.ml_setfield(pref, 'discretization', trigspec)
        strL = ml.func2str(funcL)
        strL = ml.strrep(strL, '@(', '@(x,')
        funcL = ml.eval(strL)
        matL = ml.ml_dispatch('matrix', linop(chebop(funcL, dom)), N, pref)
        L = ml.ml_empty()
        for l in ml.ml_iter(ml.ml_colon(1, nVars)):
            idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(l, 1), N), 1)
            temp = ml.full(ml.diag(ml.ml_get(matL, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)))))
            if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 0)):
                temp = ml.fftshift(temp)
            else:
                temp = ml.ifftshift(temp)
            L = ml.ml_vertcat(L, temp)
        if ml.ml_bool(ml.ml_eq(ml.isa(funcNc, 'function_handle'), 1)):
            strNc = ml.func2str(funcNc)
            strNc = ml.strrep(strNc, '@(', '@(x,')
            funcNc = ml.str2func(strNc)
            matNc = ml.ml_dispatch('matrix', linop(chebop(funcNc, dom)), N, pref)
            Nc = ml.ml_empty()
            for l in ml.ml_iter(ml.ml_colon(1, nVars)):
                idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(l, 1), N), 1)
                temp = ml.full(ml.diag(ml.ml_get(matNc, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)))))
                if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 0)):
                    temp = ml.fftshift(temp)
                else:
                    temp = ml.ifftshift(temp)
                Nc = ml.ml_vertcat(Nc, temp)
        elif ml.ml_bool(ml.ml_eq(ml.isa(funcNc, 'double'), 1)):
            Nc = funcNc
        return ml.ml_return_n(_nargout, L, Nc)
