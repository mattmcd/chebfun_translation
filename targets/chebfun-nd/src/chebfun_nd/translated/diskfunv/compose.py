"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2eps = LazySymbol('chebfun_nd.translated.chebfun2eps', 'chebfun2eps')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')
isSubset = LazySymbol('chebfun_target.translated.isSubset', 'isSubset')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def compose(f: Any = _UNSET, op: Any = _UNSET) -> Any:
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(op)))):
        if ml.ml_bool(ml.isa(op, 'chebfun2v')):
            f = diskfunv()
        else:
            f = diskfun()
    if ml.ml_bool(ml.isa(op, 'chebfun2')):
        f1 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 1)
        f2 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 2)
        rangef = ml.ml_dispatch('minandmax2est', f)
        tol = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(100, chebfun2eps()), ml.max(ml.ml_dispatch('vscale', f), ml.ml_dispatch('vscale', op))), ml.norm(ml.ml_getfield(f1, 'domain'), ml.inf))
        if ml.ml_bool(ml.ml_not(isSubset(rangef, ml.ml_getfield(op, 'domain'), tol))):
            ml.error('CHEBFUN:DISKFUNV:COMPOSE:DomainMismatch2', 'OP(F) is not defined, since image(F) is not contained in domain(OP).')
        f = diskfun((lambda f1=f1, f2=f2, op=op: ml.ml_anon((lambda x, y: ml.ml_get(op, ml.feval(f1, x, y), ml.feval(f2, x, y))), '@(x,y)op(feval(f1,x,y),feval(f2,x,y))'))())
    elif ml.ml_bool(ml.isa(op, 'chebfun2v')):
        if ml.ml_bool(ml.ml_ne(ml.ml_getfield(op, 'nComponents'), 2)):
            ml.error('CHEBFUN:DISKFUNV:compose:nComponents', 'CHEBFUN2V(DISKFUNV) is defined for CHEBFUN2V objects with 2 components.')
        op1 = ml.ml_get(op, 1)
        op2 = ml.ml_get(op, 2)
        f1 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 1)
        f2 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 2)
        rangef = ml.ml_dispatch('minandmax2est', f)
        tol = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(100, chebfun2eps()), ml.max(ml.ml_dispatch('vscale', f), ml.ml_dispatch('vscale', op))), ml.norm(ml.ml_getfield(f1, 'domain'), ml.inf))
        if ml.ml_bool(ml.ml_not(isSubset(rangef, ml.ml_getfield(op1, 'domain'), tol))):
            ml.error('CHEBFUN:DISKFUNV:COMPOSE:DomainMismatch2v', 'OP(F) is not defined, since image(F) is not contained in domain(OP).')
        f = diskfunv((lambda f1=f1, f2=f2, op1=op1: ml.ml_anon((lambda x, y: ml.ml_get(op1, ml.feval(f1, x, y), ml.feval(f2, x, y))), '@(x,y)op1(feval(f1,x,y),feval(f2,x,y))'))(), (lambda f1=f1, f2=f2, op2=op2: ml.ml_anon((lambda x, y: ml.ml_get(op2, ml.feval(f1, x, y), ml.feval(f2, x, y))), '@(x,y)op2(feval(f1,x,y),feval(f2,x,y))'))())
    else:
        ml.error('CHEBFUN:DISKFUNV:COMPOSE:OP', 'Can compose a DISKFUNV with a CHEBFUN2 or CHEBFUN2V.')
    return f
