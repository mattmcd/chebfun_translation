"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/power.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3t = LazySymbol('chebfun_nd.translated.chebfun3t._class', 'chebfun3t')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def power(f: Any = _UNSET, n: Any = _UNSET) -> Any:
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(n)))):
        f = chebfun3t()
    elif ml.ml_bool(ml.isa(f, 'double')):
        op = (lambda f=f, n=n: ml.ml_anon((lambda x, y, z: ml.ml_power(f, ml.feval(n, x, y, z))), '@(x,y,z)f.^(feval(n,x,y,z))'))()
        f = chebfun3t(op, ml.ml_getfield(n, 'domain'))
    elif ml.ml_bool(ml.isa(n, 'double')):
        op = (lambda f=f, n=n: ml.ml_anon((lambda x, y, z: ml.ml_power(ml.feval(f, x, y, z), n)), '@(x,y,z)feval(f,x,y,z).^n'))()
        f = chebfun3t(op, ml.ml_getfield(f, 'domain'))
    else:
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', f, n))):
            ml.error('CHEBFUN:CHEBFUN3T:power:domain', 'Domains must be the same')
        op = (lambda f=f, n=n: ml.ml_anon((lambda x, y, z: ml.ml_power(ml.feval(f, x, y, z), ml.feval(n, x, y, z))), '@(x,y,z)feval(f,x,y,z).^(feval(n,x,y,z))'))()
        f = chebfun3t(op, ml.ml_getfield(f, 'domain'))
    return f
