"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfun3eps = LazySymbol('chebfun_nd.translated.chebfun3eps', 'chebfun3eps')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
isSubset = LazySymbol('chebfun_target.translated.isSubset', 'isSubset')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def compose(f: Any = _UNSET, op: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f, op) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    pref = ml.ml_empty()
    if ml.ml_bool(ml.isa(op, 'chebfun')):
        if ml.ml_bool(ml.ml_not(ml.isreal(f))):
            ml.error('CHEBFUN:CHEBFUN3:COMPOSE:Complex', 'Composition of a CHEBFUN and a complex CHEBFUN3 is not defined.')
        if ml.ml_bool(ml.ml_gt(ml.length(ml.ml_getfield(op, 'domain')), 2)):
            ml.warning('CHEBFUN:CHEBFUN3:compose:pieces', ml.ml_horzcat('The composition of a CHEBFUN with several pieces and a CHEBFUN3\\n', 'might be inaccurate.'))
        vals = ml.ml_dispatch('minandmax3est', f)
        tol = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(100, chebfun3eps()), ml.max(ml.ml_dispatch('vscale', f), ml.ml_dispatch('vscale', op))), ml.norm(ml.ml_getfield(f, 'domain'), ml.inf))
        if ml.ml_bool(ml.ml_not(isSubset(vals, ml.ml_getfield(op, 'domain'), tol))):
            ml.error('CHEBFUN:CHEBFUN3:COMPOSE:DomainMismatch', 'OP(F) is not defined, since image(F) is not contained in domain(OP).')
        nColumns = ml.size(op, 2)
        if ml.ml_bool(ml.ml_le(nColumns, 3)):
            pref = chebfunpref()
            if ml.ml_bool(ml.ml_dispatch('isPeriodicTech', f)):
                pref = ml.ml_setfield(pref, 'tech', ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(ml.ml_getfield(f, 'rows', False), ml.ML_COLON, 1), 'funs', False), 1), 'tech'))
            opcolumn = ml.ml_get(op, ml.ML_COLON, 1)
            F = chebfun3((lambda f=f, opcolumn=opcolumn: ml.ml_anon((lambda x, y, z: ml.ml_get(opcolumn, ml.feval(f, x, y, z))), '@(x,y,z)opcolumn(feval(f,x,y,z))'))(), ml.ml_getfield(f, 'domain'), pref)
            for jj in ml.ml_iter(ml.ml_colon(2, nColumns)):
                opcolumn = ml.ml_get(op, ml.ML_COLON, jj)
                F = ml.ml_vertcat(F, chebfun3((lambda f=f, opcolumn=opcolumn: ml.ml_anon((lambda x, y, z: ml.ml_get(opcolumn, ml.feval(f, x, y, z))), '@(x,y,z)opcolumn(feval(f,x,y,z))'))(), ml.ml_getfield(f, 'domain'), pref))
            f = F
        else:
            ml.error('CHEBFUN:CHEBFUN3:COMPOSE:Columns', 'The CHEBFUN object must have 1, 2, or 3 columns.')
    elif ml.ml_bool((ml.ml_bool(ml.isa(op, 'chebfun2')) or ml.ml_bool(ml.isa(op, 'chebfun2v')))):
        F = ml.ml_vertcat(ml.real(f), ml.imag(f))
        f = ml.compose(F, op)
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.ml_eq(ml.nargin(op), 1)))):
        pref = chebfunpref()
        if ml.ml_bool(ml.ml_dispatch('isPeriodicTech', f)):
            pref = ml.ml_setfield(pref, 'tech', ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(ml.ml_getfield(f, 'rows', False), ml.ML_COLON, 1), 'funs', False), 1), 'tech'))
        f = chebfun3((lambda f=f, op=op: ml.ml_anon((lambda x, y, z: ml.ml_get(op, ml.feval(f, x, y, z))), '@(x,y,z)op(feval(f,x,y,z))'))(), ml.ml_getfield(f, 'domain'), pref)
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 3)) and ml.ml_bool(ml.ml_eq(ml.nargin(op), 2)))):
        g = ml.ml_cell_get(varargin, 1)
        if ml.ml_bool(ml.isa(g, 'double')):
            g = chebfun3(g, ml.ml_getfield(f, 'domain'))
        if ml.ml_bool(ml.isa(f, 'double')):
            f = chebfun3(f, ml.ml_getfield(g, 'domain'))
        f = chebfun3((lambda f=f, g=g, op=op: ml.ml_anon((lambda x, y, z: ml.ml_get(op, ml.feval(f, x, y, z), ml.feval(g, x, y, z))), '@(x,y,z)op(feval(f,x,y,z),feval(g,x,y,z))'))(), ml.ml_getfield(f, 'domain'))
    else:
        ml.error('CHEBFUN:CHEBFUN3:COMPOSE:OP', 'NARGIN(OP) not correct.')
    return f
