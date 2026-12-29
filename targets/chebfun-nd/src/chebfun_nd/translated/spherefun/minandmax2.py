"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/minandmax2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def minandmax2(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        Y = ml.ml_empty()
        X = ml.ml_empty()
        Z = ml.ml_empty()
        if ml.ml_bool(ml.isempty(f)):
            Y = ml.ml_empty()
            X = ml.ml_empty()
            return ml.ml_return_n(_nargout, Y, X)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        C = _out_0
        D = _out_1
        R = _out_2
        f = ml.ml_mtimes(ml.ml_mtimes(C, D), ml.ml_transpose(R))
        maxsize = 4e3
        if ml.ml_bool(ml.ml_dispatch('iszero', f)):
            dom = ml.ml_getfield(f, 'domain')
            X = ml.ml_horzcat(ml.ml_mrdivide(ml.ml_add(ml.ml_get(dom, 2), ml.ml_get(dom, 1)), 2), ml.ml_mrdivide(ml.ml_add(ml.ml_get(dom, 4), ml.ml_get(dom, 3)), 2))
            X = ml.ml_vertcat(X, X)
            Y = ml.ml_vertcat(0, 0)
            return ml.ml_return_n(_nargout, Y, X)
        frows = ml.ml_getfield(f, 'rows')
        fcols = ml.ml_getfield(f, 'cols')
        piv = ml.ml_getfield(f, 'pivotValues')
        dom = ml.ml_getfield(f, 'domain')
        sgn = ml.ml_transpose(ml.sign(piv))
        sq = ml.ml_rdivide(1, ml.sqrt(ml.abs(piv)))
        frows = ml.ml_mtimes(frows, ml.diag(ml.ml_times(ml.ml_transpose(sq), sgn)))
        fcols = ml.ml_mtimes(fcols, ml.diag(sq))
        if ml.ml_bool(ml.ml_eq(ml.length(f), 1)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, frows)
            yr = _out_0
            xr = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, fcols)
            yc = _out_0
            xc = _out_1
            vv = ml.ml_horzcat(ml.ml_mtimes(ml.ml_get(yr, 1), ml.ml_get(yc, 1)), ml.ml_mtimes(ml.ml_get(yr, 1), ml.ml_get(yc, 2)), ml.ml_mtimes(ml.ml_get(yr, 2), ml.ml_get(yc, 1)), ml.ml_mtimes(ml.ml_get(yr, 2), ml.ml_get(yc, 2)))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, vv)
            Y = ml.ml_set_cow(Y, _out_0, 2)
            indmx = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, vv)
            Y = ml.ml_set_cow(Y, _out_0, 1)
            indmn = _out_1
            X = ml.zeros(2)
            X = ml.ml_set_cow(X, ml.ml_get(xr, 2), 1, 1)
            X = ml.ml_set_cow(X, ml.ml_get(xc, 2), 1, 2)
            if ml.ml_bool(ml.ml_le(indmn, 2)):
                X = ml.ml_set_cow(X, ml.ml_get(xr, 1), 1, 1)
            if ml.ml_bool(ml.ml_eq(ml.mod(indmn, 2), 1)):
                X = ml.ml_set_cow(X, ml.ml_get(xc, 1), 1, 2)
            X = ml.ml_set_cow(X, ml.ml_get(xr, 2), 2, 1)
            X = ml.ml_set_cow(X, ml.ml_get(xc, 2), 2, 2)
            if ml.ml_bool(ml.ml_le(indmx, 2)):
                X = ml.ml_set_cow(X, ml.ml_get(xr, 1), 2, 1)
            if ml.ml_bool(ml.ml_eq(ml.mod(indmx, 2), 1)):
                X = ml.ml_set_cow(X, ml.ml_get(xc, 1), 2, 2)
        elif ml.ml_bool(ml.ml_le(ml.length(f), maxsize)):
            ypts = ml.ml_vertcat(trigpts(ml.length(fcols), ml.ml_getfield(fcols, 'domain')), ml.pi)
            xpts = ml.ml_vertcat(trigpts(ml.length(frows), ml.ml_getfield(frows, 'domain')), ml.pi)
            cvals = ml.feval(fcols, ypts)
            rvals = ml.feval(frows, xpts)
            A = ml.ml_mtimes(cvals, ml.ml_transpose(rvals))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.ml_get(A, ml.ML_COLON))
            ignored = _out_0
            ind = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ind2sub, ml.size(A), ind)
            row = _out_0
            col = _out_1
            X = ml.ml_set_cow(X, ml.ml_get(xpts, col), 1, 1)
            X = ml.ml_set_cow(X, ml.ml_get(ypts, row), 1, 2)
            Y = ml.ml_set_cow(Y, ml.feval(f, ml.ml_get(X, 1, 1), ml.ml_get(X, 1, 2)), 1)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.ml_get(A, ml.ML_COLON))
            ignored = _out_0
            ind = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ind2sub, ml.size(A), ind)
            row = _out_0
            col = _out_1
            X = ml.ml_set_cow(X, ml.ml_get(xpts, col), 2, 1)
            X = ml.ml_set_cow(X, ml.ml_get(ypts, row), 2, 2)
            Y = ml.ml_set_cow(Y, ml.feval(f, ml.ml_get(X, 2, 1), ml.ml_get(X, 2, 2)), 2)
            lb = ml.ml_vertcat(ml.ml_get(dom, 1), ml.ml_get(dom, 3))
            ub = ml.ml_vertcat(ml.ml_get(dom, 2), ml.ml_get(dom, 4))
            try:
                warnstate = ml.warning()
                ml.warning('off')
                options = ml.optimset('Display', 'none', 'TolFun', ml.eps, 'TolX', ml.eps, 'algorithm', 'active-set')
                _out_0, _out_1 = ml.ml_call_nargout(2, fmincon, (lambda f=f: ml.ml_anon((lambda x, y: ml.feval(f, ml.ml_get(x, 1), ml.ml_get(x, 2))), '@(x,y)feval(f,x(1),x(2))'))(), ml.ml_get(X, 1, ml.ML_COLON), ml.ml_empty(), ml.ml_empty(), ml.ml_empty(), ml.ml_empty(), lb, ub, ml.ml_empty(), options)
                mn = _out_0
                Y = ml.ml_set_cow(Y, _out_1, 1)
                _out_0, _out_1 = ml.ml_call_nargout(2, fmincon, (lambda f=f: ml.ml_anon((lambda x: ml.ml_neg(ml.feval(f, ml.ml_get(x, 1), ml.ml_get(x, 2)))), '@(x)-feval(f,x(1),x(2))'))(), ml.ml_get(X, 2, ml.ML_COLON), ml.ml_empty(), ml.ml_empty(), ml.ml_empty(), ml.ml_empty(), lb, ub, ml.ml_empty(), options)
                mx = _out_0
                Y = ml.ml_set_cow(Y, _out_1, 2)
                Y = ml.ml_set_cow(Y, ml.ml_neg(ml.ml_get(Y, 2)), 2)
                X = ml.ml_set_cow(X, mn, 1, ml.ML_COLON)
                X = ml.ml_set_cow(X, mx, 2, ml.ML_COLON)
                ml.warning(warnstate)
            except Exception:
                try:
                    map1 = bndfun.createMap(ml.ml_get(dom, ml.ml_colon(1, 2)))
                    map2 = bndfun.createMap(ml.ml_get(dom, ml.ml_colon(3, 4)))
                    Z = ml.ml_set_cow(Z, ml.asin(ml.ml_get(ml.ml_getfield(map1, 'Inv', False), ml.ml_get(X, ml.ML_COLON, 1))), ml.ML_COLON, 1)
                    Z = ml.ml_set_cow(Z, ml.asin(ml.ml_get(ml.ml_getfield(map2, 'Inv', False), ml.ml_get(X, ml.ML_COLON, 2))), ml.ML_COLON, 2)
                    map1 = (lambda map1=map1: ml.ml_anon((lambda x: ml.ml_get(ml.ml_getfield(map1, 'For', False), ml.sin(x))), '@(x)map1.For(sin(x))'))()
                    map2 = (lambda map2=map2: ml.ml_anon((lambda x: ml.ml_get(ml.ml_getfield(map2, 'For', False), ml.sin(x))), '@(x)map2.For(sin(x))'))()
                    options = ml.optimset('Display', 'off', 'TolFun', ml.eps, 'TolX', ml.eps)
                    warnstate = ml.warning()
                    ml.warning('off')
                    f_mapped = (lambda f=f, map1=map1, map2=map2: ml.ml_anon((lambda x: ml.feval(f, ml.ml_get(map1, ml.ml_get(x, 1)), ml.ml_get(map2, ml.ml_get(x, 2)))), '@(x)feval(f,map1(x(1)),map2(x(2)))'))()
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.fminsearch, (lambda f_mapped=f_mapped: ml.ml_anon((lambda x: ml.ml_get(f_mapped, x)), '@(x)f_mapped(x)'))(), ml.ml_get(Z, 1, ml.ML_COLON), options)
                    mn = _out_0
                    Y = ml.ml_set_cow(Y, _out_1, 1)
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.fminsearch, (lambda f_mapped=f_mapped: ml.ml_anon((lambda x: ml.ml_neg(ml.ml_get(f_mapped, x))), '@(x)-f_mapped(x)'))(), ml.ml_get(Z, 2, ml.ML_COLON), options)
                    mx = _out_0
                    Y = ml.ml_set_cow(Y, _out_1, 2)
                    Y = ml.ml_set_cow(Y, ml.ml_neg(ml.ml_get(Y, 2)), 2)
                    X = ml.ml_set_cow(X, ml.ml_get(map1, ml.ml_vertcat(ml.ml_get(mn, 1), ml.ml_get(mx, 1))), ml.ml_colon(1, 2), 1)
                    X = ml.ml_set_cow(X, ml.ml_get(map2, ml.ml_vertcat(ml.ml_get(mn, 2), ml.ml_get(mx, 2))), ml.ml_colon(1, 2), 2)
                    ml.warning(warnstate)
                except Exception:
                    pass
        elif ml.ml_bool(ml.ml_ge(ml.length(f), maxsize)):
            ml.error('CHEBFUN:SPHEREFUN:minandmax2:length', 'Rank is too large.')
        if ml.ml_bool(ml.ml_lt(ml.ml_get(X, 1, 1), 0)):
            X = ml.ml_set_cow(X, ml.ml_add(ml.ml_get(X, 1, 1), ml.pi), 1, 1)
            X = ml.ml_set_cow(X, ml.ml_neg(ml.ml_get(X, 1, 2)), 1, 2)
        if ml.ml_bool(ml.ml_lt(ml.ml_get(X, 2, 1), 0)):
            X = ml.ml_set_cow(X, ml.ml_add(ml.ml_get(X, 2, 1), ml.pi), 2, 1)
            X = ml.ml_set_cow(X, ml.ml_neg(ml.ml_get(X, 2, 2)), 2, 2)
        return ml.ml_return_n(_nargout, Y, X)
