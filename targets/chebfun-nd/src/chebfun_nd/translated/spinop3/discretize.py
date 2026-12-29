"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop3/discretize.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def discretize(S: Any = _UNSET, N: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        L = ml.ml_empty()
        Nc = ml.ml_empty()
        inputs = ml.ml_empty()
        pref = ml.ml_empty()
        dom = ml.ml_getfield(S, 'domain')
        funcL = ml.ml_getfield(S, 'lin')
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
        D2 = ml.ml_mtimes(trigspec.diffmat(N, 2), ml.ml_mpower(ml.ml_mrdivide(ml.ml_mtimes(2, ml.pi), ml.ml_sub(ml.ml_get(dom, 2), ml.ml_get(dom, 1))), 2))
        if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 0)):
            D2 = ml.fftshift(D2)
        else:
            D2 = ml.ifftshift(D2)
        strL = ml.func2str(funcL)
        isLap = (ml.ml_bool(ml.isempty(ml.strfind(strL, 'laplacian'))) and ml.ml_bool(ml.isempty(ml.strfind(strL, 'lap'))))
        isLap = ml.ml_not(isLap)
        isBih = (ml.ml_bool(ml.isempty(ml.strfind(strL, 'biharmonic'))) and ml.ml_bool(ml.isempty(ml.strfind(strL, 'biharm'))))
        isBih = ml.ml_not(isBih)
        isTrih = (ml.ml_bool(ml.isempty(ml.strfind(strL, 'triharmonic'))) and ml.ml_bool(ml.isempty(ml.strfind(strL, 'triharm'))))
        isTrih = ml.ml_not(isTrih)
        isQuadh = (ml.ml_bool(ml.isempty(ml.strfind(strL, 'quadharmonic'))) and ml.ml_bool(ml.isempty(ml.strfind(strL, 'quadharm'))))
        isQuadh = ml.ml_not(isQuadh)
        isQuinth = (ml.ml_bool(ml.isempty(ml.strfind(strL, 'quintharmonic'))) and ml.ml_bool(ml.isempty(ml.strfind(strL, 'quintharm'))))
        isQuinth = ml.ml_not(isQuinth)
        I = ml.eye(N)
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(isLap) or ml.ml_bool(isBih))) or ml.ml_bool(isTrih))) or ml.ml_bool(isQuadh))) or ml.ml_bool(isQuinth))):
            lapmat = ml.ml_add(ml.ml_add(ml.kron(ml.kron(I, I), D2), ml.kron(ml.kron(I, D2), I)), ml.kron(ml.kron(D2, I), I))
            lapmat = ml.reshape(ml.full(ml.diag(lapmat)), N, N, N)
        else:
            lapmat = 0
        if ml.ml_bool(ml.ml_eq(isBih, 1)):
            bihmat = ml.ml_power(lapmat, 2)
        else:
            bihmat = 0
        if ml.ml_bool(ml.ml_eq(isTrih, 1)):
            trihmat = ml.ml_power(lapmat, 3)
        else:
            trihmat = 0
        if ml.ml_bool(ml.ml_eq(isQuadh, 1)):
            quadhmat = ml.ml_power(lapmat, 4)
        else:
            quadhmat = 0
        if ml.ml_bool(ml.ml_eq(isQuinth, 1)):
            quinthmat = ml.ml_power(lapmat, 5)
        else:
            quinthmat = 0
        strL = ml.func2str(funcL)
        L = ml.ml_empty()
        str_ = ml.strrep(strL, 'laplacian', '')
        str_ = ml.strrep(str_, 'lap', '')
        str_ = ml.strrep(str_, 'biharmonic', '0*')
        str_ = ml.strrep(str_, 'biharm', '0*')
        str_ = ml.strrep(str_, 'triharmonic', '0*')
        str_ = ml.strrep(str_, 'triharm', '0*')
        str_ = ml.strrep(str_, 'quadharmonic', '0*')
        str_ = ml.strrep(str_, 'quadharm', '0*')
        str_ = ml.strrep(str_, 'quintharmonic', '0*')
        str_ = ml.strrep(str_, 'quintharm', '0*')
        func = ml.eval(str_)
        inputs = ml.cell(1, nVars)
        for k in ml.ml_iter(ml.ml_colon(1, nVars)):
            inputs = ml.ml_cell_set(inputs, 1, k)
        A = ml.feval(func, *ml.ml_cell_expand(inputs))
        str_ = ml.strrep(strL, 'laplacian', '0*')
        str_ = ml.strrep(str_, 'lap', '0*')
        str_ = ml.strrep(str_, 'biharmonic', '')
        str_ = ml.strrep(str_, 'biharm', '')
        str_ = ml.strrep(str_, 'triharmonic', '0*')
        str_ = ml.strrep(str_, 'triharm', '0*')
        str_ = ml.strrep(str_, 'quadharmonic', '0*')
        str_ = ml.strrep(str_, 'quadharm', '0*')
        str_ = ml.strrep(str_, 'quintharmonic', '0*')
        str_ = ml.strrep(str_, 'quintharm', '0*')
        func = ml.eval(str_)
        B = ml.feval(func, *ml.ml_cell_expand(inputs))
        str_ = ml.strrep(strL, 'laplacian', '0*')
        str_ = ml.strrep(str_, 'lap', '0*')
        str_ = ml.strrep(str_, 'biharmonic', '0*')
        str_ = ml.strrep(str_, 'biharm', '0*')
        str_ = ml.strrep(str_, 'triharmonic', '')
        str_ = ml.strrep(str_, 'triharm', '')
        str_ = ml.strrep(str_, 'quadharmonic', '0*')
        str_ = ml.strrep(str_, 'quadharm', '0*')
        str_ = ml.strrep(str_, 'quintharmonic', '0*')
        str_ = ml.strrep(str_, 'quintharm', '0*')
        func = ml.eval(str_)
        C = ml.feval(func, *ml.ml_cell_expand(inputs))
        str_ = ml.strrep(strL, 'laplacian', '0*')
        str_ = ml.strrep(str_, 'lap', '0*')
        str_ = ml.strrep(str_, 'biharmonic', '0*')
        str_ = ml.strrep(str_, 'biharm', '0*')
        str_ = ml.strrep(str_, 'triharmonic', '0*')
        str_ = ml.strrep(str_, 'triharm', '0*')
        str_ = ml.strrep(str_, 'quadharmonic', '')
        str_ = ml.strrep(str_, 'quadharm', '')
        str_ = ml.strrep(str_, 'quintharmonic', '0*')
        str_ = ml.strrep(str_, 'quintharm', '0*')
        func = ml.eval(str_)
        D = ml.feval(func, *ml.ml_cell_expand(inputs))
        str_ = ml.strrep(strL, 'laplacian', '0*')
        str_ = ml.strrep(str_, 'lap', '0*')
        str_ = ml.strrep(str_, 'biharmonic', '0*')
        str_ = ml.strrep(str_, 'biharm', '0*')
        str_ = ml.strrep(str_, 'triharmonic', '0*')
        str_ = ml.strrep(str_, 'triharm', '0*')
        str_ = ml.strrep(str_, 'quadharmonic', '')
        str_ = ml.strrep(str_, 'quadharm', '')
        str_ = ml.strrep(str_, 'quintharmonic', '')
        str_ = ml.strrep(str_, 'quintharm', '')
        func = ml.eval(str_)
        E = ml.feval(func, *ml.ml_cell_expand(inputs))
        for k in ml.ml_iter(ml.ml_colon(1, nVars)):
            L = ml.ml_vertcat(L, ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_get(A, k), lapmat), ml.ml_mtimes(ml.ml_get(B, k), bihmat)), ml.ml_mtimes(ml.ml_get(C, k), trihmat)), ml.ml_mtimes(ml.ml_get(D, k), quadhmat)), ml.ml_mtimes(ml.ml_get(E, k), quinthmat)))
        Nc = 1
        return ml.ml_return_n(_nargout, L, Nc)
