"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun2eps = LazySymbol('chebfun_nd.translated.chebfun2eps', 'chebfun2eps')
isSubset = LazySymbol('chebfun_target.translated.isSubset', 'isSubset')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def compose(f: Any = _UNSET, op: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f, op) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    if ml.ml_bool(ml.isa(op, 'chebfun')):
        if ml.ml_bool(ml.ml_not(ml.isreal(f))):
            ml.error('CHEBFUN:CHEBFUN2:COMPOSE:Complex', 'Composition of a CHEBFUN and a complex CHEBFUN2 is not defined.')
        if ml.ml_bool(ml.ml_gt(ml.length(ml.ml_getfield(op, 'domain')), 2)):
            ml.warning('CHEBFUN:CHEBFUN2:compose:pieces', ml.ml_horzcat('The composition of a CHEBFUN with several pieces and a CHEBFUN2\\n', 'might be inaccurate.'))
        vals = ml.ml_dispatch('minandmax2est', f)
        tol = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(100, chebfun2eps()), ml.max(ml.ml_dispatch('vscale', f), ml.ml_dispatch('vscale', op))), ml.norm(ml.ml_getfield(f, 'domain'), ml.inf))
        if ml.ml_bool(ml.ml_not(isSubset(vals, ml.ml_getfield(op, 'domain'), tol))):
            ml.error('CHEBFUN:CHEBFUN2:COMPOSE:DomainMismatch', 'OP(F) is not defined, since image(F) is not contained in domain(OP).')
        nColumns = ml.size(op, 2)
        if ml.ml_bool(ml.ml_le(nColumns, 3)):
            funtype = 'cheb'
            isTrig = ml.ml_horzcat(ml.ml_dispatch('isPeriodicTech', ml.ml_getfield(f, 'rows')), ml.ml_dispatch('isPeriodicTech', ml.ml_getfield(f, 'cols')))
            if ml.ml_bool((ml.ml_bool(ml.ml_get(isTrig, 1)) and ml.ml_bool(ml.ml_get(isTrig, 2)))):
                funtype = 'trig'
            elif ml.ml_bool((ml.ml_bool(ml.ml_get(isTrig, 1)) and ml.ml_bool(ml.ml_not(ml.ml_get(isTrig, 2))))):
                funtype = 'trigx'
            elif ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_get(isTrig, 1))) and ml.ml_bool(ml.ml_get(isTrig, 2)))):
                funtype = 'trigy'
            opcolumn = ml.ml_get(op, ml.ML_COLON, 1)
            F = chebfun2((lambda f=f, opcolumn=opcolumn: ml.ml_anon((lambda x, y: ml.ml_get(opcolumn, ml.feval(f, x, y))), '@(x,y)opcolumn(feval(f,x,y))'))(), ml.ml_getfield(f, 'domain'), funtype)
            for jj in ml.ml_iter(ml.ml_colon(2, nColumns)):
                opcolumn = ml.ml_get(op, ml.ML_COLON, jj)
                F = ml.ml_vertcat(F, chebfun2((lambda f=f, opcolumn=opcolumn: ml.ml_anon((lambda x, y: ml.ml_get(opcolumn, ml.feval(f, x, y))), '@(x,y)opcolumn(feval(f,x,y))'))(), ml.ml_getfield(f, 'domain'), funtype))
            f = F
        else:
            ml.error('CHEBFUN:CHEBFUN2:COMPOSE:Columns', 'The CHEBFUN object must have 1, 2, or 3 columns.')
    elif ml.ml_bool((ml.ml_bool(ml.isa(op, 'chebfun2')) or ml.ml_bool(ml.isa(op, 'chebfun2v')))):
        F = ml.ml_vertcat(ml.real(f), ml.imag(f))
        f = ml.compose(F, op)
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.ml_eq(ml.nargin(op), 1)))):
        funtype = 'cheb'
        isTrig = ml.ml_horzcat(ml.ml_dispatch('isPeriodicTech', ml.ml_getfield(f, 'rows')), ml.ml_dispatch('isPeriodicTech', ml.ml_getfield(f, 'cols')))
        if ml.ml_bool((ml.ml_bool(ml.ml_get(isTrig, 1)) and ml.ml_bool(ml.ml_get(isTrig, 2)))):
            funtype = 'trig'
        elif ml.ml_bool((ml.ml_bool(ml.ml_get(isTrig, 1)) and ml.ml_bool(ml.ml_not(ml.ml_get(isTrig, 2))))):
            funtype = 'trigx'
        elif ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_get(isTrig, 1))) and ml.ml_bool(ml.ml_get(isTrig, 2)))):
            funtype = 'trigy'
        f = chebfun2((lambda f=f, op=op: ml.ml_anon((lambda x, y: ml.ml_get(op, ml.feval(f, x, y))), '@(x,y)op(feval(f,x,y))'))(), ml.ml_getfield(f, 'domain'), funtype)
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 3)) and ml.ml_bool(ml.ml_eq(ml.nargin(op), 2)))):
        g = ml.ml_cell_get(varargin, 1)
        funtype = 'cheb'
        isTrigf = ml.ml_horzcat(ml.false, ml.false)
        isTrigg = ml.ml_horzcat(ml.false, ml.false)
        if ml.ml_bool(ml.isa(f, 'chebfun2')):
            isTrigf = ml.ml_horzcat(ml.ml_dispatch('isPeriodicTech', ml.ml_getfield(f, 'rows')), ml.ml_dispatch('isPeriodicTech', ml.ml_getfield(f, 'cols')))
        elif ml.ml_bool(ml.isscalar(f)):
            isTrigf = ml.ml_horzcat(ml.true, ml.true)
        if ml.ml_bool(ml.isa(g, 'chebfun2')):
            isTrigg = ml.ml_horzcat(ml.ml_dispatch('isPeriodicTech', ml.ml_getfield(g, 'rows')), ml.ml_dispatch('isPeriodicTech', ml.ml_getfield(g, 'cols')))
        elif ml.ml_bool(ml.isscalar(g)):
            isTrigg = ml.ml_horzcat(ml.true, ml.true)
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_get(isTrigf, 1)) and ml.ml_bool(ml.ml_get(isTrigg, 1)))) and ml.ml_bool(ml.ml_get(isTrigf, 2)))) and ml.ml_bool(ml.ml_get(isTrigg, 2)))):
            funtype = 'trig'
        elif ml.ml_bool((ml.ml_bool(ml.ml_get(isTrigf, 1)) and ml.ml_bool(ml.ml_get(isTrigg, 1)))):
            funtype = 'trigx'
        elif ml.ml_bool((ml.ml_bool(ml.ml_get(isTrigf, 2)) and ml.ml_bool(ml.ml_get(isTrigg, 2)))):
            funtype = 'trigy'
        if ml.ml_bool(ml.isa(g, 'double')):
            g = chebfun2(g, ml.ml_getfield(f, 'domain'))
        if ml.ml_bool(ml.isa(f, 'double')):
            f = chebfun2(f, ml.ml_getfield(g, 'domain'))
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', f, g))):
            ml.error('CHEBFUN:CHEBFUN2:COMPOSE:DomainIncompatible', 'The CHEBFUN2 objects do not share the same domain')
        f = chebfun2((lambda f=f, g=g, op=op: ml.ml_anon((lambda x, y: ml.ml_get(op, ml.feval(f, x, y), ml.feval(g, x, y))), '@(x,y)op(feval(f,x,y),feval(g,x,y))'))(), ml.ml_getfield(f, 'domain'), funtype)
    else:
        ml.error('CHEBFUN:CHEBFUN2:COMPOSE:OP', 'NARGIN(OP) not correct.')
    return f
