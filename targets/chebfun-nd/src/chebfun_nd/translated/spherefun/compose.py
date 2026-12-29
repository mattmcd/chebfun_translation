"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2eps = LazySymbol('chebfun_nd.translated.chebfun2eps', 'chebfun2eps')
isSubset = LazySymbol('chebfun_target.translated.isSubset', 'isSubset')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def compose(f: Any = _UNSET, op: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f, op) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    if ml.ml_bool(ml.isempty(op)):
        return f
    elif ml.ml_bool(ml.isempty(f)):
        f = op
    elif ml.ml_bool(ml.isa(op, 'chebfun')):
        if ml.ml_bool(ml.ml_gt(ml.length(ml.ml_getfield(op, 'domain')), 2)):
            ml.warning('CHEBFUN:SPHEREFUN:compose:pieces', ml.ml_horzcat('The composition of a CHEBFUN with several pieces and a SPHEREFUN\\n', 'might be inaccurate.'))
        vals = ml.ml_dispatch('minandmax2est', f)
        tol = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(100, chebfun2eps()), ml.max(ml.ml_dispatch('vscale', f), ml.ml_dispatch('vscale', op))), ml.norm(ml.ml_getfield(f, 'domain'), ml.inf))
        if ml.ml_bool(ml.ml_not(isSubset(vals, ml.ml_getfield(op, 'domain'), tol))):
            ml.error('CHEBFUN:SPHEREFUN:COMPOSE:DomainMismatch', 'OP(F) is not defined, since image(F) is not contained in domain(OP).')
        nColumns = ml.size(op, 2)
        if ml.ml_bool(ml.ml_eq(nColumns, 1)):
            f = spherefun((lambda f=f, op=op: ml.ml_anon((lambda x, y: ml.ml_get(op, ml.feval(f, x, y))), '@(x,y)op(feval(f,x,y))'))(), ml.ml_getfield(f, 'domain'))
        elif ml.ml_bool(ml.ml_eq(nColumns, 3)):
            op1 = ml.ml_get(op, ml.ML_COLON, 1)
            op2 = ml.ml_get(op, ml.ML_COLON, 2)
            op3 = ml.ml_get(op, ml.ML_COLON, 3)
            f = spherefunv((lambda f=f, op1=op1: ml.ml_anon((lambda x, y: ml.ml_get(op1, ml.feval(f, x, y))), '@(x,y)op1(feval(f,x,y))'))(), (lambda f=f, op2=op2: ml.ml_anon((lambda x, y: ml.ml_get(op2, ml.feval(f, x, y))), '@(x,y)op2(feval(f,x,y))'))(), (lambda f=f, op3=op3: ml.ml_anon((lambda x, y: ml.ml_get(op3, ml.feval(f, x, y))), '@(x,y)op3(feval(f,x,y))'))())
        else:
            ml.error('CHEBFUN:SPHEREFUN:COMPOSE:Columns', 'The CHEBFUN object must have 1 or 3 columns.')
    elif ml.ml_bool(ml.isa(op, 'chebfun2')):
        vals = ml.ml_dispatch('minandmax2est', f)
        tol = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(100, chebfun2eps()), ml.max(ml.ml_dispatch('vscale', f), ml.ml_dispatch('vscale', op))), ml.norm(ml.ml_getfield(f, 'domain'), ml.inf))
        if ml.ml_bool(ml.ml_not(isSubset(vals, ml.ml_get(ml.ml_getfield(op, 'domain', False), ml.ml_colon(1, 2)), tol))):
            ml.error('CHEBFUN:SPHEREFUN:COMPOSE:DomainMismatch2', 'OP(F) is not defined, since image(F) is not contained in domain(OP).')
        f = spherefun((lambda f=f, op=op: ml.ml_anon((lambda x, y: ml.ml_get(op, ml.feval(ml.real(f), x, y), ml.feval(ml.imag(f), x, y))), '@(x,y)op(feval(real(f),x,y),feval(imag(f),x,y))'))(), ml.ml_getfield(f, 'domain'))
    elif ml.ml_bool(ml.isa(op, 'chebfun2v')):
        if ml.ml_bool(ml.ml_ne(ml.ml_getfield(op, 'nComponents'), 3)):
            ml.error('CHEBFUN:SPHEREFUN:COMPOSE:C2VnComponents', 'The Chebfun2v objects must have three components.')
        op1 = ml.ml_get(op, 1)
        op2 = ml.ml_get(op, 2)
        op3 = ml.ml_get(op, 3)
        vals = ml.ml_dispatch('minandmax2est', f)
        tol = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(100, chebfun2eps()), ml.max(ml.ml_dispatch('vscale', f), ml.ml_dispatch('vscale', op))), ml.norm(ml.ml_getfield(f, 'domain'), ml.inf))
        if ml.ml_bool(ml.ml_not(isSubset(vals, ml.ml_get(ml.ml_getfield(op1, 'domain', False), ml.ml_colon(1, 2)), tol))):
            ml.error('CHEBFUN:SPHEREFUN:COMPOSE:DomainMismatch2v', 'OP(F) is not defined, since image(F) is not contained in domain(OP).')
        realf = ml.real(f)
        imagf = ml.imag(f)
        f = spherefunv((lambda imagf=imagf, op1=op1, realf=realf: ml.ml_anon((lambda x, y: ml.ml_get(op1, ml.feval(realf, x, y), ml.feval(imagf, x, y))), '@(x,y)op1(feval(realf,x,y),feval(imagf,x,y))'))(), (lambda imagf=imagf, op2=op2, realf=realf: ml.ml_anon((lambda x, y: ml.ml_get(op2, ml.feval(realf, x, y), ml.feval(imagf, x, y))), '@(x,y)op2(feval(realf,x,y),feval(imagf,x,y))'))(), (lambda imagf=imagf, op3=op3, realf=realf: ml.ml_anon((lambda x, y: ml.ml_get(op3, ml.feval(realf, x, y), ml.feval(imagf, x, y))), '@(x,y)op3(feval(realf,x,y),feval(imagf,x,y))'))())
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.ml_eq(ml.nargin(op), 1)))):
        f = spherefun((lambda f=f, op=op: ml.ml_anon((lambda x, y: ml.ml_get(op, ml.feval(f, x, y))), '@(x,y)op(feval(f,x,y))'))(), ml.ml_getfield(f, 'domain'))
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 3)) and ml.ml_bool(ml.ml_eq(ml.nargin(op), 2)))):
        g = ml.ml_cell_get(varargin, 1)
        if ml.ml_bool(ml.isa(g, 'double')):
            g = spherefun((lambda g=g: ml.ml_anon((lambda x, y, z: ml.ml_add(g, ml.ml_mtimes(0, x))), '@(x,y,z)g+0*x'))(), ml.ml_getfield(f, 'domain'))
        if ml.ml_bool(ml.isa(f, 'double')):
            f = spherefun((lambda f=f: ml.ml_anon((lambda x, y, z: ml.ml_add(f, ml.ml_mtimes(0, x))), '@(x,y,z)f+0*x'))(), ml.ml_getfield(g, 'domain'))
        f = spherefun((lambda f=f, g=g, op=op: ml.ml_anon((lambda x, y: ml.ml_get(op, ml.feval(f, x, y), ml.feval(g, x, y))), '@(x,y)op(feval(f,x,y),feval(g,x,y))'))(), ml.ml_getfield(f, 'domain'))
    else:
        ml.error('CHEBFUN:SPHEREFUN:COMPOSE:OP', 'NARGIN(OP) not correct.')
    return f
