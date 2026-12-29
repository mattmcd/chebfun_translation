"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/compose.m via matlab-backends (NumPy)."""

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

def compose(f: Any = _UNSET, op: Any = _UNSET) -> Any:
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(op)))):
        if ml.ml_bool(ml.isa(op, 'chebfun3v')):
            f = spherefunv()
        else:
            f = spherefun()
    if ml.ml_bool(ml.isa(op, 'chebfun3')):
        f1 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 1)
        f2 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 2)
        f3 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 3)
        rangef = ml.ml_dispatch('minandmax2est', f)
        tol = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(100, chebfun2eps()), ml.max(ml.ml_dispatch('vscale', f), ml.ml_dispatch('vscale', op))), ml.norm(ml.ml_getfield(f1, 'domain'), ml.inf))
        if ml.ml_bool(ml.ml_not(isSubset(rangef, ml.ml_getfield(op, 'domain'), tol))):
            ml.error('CHEBFUN:SPHEREFUNV:COMPOSE:DomainMismatch3', 'OP(F) is not defined, since image(F) is not contained in domain(OP).')
        f = spherefun((lambda f1=f1, f2=f2, f3=f3, op=op: ml.ml_anon((lambda x, y, z: ml.ml_get(op, ml.feval(f1, x, y, z), ml.feval(f2, x, y, z), ml.feval(f3, x, y, z))), '@(x,y,z)op(feval(f1,x,y,z),feval(f2,x,y,z),feval(f3,x,y,z))'))())
    elif ml.ml_bool(ml.isa(op, 'chebfun3v')):
        if ml.ml_bool(ml.ml_ne(ml.ml_getfield(op, 'nComponents'), 3)):
            ml.error('CHEBFUN:SPHEREFUNV:compose:nComponents', 'CHEBFUN3V(SPHEREFUNV) is defined for CHEBFUN3V objects with 3 components.')
        op1 = ml.ml_get(op, 1)
        op2 = ml.ml_get(op, 2)
        op3 = ml.ml_get(op, 3)
        f1 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 1)
        f2 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 2)
        f3 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 3)
        rangef = ml.ml_dispatch('minandmax2est', f)
        tol = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(100, chebfun2eps()), ml.max(ml.ml_dispatch('vscale', f), ml.ml_dispatch('vscale', op))), ml.norm(ml.ml_getfield(f1, 'domain'), ml.inf))
        if ml.ml_bool(ml.ml_not(isSubset(rangef, ml.ml_getfield(op1, 'domain'), tol))):
            ml.error('CHEBFUN:SPHEREFUNV:COMPOSE:DomainMismatch3v', 'OP(F) is not defined, since image(F) is not contained in domain(OP).')
        f = spherefunv((lambda f1=f1, f2=f2, f3=f3, op1=op1: ml.ml_anon((lambda x, y, z: ml.ml_get(op1, ml.feval(f1, x, y, z), ml.feval(f2, x, y, z), ml.feval(f3, x, y, z))), '@(x,y,z)op1(feval(f1,x,y,z),feval(f2,x,y,z),feval(f3,x,y,z))'))(), (lambda f1=f1, f2=f2, f3=f3, op2=op2: ml.ml_anon((lambda x, y, z: ml.ml_get(op2, ml.feval(f1, x, y, z), ml.feval(f2, x, y, z), ml.feval(f3, x, y, z))), '@(x,y,z)op2(feval(f1,x,y,z),feval(f2,x,y,z),feval(f3,x,y,z))'))(), (lambda f1=f1, f2=f2, f3=f3, op3=op3: ml.ml_anon((lambda x, y, z: ml.ml_get(op3, ml.feval(f1, x, y, z), ml.feval(f2, x, y, z), ml.feval(f3, x, y, z))), '@(x,y,z)op3(feval(f1,x,y,z),feval(f2,x,y,z),feval(f3,x,y,z))'))())
    else:
        ml.error('CHEBFUN:SPHEREFUNV:COMPOSE:OP', 'Can compose a SPHEREFUNV with a CHEBFUN3 or CHEBFUN3V.')
    return f
