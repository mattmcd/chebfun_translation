"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3t = LazySymbol('chebfun_nd.translated.chebfun3t._class', 'chebfun3t')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def times(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool(ml.isa(f, 'chebfun3t')):
        if ml.ml_bool(ml.isa(g, 'double')):
            h = ml.ml_mtimes(f, g)
        elif ml.ml_bool(ml.isa(g, 'chebfun3t')):
            sameDom = ml.ml_dispatch('domainCheck', f, g)
            if ml.ml_bool(sameDom):
                h = chebfun3t((lambda f=f, g=g: ml.ml_anon((lambda x, y, z: ml.ml_times(ml.feval(f, x, y, z), ml.feval(g, x, y, z))), '@(x,y,z)feval(f,x,y,z).*feval(g,x,y,z)'))(), ml.ml_getfield(f, 'domain'))
            else:
                ml.error('CHEBFUN:CHEBFUN3T:times:domain', 'Inconsistent domains')
        else:
            ml.error('CHEBFUN:CHEBFUN3T:times:unknown', ml.ml_horzcat("Undefined function 'times' for input arguments of type %s ", 'and %s.'), ml.class_(f), ml.class_(g))
    else:
        h = ml.ml_times(g, f)
    return h
