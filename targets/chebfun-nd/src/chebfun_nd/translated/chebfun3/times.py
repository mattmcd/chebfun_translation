"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def times(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if g is not _UNSET:
        g = ml.ml_copy(g)
    h = ml.ml_empty()
    if ml.ml_bool(ml.isa(f, 'chebfun3')):
        if ml.ml_bool(ml.isa(g, 'double')):
            h = ml.ml_mtimes(f, g)
        elif ml.ml_bool(ml.isa(g, 'chebfun3')):
            bool = ml.ml_dispatch('domainCheck', f, g)
            if ml.ml_bool(bool):
                h = chebfun3((lambda f=f, g=g: ml.ml_anon((lambda x, y, z: ml.ml_times(ml.feval(f, x, y, z), ml.feval(g, x, y, z))), '@(x,y,z)feval(f,x,y,z).*feval(g,x,y,z)'))(), ml.ml_getfield(f, 'domain'))
            else:
                ml.error('CHEBFUN:CHEBFUN3:times:domain', 'Inconsistent domains')
        elif ml.ml_bool(ml.isa(g, 'chebfun3v')):
            nG = ml.ml_getfield(g, 'nComponents')
            h = g
            gc = ml.ml_getfield(g, 'components')
            for jj in ml.ml_iter(ml.ml_colon(1, nG)):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(h, 'components'), ml.ml_times(f, ml.ml_cell_get(gc, jj)), jj)
                h = ml.ml_setfield(h, 'components', _nested_tmp)
        else:
            ml.error('CHEBFUN:CHEBFUN3:times:unknown', ml.ml_horzcat("Undefined function 'mtimes' for input arguments of type %s ", 'and %s.'), ml.class_(f), ml.class_(g))
    else:
        h = ml.ml_times(g, f)
    return h
