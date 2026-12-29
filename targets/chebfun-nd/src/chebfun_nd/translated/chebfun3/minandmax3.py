"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/minandmax3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def minandmax3(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        vals = ml.ml_empty()
        locs = ml.ml_empty()
        loc = ml.ml_empty()
        if ml.ml_bool(ml.isempty(f)):
            vals = ml.ml_empty()
            locs = ml.ml_empty()
            return ml.ml_return_n(_nargout, vals, locs)
        doNewton = 1
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', f)
        fCore = _out_0
        fCols = _out_1
        fRows = _out_2
        fTubes = _out_3
        dom = ml.ml_getfield(f, 'domain')
        if ml.ml_bool(ml.ml_dispatch('iszero', f)):
            locs = ml.ml_horzcat(ml.ml_mrdivide(ml.ml_add(ml.ml_get(dom, 1), ml.ml_get(dom, 2)), 2), ml.ml_mrdivide(ml.ml_add(ml.ml_get(dom, 3), ml.ml_get(dom, 4)), 2), ml.ml_mrdivide(ml.ml_add(ml.ml_get(dom, 5), ml.ml_get(dom, 6)), 2))
            locs = ml.ml_vertcat(locs, locs)
            vals = ml.ml_vertcat(0, 0)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, f)
        m = _out_0
        n = _out_1
        p = _out_2
        if ml.ml_bool(ml.ml_gt(ml.ml_dispatch('ndf', f), 5e4)):
            m = ml.min(m, 129)
            n = ml.min(n, 129)
            p = ml.min(p, 129)
        xpts = chebpts(m, ml.ml_getfield(fCols, 'domain'))
        ypts = chebpts(n, ml.ml_getfield(fRows, 'domain'))
        zpts = chebpts(p, ml.ml_getfield(fTubes, 'domain'))
        colVals = ml.feval(fCols, xpts)
        rowVals = ml.feval(fRows, ypts)
        tubeVals = ml.feval(fTubes, zpts)
        T = chebfun3.txm(chebfun3.txm(chebfun3.txm(fCore, colVals, 1), rowVals, 2), tubeVals, 3)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.ml_get(T, ml.ML_COLON))
        ignored = _out_0
        ind = _out_1
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ind2sub, ml.size(T), ind)
        col = _out_0
        row = _out_1
        tub = _out_2
        loc = ml.ml_set_cow(loc, ml.ml_get(xpts, col), 1, 1)
        loc = ml.ml_set_cow(loc, ml.ml_get(ypts, row), 1, 2)
        loc = ml.ml_set_cow(loc, ml.ml_get(zpts, tub), 1, 3)
        vals = ml.ml_set_cow(vals, ml.feval(f, ml.ml_get(loc, 1, 1), ml.ml_get(loc, 1, 2), ml.ml_get(loc, 1, 3)), 1)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.ml_get(T, ml.ML_COLON))
        ignored = _out_0
        ind = _out_1
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ind2sub, ml.size(T), ind)
        col = _out_0
        row = _out_1
        tub = _out_2
        loc = ml.ml_set_cow(loc, ml.ml_get(xpts, col), 2, 1)
        loc = ml.ml_set_cow(loc, ml.ml_get(ypts, row), 2, 2)
        loc = ml.ml_set_cow(loc, ml.ml_get(zpts, tub), 2, 3)
        vals = ml.ml_set_cow(vals, ml.feval(f, ml.ml_get(loc, 2, 1), ml.ml_get(loc, 2, 2), ml.ml_get(loc, 2, 3)), 2)
        lb = ml.ml_vertcat(ml.ml_get(dom, 1), ml.ml_get(dom, 3), ml.ml_get(dom, 5))
        ub = ml.ml_vertcat(ml.ml_get(dom, 2), ml.ml_get(dom, 4), ml.ml_get(dom, 6))
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ver('optim')))):
            options = ml.optimset('Display', 'none', 'TolFun', ml.eps, 'TolX', ml.eps, 'algorithm', 'active-set')
            _out_0, _out_1 = ml.ml_call_nargout(2, fmincon, (lambda f=f: ml.ml_anon((lambda x: ml.feval(f, ml.ml_get(x, 1), ml.ml_get(x, 2), ml.ml_get(x, 3))), '@(x)feval(f,x(1),x(2),x(3))'))(), ml.ml_get(loc, 1, ml.ML_COLON), ml.ml_empty(), ml.ml_empty(), ml.ml_empty(), ml.ml_empty(), lb, ub, ml.ml_empty(), options)
            minLoc = _out_0
            vals = ml.ml_set_cow(vals, _out_1, 1)
            _out_0, _out_1 = ml.ml_call_nargout(2, fmincon, (lambda f=f: ml.ml_anon((lambda x: ml.ml_neg(ml.feval(f, ml.ml_get(x, 1), ml.ml_get(x, 2), ml.ml_get(x, 3)))), '@(x)-feval(f,x(1),x(2),x(3))'))(), ml.ml_get(loc, 2, ml.ML_COLON), ml.ml_empty(), ml.ml_empty(), ml.ml_empty(), ml.ml_empty(), lb, ub, ml.ml_empty(), options)
            maxLoc = _out_0
            vals = ml.ml_set_cow(vals, _out_1, 2)
            vals = ml.ml_set_cow(vals, ml.ml_neg(ml.ml_get(vals, 2)), 2)
            loc = ml.ml_set_cow(loc, minLoc, 1, ml.ML_COLON)
            loc = ml.ml_set_cow(loc, maxLoc, 2, ml.ML_COLON)
            locs = loc
        else:
            try:
                map1 = bndfun.createMap(ml.ml_get(dom, ml.ml_colon(1, 2)))
                map2 = bndfun.createMap(ml.ml_get(dom, ml.ml_colon(3, 4)))
                map3 = bndfun.createMap(ml.ml_get(dom, ml.ml_colon(5, 6)))
                loc = ml.ml_set_cow(loc, ml.asin(ml.ml_get(ml.ml_getfield(map1, 'Inv', False), ml.ml_get(loc, ml.ML_COLON, 1))), ml.ML_COLON, 1)
                loc = ml.ml_set_cow(loc, ml.asin(ml.ml_get(ml.ml_getfield(map2, 'Inv', False), ml.ml_get(loc, ml.ML_COLON, 2))), ml.ML_COLON, 2)
                loc = ml.ml_set_cow(loc, ml.asin(ml.ml_get(ml.ml_getfield(map3, 'Inv', False), ml.ml_get(loc, ml.ML_COLON, 3))), ml.ML_COLON, 3)
                map1 = (lambda map1=map1: ml.ml_anon((lambda x: ml.ml_get(ml.ml_getfield(map1, 'For', False), ml.sin(x))), '@(x)map1.For(sin(x))'))()
                map2 = (lambda map2=map2: ml.ml_anon((lambda x: ml.ml_get(ml.ml_getfield(map2, 'For', False), ml.sin(x))), '@(x)map2.For(sin(x))'))()
                map3 = (lambda map3=map3: ml.ml_anon((lambda x: ml.ml_get(ml.ml_getfield(map3, 'For', False), ml.sin(x))), '@(x)map3.For(sin(x))'))()
                options = ml.optimset('Display', 'off', 'TolFun', ml.eps, 'TolX', ml.eps)
                warnstate = ml.warning()
                ml.warning('off')
                f_mapped = (lambda f=f, map1=map1, map2=map2, map3=map3: ml.ml_anon((lambda x: ml.feval(f, ml.ml_get(map1, ml.ml_get(x, 1)), ml.ml_get(map2, ml.ml_get(x, 2)), ml.ml_get(map3, ml.ml_get(x, 3)))), '@(x)feval(f,map1(x(1)),map2(x(2)),map3(x(3)))'))()
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.fminsearch, (lambda f_mapped=f_mapped: ml.ml_anon((lambda x: ml.ml_get(f_mapped, x)), '@(x)f_mapped(x)'))(), ml.ml_get(loc, 1, ml.ML_COLON), options)
                minLoc = _out_0
                vals = ml.ml_set_cow(vals, _out_1, 1)
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.fminsearch, (lambda f_mapped=f_mapped: ml.ml_anon((lambda x: ml.ml_neg(ml.ml_get(f_mapped, x))), '@(x)-f_mapped(x)'))(), ml.ml_get(loc, 2, ml.ML_COLON), options)
                maxLoc = _out_0
                vals = ml.ml_set_cow(vals, _out_1, 2)
                vals = ml.ml_set_cow(vals, ml.ml_neg(ml.ml_get(vals, 2)), 2)
                loc = ml.ml_set_cow(loc, ml.ml_get(map1, ml.ml_vertcat(ml.ml_get(minLoc, 1), ml.ml_get(maxLoc, 1))), ml.ml_colon(1, 2), 1)
                loc = ml.ml_set_cow(loc, ml.ml_get(map2, ml.ml_vertcat(ml.ml_get(minLoc, 2), ml.ml_get(maxLoc, 2))), ml.ml_colon(1, 2), 2)
                loc = ml.ml_set_cow(loc, ml.ml_get(map3, ml.ml_vertcat(ml.ml_get(minLoc, 3), ml.ml_get(maxLoc, 3))), ml.ml_colon(1, 2), 3)
                ml.warning(warnstate)
                locs = loc
            except Exception:
                pass
        if ml.ml_bool(doNewton):
            locsOld = locs
            valsOld = vals
            if ml.ml_bool(isOutOfDomain(locs, dom)):
                return ml.ml_return_n(_nargout, vals, locs)
            H = Hessian(f)
            gradF = ml.ml_dispatch('grad', f)
            gradF = (lambda gradF=gradF: ml.ml_anon((lambda x, y, z: ml.ml_get(gradF, x, y, z)), '@(x,y,z)gradF(x,y,z)'))()
            warning_state = ml.warning('off', 'MATLAB:singularMatrix')
            try:
                ml.lastwarn('')
                k = 1
                for iter in ml.ml_iter(ml.ml_colon(1, k)):
                    locs = ml.ml_set_cow(locs, newton_opt(ml.ml_get(locs, 1, ml.ML_COLON), H, gradF), 1, ml.ML_COLON)
                    vals = ml.ml_set_cow(vals, ml.feval(f, ml.ml_get(locs, 1, 1), ml.ml_get(locs, 1, 2), ml.ml_get(locs, 1, 3)), ml.ML_COLON, 1)
                    locs = ml.ml_set_cow(locs, newton_opt(ml.ml_get(locs, 2, ml.ML_COLON), H, gradF), 2, ml.ML_COLON)
                    vals = ml.ml_set_cow(vals, ml.feval(f, ml.ml_get(locs, 2, 1), ml.ml_get(locs, 2, 2), ml.ml_get(locs, 2, 3)), ml.ML_COLON, 2)
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.lastwarn)
                ignored = _out_0
                last_warn = _out_1
                if ml.ml_bool(ml.strcmp(last_warn, 'MATLAB:singularMatrix')):
                    locs = locsOld
                    vals = valsOld
                    return ml.ml_return_n(_nargout, vals, locs)
                ml.warning(warning_state)
            except Exception as _raw_exc:
                err = ml.ml_wrap_exception(_raw_exc)
                ml.warning(warning_state)
                ml.rethrow(err)
            if ml.ml_bool(isOutOfDomain(locs, dom)):
                locs = locsOld
                vals = valsOld
        return ml.ml_return_n(_nargout, vals, locs)

