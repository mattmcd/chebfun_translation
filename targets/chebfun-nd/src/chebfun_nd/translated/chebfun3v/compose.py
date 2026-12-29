"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfun3eps = LazySymbol('chebfun_nd.translated.chebfun3eps', 'chebfun3eps')
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
isSubset = LazySymbol('chebfun_target.translated.isSubset', 'isSubset')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def compose(f: Any = _UNSET, op: Any = _UNSET) -> Any:
    pref = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(op)))):
        if ml.ml_bool((ml.ml_bool(ml.isa(op, 'chebfun2v')) or ml.ml_bool(ml.isa(op, 'chebfun3v')))):
            f = chebfun3v()
        else:
            f = chebfun3()
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.ml_getfield(f, 'nComponents'), 1)) and ml.ml_bool((ml.ml_bool(ml.isa(op, 'chebfun2')) or ml.ml_bool(ml.isa(op, 'chebfun2v')))))):
        F = ml.ml_vertcat(ml.real(f), ml.imag(f))
        f = ml.compose(F, op)
        return f
    if ml.ml_bool(ml.ml_not(ml.isreal(f))):
        ml.error('CHEBFUN:CHEBFUN3V:COMPOSE:Complex', 'The first CHEBFUN3V object must be real-valued.')
    if ml.ml_bool(ml.ml_eq(ml.ml_getfield(f, 'nComponents'), 1)):
        f = ml.compose(ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 1), op)
    elif ml.ml_bool(ml.ml_eq(ml.ml_getfield(f, 'nComponents'), 2)):
        if ml.ml_bool(ml.isa(op, 'chebfun2')):
            f1 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 1)
            f2 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 2)
            rangef = ml.ml_dispatch('minandmax3est', f)
            tol = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(100, chebfun3eps()), ml.max(ml.ml_dispatch('vscale', f), ml.ml_dispatch('vscale', op))), ml.norm(ml.ml_getfield(f1, 'domain'), ml.inf))
            if ml.ml_bool(ml.ml_not(isSubset(rangef, ml.ml_getfield(op, 'domain'), tol))):
                ml.error('CHEBFUN:CHEBFUN3V:COMPOSE:DomainMismatch2', 'OP(F) is not defined, since image(F) is not contained in domain(OP).')
            pref = chebfunpref()
            if ml.ml_bool(ml.ml_dispatch('isPeriodicTech', f)):
                pref = ml.ml_setfield(pref, 'tech', ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(ml.ml_getfield(f1, 'rows', False), ml.ML_COLON, 1), 'funs', False), 1), 'tech'))
            f = chebfun3((lambda f1=f1, f2=f2, op=op: ml.ml_anon((lambda x, y, z: ml.ml_get(op, ml.feval(f1, x, y, z), ml.feval(f2, x, y, z))), '@(x,y,z)op(feval(f1,x,y,z),feval(f2,x,y,z))'))(), ml.ml_getfield(f1, 'domain'), pref)
        elif ml.ml_bool(ml.isa(op, 'chebfun2v')):
            F = ml.compose(f, ml.ml_get(op, 1))
            for jj in ml.ml_iter(ml.ml_colon(2, ml.ml_getfield(op, 'nComponents'))):
                F = ml.ml_vertcat(F, ml.compose(f, ml.ml_get(op, jj)))
            f = F
        else:
            ml.error('CHEBFUN:CHEBFUN3V:COMPOSE:OP2', 'Can compose only with a CHEBFUN2 or CHEBFUN2V, since F has 2 components.')
    elif ml.ml_bool(ml.ml_eq(ml.ml_getfield(f, 'nComponents'), 3)):
        if ml.ml_bool(ml.isa(op, 'chebfun3')):
            f1 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 1)
            f2 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 2)
            f3 = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 3)
            rangef = ml.ml_dispatch('minandmax3est', f)
            tol = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(100, chebfun3eps()), ml.max(ml.ml_dispatch('vscale', f), ml.ml_dispatch('vscale', op))), ml.norm(ml.ml_getfield(f1, 'domain'), ml.inf))
            if ml.ml_bool(ml.ml_not(isSubset(rangef, ml.ml_getfield(op, 'domain'), tol))):
                ml.error('CHEBFUN:CHEBFUN3V:COMPOSE:DomainMismatch3', 'OP(F) is not defined, since image(F) is not contained in domain(OP).')
            pref = chebfunpref()
            if ml.ml_bool(ml.ml_dispatch('isPeriodicTech', f)):
                pref = ml.ml_setfield(pref, 'tech', ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(ml.ml_getfield(f1, 'rows', False), ml.ML_COLON, 1), 'funs', False), 1), 'tech'))
            f = chebfun3((lambda f1=f1, f2=f2, f3=f3, op=op: ml.ml_anon((lambda x, y, z: ml.ml_get(op, ml.feval(f1, x, y, z), ml.feval(f2, x, y, z), ml.feval(f3, x, y, z))), '@(x,y,z)op(feval(f1,x,y,z),feval(f2,x,y,z),feval(f3,x,y,z))'))(), ml.ml_getfield(f1, 'domain'), pref)
        elif ml.ml_bool(ml.isa(op, 'chebfun3v')):
            F = ml.compose(f, ml.ml_cell_get(ml.ml_getfield(op, 'components', False), 1))
            for jj in ml.ml_iter(ml.ml_colon(2, ml.ml_getfield(op, 'nComponents'))):
                F = ml.ml_vertcat(F, ml.compose(f, ml.ml_cell_get(ml.ml_getfield(op, 'components', False), jj)))
            f = F
        else:
            ml.error('CHEBFUN:CHEBFUN3V:COMPOSE:OP3', 'Can compose only with a CHEBFUN3 or CHEBFUN3V, since F has 3 components.')
    return f
