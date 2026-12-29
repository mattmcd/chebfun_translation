"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mtimes(N: Any = _UNSET, u: Any = _UNSET) -> Any:
    if N is not _UNSET:
        N = ml.ml_copy(N)
    if ml.ml_bool(ml.isa(u, 'chebfun2')):
        op = ml.ml_getfield(N, 'op')
        if ml.ml_bool(ml.ml_eq(ml.nargin(op), 1)):
            N = ml.ml_get(op, u)
        elif ml.ml_bool(ml.ml_eq(ml.nargin(op), 3)):
            x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_getfield(N, 'domain'))
            y = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'), ml.ml_getfield(N, 'domain'))
            N = ml.ml_get(op, x, y, u)
        else:
            ml.error('CHEBFUN:CHEBOP2:mtimes:oparguments', 'Unknown number of arguments to differential operator.')
    elif ml.ml_bool((ml.ml_bool(ml.isa(N, 'chebop2')) and ml.ml_bool(ml.isa(u, 'double')))):
        N = ml.ml_setfield(N, 'coeffs', ml.ml_mtimes(u, ml.ml_getfield(N, 'coeffs')))
        op = ml.ml_getfield(N, 'op')
        N = ml.ml_setfield(N, 'op', (lambda op=op, u=u: ml.ml_anon((lambda v: ml.ml_mtimes(u, ml.ml_get(op, v))), '@(v)u*op(v)'))())
    elif ml.ml_bool((ml.ml_bool(ml.isa(u, 'chebop2')) and ml.ml_bool(ml.isa(N, 'double')))):
        N = ml.ml_mtimes(u, N)
    else:
        ml.error('CHEBFUN:CHEBOP2:mtimes:badInput', 'Can only times a CHEBOP2 by a double or forward apply to a CHEBFUN2.')
    return N