def Hessian(f: Any = _UNSET) -> Any:
    H = ml.ml_empty()
    H11 = ml.diff(f, 2, 1)
    H12 = ml.diff(ml.diff(f, 1, 2), 1, 1)
    H13 = ml.diff(ml.diff(f, 1, 3), 1, 1)
    H21 = ml.diff(ml.diff(f, 1, 1), 1, 2)
    H22 = ml.diff(f, 2, 2)
    H23 = ml.diff(ml.diff(f, 1, 3), 1, 2)
    H31 = ml.diff(ml.diff(f, 1, 1), 1, 3)
    H32 = ml.diff(ml.diff(f, 1, 2), 1, 3)
    H33 = ml.diff(f, 2, 3)
    H = (lambda H11=H11, H12=H12, H13=H13, H21=H21, H22=H22, H23=H23, H31=H31, H32=H32, H33=H33: ml.ml_anon((lambda x, y, z: ml.ml_vertcat(ml.ml_horzcat(ml.feval(H11, x, y, z), ml.feval(H12, x, y, z), ml.feval(H13, x, y, z)), ml.ml_horzcat(ml.feval(H21, x, y, z), ml.feval(H22, x, y, z), ml.feval(H23, x, y, z)), ml.ml_horzcat(ml.feval(H31, x, y, z), ml.feval(H32, x, y, z), ml.feval(H33, x, y, z)))), '@(x,y,z)[feval(H11,x,y,z)feval(H12,x,y,z)feval(H13,x,y,z);feval(H21,x,y,z)feval(H22,x,y,z)feval(H23,x,y,z);feval(H31,x,y,z)feval(H32,x,y,z)feval(H33,x,y,z)]'))()
    return H

