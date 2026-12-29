"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
separableApprox = LazySymbol('chebfun_nd.translated.separableApprox._class', 'separableApprox')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    hm = ml.ml_empty()
    hp = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isa(f, 'spherefun'))):
        h = ml.ml_add(g, f)
    elif ml.ml_bool(ml.isempty(g)):
        h = f
    elif ml.ml_bool(ml.isempty(f)):
        h = g
    elif ml.ml_bool(ml.isa(g, 'double')):
        g = ml.compose(ml.ml_mtimes(0, f), ml.ml_add, g)
        h = ml.ml_add(f, g)
    elif ml.ml_bool(ml.ml_not(ml.isa(g, 'spherefun'))):
        ml.error('SPHEREFUN:plus:unknown', ml.ml_horzcat("Undefined function 'plus' for input arguments of type %s ", 'and %s.'), ml.class_(f), ml.class_(g))
    else:
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', f, g))):
            ml.error('SPHEREFUN:plus:domain', 'Inconsistent domains.')
        if ml.ml_bool(ml.ml_dispatch('iszero', f)):
            h = g
        elif ml.ml_bool(ml.ml_dispatch('iszero', g)):
            h = f
        elif ml.ml_bool(ml.isequal(f, ml.ml_neg(g))):
            h = ml.ml_mtimes(0, f)
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'extractPole', f)
            f = _out_0
            fPole = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'extractPole', g)
            g = _out_0
            gPole = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'partition', f)
            fp = _out_0
            fm = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'partition', g)
            gp = _out_0
            gm = _out_1
            hp = separableApprox.plus(fp, gp)
            r = ml.size(ml.ml_getfield(hp, 'cols'), 2)
            hp = ml.ml_setfield(hp, 'idxPlus', ml.ml_colon(1, r))
            hp = ml.ml_setfield(hp, 'pivotLocations', ml.ml_nan(r, 2))
            hm = separableApprox.plus(fm, gm)
            r = ml.size(ml.ml_getfield(hm, 'cols'), 2)
            hm = ml.ml_setfield(hm, 'idxMinus', ml.ml_colon(1, r))
            hm = ml.ml_setfield(hm, 'pivotLocations', ml.ml_nan(r, 2))
            if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(fPole))) or ml.ml_bool(ml.ml_not(ml.isempty(gPole))))):
                tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.max(ml.ml_horzcat(ml.ml_dispatch('vscale', f), ml.ml_dispatch('vscale', fPole), ml.ml_dispatch('vscale', g), ml.ml_dispatch('vscale', gPole))))
                g = addPoles(fPole, gPole, tol)
                if ml.ml_bool((ml.ml_bool(ml.ml_dispatch('iszero', g)) and ml.ml_bool(ml.ml_not(ml.isempty(hp))))):
                    g = spherefun(ml.ml_empty())
                hp = ml.ml_setfield(hp, 'cols', ml.ml_horzcat(ml.ml_getfield(g, 'cols'), ml.ml_getfield(hp, 'cols')))
                hp = ml.ml_setfield(hp, 'rows', ml.ml_horzcat(ml.ml_getfield(g, 'rows'), ml.ml_getfield(hp, 'rows')))
                hp = ml.ml_setfield(hp, 'pivotValues', ml.ml_vertcat(ml.ml_getfield(g, 'pivotValues'), ml.ml_getfield(hp, 'pivotValues')))
                hp = ml.ml_setfield(hp, 'pivotLocations', ml.ml_vertcat(ml.ml_getfield(g, 'pivotLocations'), ml.ml_getfield(hp, 'pivotLocations')))
                hp = ml.ml_setfield(hp, 'idxPlus', ml.ml_colon(1, ml.size(ml.ml_getfield(hp, 'cols'), 2)))
                hp = ml.ml_setfield(hp, 'nonZeroPoles', ml.ml_getfield(g, 'nonZeroPoles'))
            h = ml.ml_dispatch('combine', hp, hm)
            h = ml.ml_dispatch('projectOntoBMCI', h)
    return h

def addPoles(f: Any = _UNSET, g: Any = _UNSET, tol: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(g)):
        return f
    elif ml.ml_bool(ml.isempty(f)):
        f = g
        return f
    fmean = ml.mean(ml.ml_getfield(f, 'rows'))
    gmean = ml.mean(ml.ml_getfield(g, 'rows'))
    cols = ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(fmean, ml.ml_getfield(f, 'pivotValues')), ml.ml_getfield(f, 'cols')), ml.ml_mtimes(ml.ml_mrdivide(gmean, ml.ml_getfield(g, 'pivotValues')), ml.ml_getfield(g, 'cols')))
    if ml.ml_bool(ml.ml_le(ml.norm(cols), tol)):
        fmean = 0
        gmean = 0
        pivot = 0
    else:
        pivot = 1
    f = ml.ml_setfield(f, 'cols', ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(fmean, ml.ml_getfield(f, 'pivotValues')), ml.ml_getfield(f, 'cols')), ml.ml_mtimes(ml.ml_mrdivide(gmean, ml.ml_getfield(g, 'pivotValues')), ml.ml_getfield(g, 'cols'))))
    f = ml.ml_setfield(f, 'rows', chebfun('1', ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_colon(1, 2)), 'trig'))
    f = ml.ml_setfield(f, 'pivotValues', pivot)
    f = ml.ml_setfield(f, 'pivotLocations', ml.ml_horzcat(ml.nan, ml.nan))
    dom = ml.ml_getfield(f, 'domain')
    fpole1 = ml.feval(ml.ml_getfield(f, 'cols'), ml.ml_get(dom, 3))
    fpole2 = ml.feval(ml.ml_getfield(f, 'cols'), ml.ml_get(dom, 4))
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.abs(fpole1), tol)) or ml.ml_bool(ml.ml_gt(ml.abs(fpole2), tol)))):
        f = ml.ml_setfield(f, 'nonZeroPoles', 1)
    else:
        f = ml.ml_setfield(f, 'nonZeroPoles', 0)
    return f
