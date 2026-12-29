"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3t = LazySymbol('chebfun_nd.translated.chebfun3t._class', 'chebfun3t')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mtimes(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    h = ml.ml_empty()
    if ml.ml_bool(ml.isa(f, 'chebfun3t')):
        if ml.ml_bool(ml.isa(g, 'double')):
            if ml.ml_bool(ml.ml_eq(ml.numel(g), 1)):
                if ml.ml_bool(ml.ml_eq(g, 0)):
                    h = chebfun3t(ml.ml_anon((lambda x, y, z: 0), '@(x,y,z)0'), ml.ml_getfield(f, 'domain'))
                else:
                    h = f
                    h = ml.ml_setfield(h, 'coeffs', ml.ml_times(ml.ml_getfield(h, 'coeffs'), g))
                    h = ml.ml_setfield(h, 'vscale', ml.ml_times(ml.ml_getfield(h, 'vscale'), ml.abs(g)))
            else:
                ml.error('CHEBFUN:CHEBFUN3T:mtimes:size', 'Sizes are inconsistent.')
        else:
            ml.error('CHEBFUN:CHEBFUN3T:mtimes:unknown', ml.ml_horzcat("Undefined function 'mtimes' for input arguments of type %s ", 'and %s.'), ml.class_(f), ml.class_(g))
    elif ml.ml_bool((ml.ml_bool(ml.isa(f, 'double')) and ml.ml_bool(ml.isa(g, 'chebfun3t')))):
        h = ml.ml_transpose(ml.ml_mtimes(ml.ml_transpose(g), ml.ml_transpose(f)))
    else:
        ml.error('CHEBFUN:CHEBFUN3T:mtimes:size', 'Sizes are inconsistent.')
    return h
