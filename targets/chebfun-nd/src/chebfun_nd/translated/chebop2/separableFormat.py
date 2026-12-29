"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/separableFormat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def separableFormat(A: Any = _UNSET, xorder: Any = _UNSET, yorder: Any = _UNSET, domain: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (A, xorder, yorder, domain) if _a is not _UNSET])
        cellU = ml.ml_empty()
        S = ml.ml_empty()
        cellV = ml.ml_empty()
        c1 = ml.ml_empty()
        c2 = ml.ml_empty()
        v = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            N = A
            A = ml.ml_getfield(N, 'coeffs')
            xorder = ml.ml_getfield(N, 'xorder')
            yorder = ml.ml_getfield(N, 'yorder')
            domain = ml.ml_getfield(N, 'domain')
        n = 10
        for jj in ml.ml_iter(ml.ml_colon(1, ml.size(A, 1))):
            for kk in ml.ml_iter(ml.ml_colon(1, ml.size(A, 2))):
                if ml.ml_bool(ml.isa(ml.ml_cell_get(A, jj, kk), 'chebfun2')):
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, ml.ml_cell_get(A, jj, kk))
                    xdeg = _out_0
                    ydeg = _out_1
                    n = ml.ml_add(ml.max(ml.ml_horzcat(xdeg, ydeg, n)), 1)
        x = chebpts(ml.ml_add(xorder, 1))
        s = chebpts(n, ml.ml_get(domain, ml.ml_colon(1, 2)))
        y = chebpts(ml.ml_add(yorder, 1))
        t = chebpts(n, ml.ml_get(domain, ml.ml_colon(3, 4)))
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ndgrid, x, s, y, t)
        xx = _out_0
        ss = _out_1
        yy = _out_2
        tt = _out_3
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, s, t)
        newx = _out_0
        newy = _out_1
        H = ml.ml_anon((lambda x, s, y, t: ml.ml_mtimes(0, x)), '@(x,s,y,t)0*x')
        for jj in ml.ml_iter(ml.ml_colon(1, ml.size(A, 1))):
            for kk in ml.ml_iter(ml.ml_colon(1, ml.size(A, 2))):
                if ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_cell_get(A, jj, kk), 'double')) and ml.ml_bool(ml.ml_not(ml.ml_eq(ml.ml_cell_get(A, jj, kk), 0))))):
                    H = (lambda A=A, H=H, jj=jj, kk=kk: ml.ml_anon((lambda x, s, y, t: ml.ml_add(ml.ml_get(H, x, s, y, t), ml.ml_times(ml.ml_mtimes(ml.ml_cell_get(A, jj, kk), ml.ml_power(x, ml.ml_sub(kk, 1))), ml.ml_power(y, ml.ml_sub(jj, 1))))), '@(x,s,y,t)H(x,s,y,t)+A{jj,kk}*x.^(kk-1).*y.^(jj-1)'))()
                elif ml.ml_bool(ml.isa(ml.ml_cell_get(A, jj, kk), 'chebfun2')):
                    v = ml.zeros(1, n, 1, n)
                    v = ml.ml_set_cow(v, ml.ml_transpose(ml.feval(ml.ml_cell_get(A, jj, kk), newx, newy)), 1, ml.ML_COLON, 1, ml.ML_COLON)
                    out = ml.repmat(v, ml.ml_horzcat(ml.ml_add(xorder, 1), 1, ml.ml_add(yorder, 1), 1))
                    H = (lambda H=H, jj=jj, kk=kk, out=out: ml.ml_anon((lambda x, s, y, t: ml.ml_add(ml.ml_get(H, x, s, y, t), ml.ml_times(ml.ml_times(out, ml.ml_power(x, ml.ml_sub(kk, 1))), ml.ml_power(y, ml.ml_sub(jj, 1))))), '@(x,s,y,t)H(x,s,y,t)+out.*x.^(kk-1).*y.^(jj-1)'))()
        H = ml.ml_get(H, xx, ss, yy, tt)
        A = ml.reshape(H, ml.ml_mtimes(n, ml.ml_add(xorder, 1)), ml.ml_mtimes(n, ml.ml_add(yorder, 1)))
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, A)
        U = _out_0
        S = _out_1
        V = _out_2
        rk = ml.find(ml.ml_gt(ml.abs(ml.ml_mrdivide(ml.diag(S), ml.ml_get(S, 1, 1))), ml.ml_mtimes(1000, ml.eps)), 1, 'last')
        S = ml.ml_get(S, ml.ml_colon(1, rk), ml.ml_colon(1, rk))
        U = ml.ml_get(U, ml.ML_COLON, ml.ml_colon(1, rk))
        V = ml.ml_get(V, ml.ML_COLON, ml.ml_colon(1, rk))
        cellU = ml.cell(ml.ml_add(yorder, 1), rk)
        cellV = ml.cell(ml.ml_add(xorder, 1), rk)
        c1 = ml.cell(xorder, 1)
        c2 = ml.cell(yorder, 1)
        converty = ml.fliplr(ml.ml_dispatch('poly', chebpoly(ml.ml_colon(0, yorder))))
        convertx = ml.fliplr(ml.ml_dispatch('poly', chebpoly(ml.ml_colon(0, xorder))))
        for jj in ml.ml_iter(ml.ml_colon(1, rk)):
            f1 = chebfun2.vals2coeffs(ml.reshape(ml.ml_get(U, ml.ML_COLON, jj), ml.ml_add(xorder, 1), n))
            f1 = ml.ml_mtimes(ml.ml_transpose(f1), convertx)
            for kk in ml.ml_iter(ml.ml_colon(1, ml.ml_add(xorder, 1))):
                c1 = ml.ml_cell_set(c1, chebfun(ml.ml_get(f1, ml.ML_COLON, kk), ml.ml_get(domain, ml.ml_colon(1, 2)), 'coeffs'), kk)
                cellV = ml.ml_set_cow(cellV, ml.ml_get(c1, kk), kk, jj)
            f2 = chebfun2.vals2coeffs(ml.reshape(ml.conj(ml.ml_get(V, ml.ML_COLON, jj)), ml.ml_add(yorder, 1), n))
            f2 = ml.ml_mtimes(ml.ml_transpose(f2), converty)
            for kk in ml.ml_iter(ml.ml_colon(1, ml.ml_add(yorder, 1))):
                c2 = ml.ml_cell_set(c2, chebfun(ml.ml_get(f2, ml.ML_COLON, kk), ml.ml_get(domain, ml.ml_colon(3, 4)), 'coeffs'), kk)
                cellU = ml.ml_set_cow(cellU, ml.ml_get(c2, kk), kk, jj)
        return ml.ml_return_n(_nargout, cellU, S, cellV)
