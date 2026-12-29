"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/rdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3t = LazySymbol('chebfun_nd.translated.chebfun3t._class', 'chebfun3t')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rdivide(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        h = chebfun3t()
        return h
    if ml.ml_bool((ml.ml_bool(ml.isa(f, 'chebfun3t')) and ml.ml_bool(ml.isa(g, 'chebfun3t')))):
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', f, g))):
            ml.error('CHEBFUN:CHEBFUN3T:rdivide:domains', 'Domains inconsistent.')
        h = chebfun3t((lambda f=f, g=g: ml.ml_anon((lambda x, y, z: ml.ml_rdivide(ml.feval(f, x, y, z), ml.feval(g, x, y, z))), '@(x,y,z)feval(f,x,y,z)./feval(g,x,y,z)'))(), ml.ml_getfield(f, 'domain'))
    elif ml.ml_bool((ml.ml_bool(ml.isa(f, 'chebfun3t')) and ml.ml_bool(ml.isa(g, 'double')))):
        if ml.ml_bool(ml.ml_eq(g, 0)):
            ml.error('CHEBFUN:CHEBFUN3T:rdivide:divByZero', 'Division by zero or near zero.')
        h = ml.ml_times(f, ml.ml_mrdivide(1, g))
    elif ml.ml_bool((ml.ml_bool(ml.isa(f, 'double')) and ml.ml_bool(ml.isa(g, 'chebfun3t')))):
        h = chebfun3t((lambda f=f, g=g: ml.ml_anon((lambda x, y, z: ml.ml_rdivide(f, ml.feval(g, x, y, z))), '@(x,y,z)f./feval(g,x,y,z)'))(), ml.ml_getfield(g, 'domain'))
    else:
        ml.error('CHEBFUN:CHEBFUN3T:rdivide:badInputs', 'Unrecognised operation.')
    return h
