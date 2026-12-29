"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/power.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
from ._private.singleSignTest import singleSignTest as _priv_singleSignTest

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def power(f: Any = _UNSET, n: Any = _UNSET) -> Any:
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(n)))):
        f = chebfun3()
    elif ml.ml_bool((ml.ml_bool(ml.isa(f, 'double')) and ml.ml_bool(ml.isscalar(f)))):
        op = (lambda f=f, n=n: ml.ml_anon((lambda x, y, z: ml.ml_power(f, ml.feval(n, x, y, z))), '@(x,y,z)f.^(feval(n,x,y,z))'))()
        f = chebfun3(op, ml.ml_getfield(n, 'domain'))
    elif ml.ml_bool((ml.ml_bool(ml.isa(n, 'double')) and ml.ml_bool(ml.isscalar(n)))):
        if ml.ml_bool(ml.ml_ne(ml.round(n), n)):
            if ml.ml_bool(ml.isreal(f)):
                ss = _priv_singleSignTest(f)
                if ml.ml_bool(ml.ml_not(ss)):
                    ml.error('CHEBFUN:CHEBFUN3:power:fractional', 'Sign change detected. Unable to represent the result.')
        op = (lambda f=f, n=n: ml.ml_anon((lambda x, y, z: ml.ml_power(ml.feval(f, x, y, z), n)), '@(x,y,z)feval(f,x,y,z).^n'))()
        f = chebfun3(op, ml.ml_getfield(f, 'domain'))
    elif ml.ml_bool((ml.ml_bool(ml.isa(f, 'chebfun3')) and ml.ml_bool(ml.isa(n, 'chebfun3')))):
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', f, n))):
            ml.error('CHEBFUN:CHEBFUN3:power:domain', 'Domains must be the same.')
        op = (lambda f=f, n=n: ml.ml_anon((lambda x, y, z: ml.ml_power(ml.feval(f, x, y, z), ml.feval(n, x, y, z))), '@(x,y,z)feval(f,x,y,z).^(feval(n,x,y,z))'))()
        f = chebfun3(op, ml.ml_getfield(f, 'domain'))
    else:
        ml.error('CHEBFUN:CHEBFUN3:power:inputs', 'Inputs must be either CHEBFUN3 objects or scalars.')
    return f
