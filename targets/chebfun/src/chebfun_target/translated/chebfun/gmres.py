"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/gmres.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def gmres(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        u = ml.ml_empty()
        flag = ml.ml_empty()
        normres = ml.ml_empty()
        Q = ml.ml_empty()
        H = ml.ml_empty()
        QTb = ml.ml_empty()
        defaults = ml.ml_cell((ml.ml_empty(), ml.ml_empty(), ml.Inf, 1e-10, 36, ml.ml_empty(), ml.ml_empty()))
        idx = ml.ml_colon(ml.ml_add(_nargin, 1), ml.length(defaults))
        args = ml.ml_horzcat(varargin, ml.ml_get(defaults, idx))
        _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6 = ml.ml_call_nargout(7, ml.deal, *ml.ml_cell_expand(args))
        L = _out_0
        f = _out_1
        m = _out_2
        tol = _out_3
        maxiter = _out_4
        M1inv = _out_5
        M2inv = _out_6
        showtrace = ml.ml_gt(_nargout, 2)
        if ml.ml_bool(ml.ml_eq(m, 0)):
            m = ml.Inf
        m = ml.min(m, ml.ml_add(maxiter, 1))
        u = chebfun(0, domain(f))
        normb = ml.norm(f)
        r = f
        if ml.ml_bool(ml.ml_not(ml.isempty(M1inv))):
            r = ml.ml_get(M1inv, r)
        normres = ml.ml_set_cow(normres, ml.ml_mrdivide(ml.norm(r), normb), 1)
        j = 1
        while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.ml_get(normres, j), tol)) and ml.ml_bool(ml.ml_lt(j, maxiter)))):
            H = ml.ml_empty()
            QTb = ml.norm(r)
            Q = ml.ml_mrdivide(r, QTb)
            for n in ml.ml_iter(ml.ml_colon(1, m)):
                q = ml.ml_get(Q, ml.ML_COLON, n)
                if ml.ml_bool(ml.ml_not(ml.isempty(M2inv))):
                    q = ml.ml_get(M2inv, q)
                v = ml.ml_get(L, q)
                if ml.ml_bool(ml.ml_not(ml.isempty(M1inv))):
                    v = ml.ml_get(M1inv, v)
                for k in ml.ml_iter(ml.ml_colon(1, n)):
                    H = ml.ml_set_cow(H, ml.ml_mtimes(ml.ml_ctranspose(ml.ml_get(Q, ml.ML_COLON, k)), v), k, n)
                    v = ml.ml_sub(v, ml.ml_mtimes(ml.ml_get(H, k, n), ml.ml_get(Q, ml.ML_COLON, k)))
                H = ml.ml_set_cow(H, ml.norm(v), ml.ml_add(n, 1), n)
                QTb = ml.ml_set_cow(QTb, 0, ml.ml_add(n, 1), 1)
                j = ml.ml_add(j, 1)
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, H)
                P = _out_0
                R = _out_1
                normres = ml.ml_set_cow(normres, ml.ml_mrdivide(ml.abs(ml.ml_mtimes(ml.ml_get(P, 1, ml.ml_add(n, 1)), ml.ml_get(QTb, 1))), normb), j)
                if ml.ml_bool(ml.ml_lt(ml.ml_get(normres, j), tol)):
                    showtrace = ml.false
                    flag = 0
                    break
                if ml.ml_bool((ml.ml_bool(showtrace) and ml.ml_bool(ml.ml_eq(ml.rem(ml.ml_sub(j, 1), 5), 0)))):
                    ml.fprintf('Iteration %2i: relative residual norm = %.3e\\n', ml.ml_sub(j, 1), ml.ml_get(normres, j))
                if ml.ml_bool(ml.ml_eq(j, ml.ml_add(maxiter, 1))):
                    ml.warning('CHEBFUN:CHEBFUN:gmres:maxiter', 'Maximum number of iterations reached.')
                    showtrace = ml.false
                    break
                Q = ml.ml_set_cow(Q, ml.ml_mrdivide(v, ml.ml_get(H, ml.ml_add(n, 1), n)), ml.ML_COLON, ml.ml_add(n, 1))
                if ml.ml_bool(ml.ml_eq(ml.rem(n, ml.Inf), 0)):
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, Q, 0)
                    Q = _out_0
                    ignored = _out_1
            y = ml.ml_mldivide(ml.ml_get(R, ml.ml_colon(1, n), ml.ml_colon(1, n)), ml.ml_mtimes(ml.ml_ctranspose(ml.ml_get(P, ml.ML_COLON, ml.ml_colon(1, n))), QTb))
            u0 = ml.ml_mtimes(ml.ml_get(Q, ml.ML_COLON, ml.ml_colon(1, n)), y)
            if ml.ml_bool(ml.ml_not(ml.isempty(M2inv))):
                u0 = ml.ml_get(M2inv, u0)
            u = ml.ml_add(u, u0)
            v = ml.ml_get(L, u0)
            if ml.ml_bool(ml.ml_not(ml.isempty(M1inv))):
                v = ml.ml_get(M1inv, v)
            r = ml.ml_sub(r, v)
            if ml.ml_bool(showtrace):
                ml.fprintf('  (restart)\\n')
        if ml.ml_bool(ml.ml_ge(j, maxiter)):
            flag = 1
        if ml.ml_bool(ml.ml_lt(_nargout, 2)):
            ml.fprintf('\\n  Final relative residual: %.3e\\n\\n', ml.ml_get(normres, ml.ml_end(normres, 0, 1)))
        return ml.ml_return_n(_nargout, u, flag, normres, Q)
