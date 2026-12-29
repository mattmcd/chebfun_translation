"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def roots(f: Any = _UNSET, g: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f, g) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    r = ml.ml_empty()
    data = ml.ml_empty()
    x = ml.ml_empty()
    y = ml.ml_empty()
    def snap(d: Any = _UNSET) -> Any:
        nonlocal n
        if d is not _UNSET:
            d = ml.ml_copy(d)
        n = ml.length(d)
        if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.real(ml.ml_get(d, 1)), ml.ml_get(dom, 2))), ml.ml_mtimes(0.02, scl))):
            dx0 = ml.ml_sub(ml.ml_get(dom, 2), ml.real(ml.ml_get(d, 2)))
            dx = ml.real(ml.ml_sub(ml.ml_get(d, 1), ml.ml_get(d, 2)))
            d = ml.ml_set_cow(d, ml.ml_add(ml.ml_get(d, 2), ml.ml_mtimes(ml.ml_mrdivide(dx0, dx), ml.ml_sub(ml.ml_get(d, 1), ml.ml_get(d, 2)))), 1)
        if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.real(ml.ml_get(d, n)), ml.ml_get(dom, 2))), ml.ml_mtimes(0.02, scl))):
            dx0 = ml.ml_sub(ml.ml_get(dom, 2), ml.real(ml.ml_get(d, ml.ml_sub(n, 1))))
            dx = ml.real(ml.ml_sub(ml.ml_get(d, n), ml.ml_get(d, ml.ml_sub(n, 1))))
            d = ml.ml_set_cow(d, ml.ml_add(ml.ml_get(d, ml.ml_sub(n, 1)), ml.ml_mtimes(ml.ml_mrdivide(dx0, dx), ml.ml_sub(ml.ml_get(d, n), ml.ml_get(d, ml.ml_sub(n, 1))))), n)
        if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.real(ml.ml_get(d, 1)), ml.ml_get(dom, 1))), ml.ml_mtimes(0.02, scl))):
            dx0 = ml.ml_sub(ml.ml_get(dom, 1), ml.real(ml.ml_get(d, 2)))
            dx = ml.real(ml.ml_sub(ml.ml_get(d, 1), ml.ml_get(d, 2)))
            d = ml.ml_set_cow(d, ml.ml_add(ml.ml_get(d, 2), ml.ml_mtimes(ml.ml_mrdivide(dx0, dx), ml.ml_sub(ml.ml_get(d, 1), ml.ml_get(d, 2)))), 1)
        if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.real(ml.ml_get(d, n)), ml.ml_get(dom, 1))), ml.ml_mtimes(0.02, scl))):
            dx0 = ml.ml_sub(ml.ml_get(dom, 1), ml.real(ml.ml_get(d, ml.ml_sub(n, 1))))
            dx = ml.real(ml.ml_sub(ml.ml_get(d, n), ml.ml_get(d, ml.ml_sub(n, 1))))
            d = ml.ml_set_cow(d, ml.ml_add(ml.ml_get(d, ml.ml_sub(n, 1)), ml.ml_mtimes(ml.ml_mrdivide(dx0, dx), ml.ml_sub(ml.ml_get(d, n), ml.ml_get(d, ml.ml_sub(n, 1))))), n)
        if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.imag(ml.ml_get(d, 1)), ml.ml_get(dom, 4))), ml.ml_mtimes(0.02, scl))):
            dy0 = ml.ml_sub(ml.ml_get(dom, 4), ml.imag(ml.ml_get(d, 2)))
            dy = ml.imag(ml.ml_sub(ml.ml_get(d, 1), ml.ml_get(d, 2)))
            d = ml.ml_set_cow(d, ml.ml_add(ml.ml_get(d, 2), ml.ml_mtimes(ml.ml_mrdivide(dy0, dy), ml.ml_sub(ml.ml_get(d, 1), ml.ml_get(d, 2)))), 1)
        if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.imag(ml.ml_get(d, n)), ml.ml_get(dom, 4))), ml.ml_mtimes(0.02, scl))):
            dy0 = ml.ml_sub(ml.ml_get(dom, 4), ml.imag(ml.ml_get(d, ml.ml_sub(n, 1))))
            dy = ml.imag(ml.ml_sub(ml.ml_get(d, n), ml.ml_get(d, ml.ml_sub(n, 1))))
            d = ml.ml_set_cow(d, ml.ml_add(ml.ml_get(d, ml.ml_sub(n, 1)), ml.ml_mtimes(ml.ml_mrdivide(dy0, dy), ml.ml_sub(ml.ml_get(d, n), ml.ml_get(d, ml.ml_sub(n, 1))))), n)
        if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.imag(ml.ml_get(d, 1)), ml.ml_get(dom, 3))), ml.ml_mtimes(0.02, scl))):
            dy0 = ml.ml_sub(ml.ml_get(dom, 3), ml.imag(ml.ml_get(d, 2)))
            dy = ml.imag(ml.ml_sub(ml.ml_get(d, 1), ml.ml_get(d, 2)))
            d = ml.ml_set_cow(d, ml.ml_add(ml.ml_get(d, 2), ml.ml_mtimes(ml.ml_mrdivide(dy0, dy), ml.ml_sub(ml.ml_get(d, 1), ml.ml_get(d, 2)))), 1)
        if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.imag(ml.ml_get(d, n)), ml.ml_get(dom, 3))), ml.ml_mtimes(0.02, scl))):
            dy0 = ml.ml_sub(ml.ml_get(dom, 3), ml.imag(ml.ml_get(d, ml.ml_sub(n, 1))))
            dy = ml.imag(ml.ml_sub(ml.ml_get(d, n), ml.ml_get(d, ml.ml_sub(n, 1))))
            d = ml.ml_set_cow(d, ml.ml_add(ml.ml_get(d, ml.ml_sub(n, 1)), ml.ml_mtimes(ml.ml_mrdivide(dy0, dy), ml.ml_sub(ml.ml_get(d, n), ml.ml_get(d, ml.ml_sub(n, 1))))), n)
        return d

    if ml.ml_bool(ml.isempty(f)):
        r = ml.ml_empty()
        return r
    dom = ml.ml_getfield(f, 'domain')
    scl = ml.norm(dom, ml.inf)
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        if ml.ml_bool(ml.ml_eq(ml.length(f), 1)):
            cols = ml.ml_getfield(f, 'cols')
            rows = ml.ml_getfield(f, 'rows')
            yrts = ml.ml_mtimes(1j, ml.ml_add(ml.roots(cols), ml.realmin))
            xrts = ml.ml_add(ml.roots(rows), ml.ml_mtimes(ml.realmin, 1j))
            r = chebfun()
            dom = ml.ml_getfield(rows, 'domain')
            len_ = ml.ml_mrdivide(ml.ml_sub(ml.ml_get(dom, 2), ml.ml_get(dom, 1)), 2)
            for j in ml.ml_iter(ml.ml_colon(1, ml.numel(yrts))):
                f = chebfun((lambda dom=dom, j=j, len_=len_, yrts=yrts: ml.ml_anon((lambda x: ml.ml_add(ml.ml_add(ml.ml_mtimes(len_, ml.ml_add(x, 1)), ml.ml_get(dom, 1)), ml.ml_get(yrts, j))), '@(x)(len*(x+1)+dom(1))+yrts(j)'))())
                r = ml.ml_horzcat(r, f)
            dom = ml.ml_getfield(cols, 'domain')
            len_ = ml.ml_mrdivide(ml.ml_sub(ml.ml_get(dom, 2), ml.ml_get(dom, 1)), 2)
            for j in ml.ml_iter(ml.ml_colon(1, ml.numel(xrts))):
                f = chebfun((lambda dom=dom, j=j, len_=len_, xrts=xrts: ml.ml_anon((lambda x: ml.ml_add(ml.ml_mtimes(1j, ml.ml_add(ml.ml_mtimes(len_, ml.ml_add(x, 1)), ml.ml_get(dom, 1))), ml.ml_get(xrts, j))), '@(x)1i*(len*(x+1)+dom(1))+xrts(j)'))())
                r = ml.ml_horzcat(r, f)
        elif ml.ml_bool(ml.isreal(f)):
            n = 502
            x = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), n)
            x = ml.ml_set_cow(x, ml.ml_empty(), 1)
            x = ml.ml_set_cow(x, ml.ml_empty(), ml.ml_end(x, 0, 1))
            y = ml.linspace(ml.ml_get(dom, 3), ml.ml_get(dom, 4), n)
            y = ml.ml_set_cow(y, ml.ml_empty(), 1)
            y = ml.ml_set_cow(y, ml.ml_empty(), ml.ml_end(y, 0, 1))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
            xx = _out_0
            yy = _out_1
            vals = ml.feval(f, xx, yy)
            C = ml.contourc(x, y, vals, ml.ml_mtimes(0, ml.ml_horzcat(1, 1)))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'grad', f)
            fx = _out_0
            fy = _out_1
            gradf = (lambda fx=fx, fy=fy: ml.ml_anon((lambda data: ml.ml_add(ml.feval(fx, ml.real(data), ml.imag(data)), ml.ml_mtimes(1j, ml.feval(fy, ml.real(data), ml.imag(data))))), '@(data)feval(fx,real(data),imag(data))+1i*feval(fy,real(data),imag(data))'))()
            fval = (lambda f=f: ml.ml_anon((lambda data: ml.feval(f, ml.real(data), ml.imag(data))), '@(data)feval(f,real(data),imag(data))'))()
            j = 1
            r = chebfun()
            while ml.ml_bool(ml.ml_lt(j, ml.length(C))):
                k = ml.ml_add(j, ml.ml_get(C, 2, j))
                D = ml.ml_get(C, ml.ML_COLON, ml.ml_colon(ml.ml_add(j, 1), k))
                data = ml.ml_transpose(ml.ml_add(ml.ml_get(D, 1, ml.ML_COLON), ml.ml_mtimes(1j, ml.ml_add(ml.ml_get(D, 2, ml.ML_COLON), ml.realmin))))
                ii = ml.find(ml.ml_lt(ml.abs(ml.diff(data)), ml.ml_mtimes(1e-8, scl)))
                data = ml.ml_set_cow(data, ml.ml_empty(), ii)
                npts = ml.length(data)
                err = 999
                errnew = 1e-2
                stepno = 0
                curvenew = chebfun(data)
                while ml.ml_bool((ml.ml_bool(ml.ml_lt(errnew, err)) and ml.ml_bool(ml.ml_lt(stepno, 6)))):
                    stepno = ml.ml_add(stepno, 1)
                    err = errnew
                    curve = curvenew
                    s = ml.ml_vertcat(0, ml.cumsum(ml.abs(ml.diff(data))))
                    s = ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(2, s), ml.ml_get(s, ml.ml_end(s, 0, 1))), 1)
                    data = ml.interp1(s, data, chebpts(ml.length(data)), 'spline')
                    curvenew = chebfun(data)
                    data = ml.ml_get(curvenew, chebpts(npts))
                    data = snap(data)
                    ff = ml.ml_get(fval, data)
                    g = ml.ml_get(gradf, data)
                    errnew = ml.ml_mrdivide(ml.norm(ff, ml.inf), ml.ml_dispatch('vscale', f))
                    data = ml.ml_sub(data, ml.ml_times(ff, ml.ml_rdivide(g, ml.ml_power(ml.abs(g), 2))))
                    curvenew = chebfun(data)
                    curvenew = ml.ml_dispatch('simplify', curvenew)
                j = ml.ml_add(k, 1)
                r = ml.ml_horzcat(r, curve)
        else:
            r = ml.roots(ml.ml_vertcat(ml.real(f), ml.imag(f)))
            if ml.ml_bool(ml.ml_not(ml.isempty(r))):
                r = ml.ml_add(ml.ml_get(r, ml.ML_COLON, 1), ml.ml_mtimes(1j, ml.ml_get(r, ml.ML_COLON, 2)))
    elif ml.ml_bool(ml.isa(g, 'separableApprox')):
        r = ml.roots(chebfun2v(f, g), *(varargin[0] if varargin else ()))
    return r