def newton_opt(init: Any = _UNSET, H: Any = _UNSET, gradF: Any = _UNSET) -> Any:
    sol = ml.ml_empty()
    x = ml.ml_get(init, 1)
    y = ml.ml_get(init, 2)
    z = ml.ml_get(init, 3)
    rhs = ml.ml_neg(ml.ml_get(gradF, x, y, z))
    h = ml.ml_mldivide(ml.ml_get(H, x, y, z), rhs)
    sol = ml.ml_add(ml.ml_transpose(init), h)
    return sol

def isOutOfDomain(locs: Any = _UNSET, dom: Any = _UNSET) -> Any:
    check = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_le(ml.ml_get(locs, 1, 1), ml.ml_get(dom, 1))) or ml.ml_bool(ml.ml_ge(ml.ml_get(locs, 1, 1), ml.ml_get(dom, 2))))) or ml.ml_bool(ml.ml_le(ml.ml_get(locs, 1, 2), ml.ml_get(dom, 3))))) or ml.ml_bool(ml.ml_ge(ml.ml_get(locs, 1, 2), ml.ml_get(dom, 4))))) or ml.ml_bool(ml.ml_le(ml.ml_get(locs, 1, 3), ml.ml_get(dom, 5))))) or ml.ml_bool(ml.ml_ge(ml.ml_get(locs, 1, 3), ml.ml_get(dom, 6))))):
        check = ml.true
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_le(ml.ml_get(locs, 2, 1), ml.ml_get(dom, 1))) or ml.ml_bool(ml.ml_ge(ml.ml_get(locs, 2, 1), ml.ml_get(dom, 2))))) or ml.ml_bool(ml.ml_le(ml.ml_get(locs, 2, 2), ml.ml_get(dom, 3))))) or ml.ml_bool(ml.ml_ge(ml.ml_get(locs, 2, 2), ml.ml_get(dom, 4))))) or ml.ml_bool(ml.ml_le(ml.ml_get(locs, 2, 3), ml.ml_get(dom, 5))))) or ml.ml_bool(ml.ml_ge(ml.ml_get(locs, 2, 3), ml.ml_get(dom, 6))))):
        check = ml.true
    else:
        check = ml.false
    return check
