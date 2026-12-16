"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/mean.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mean(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, g) if _a is not _UNSET])
    h = ml.ml_empty()
    if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            g = 2
        if ml.ml_bool((ml.ml_bool(ml.isscalar(g)) and ml.ml_bool((ml.ml_bool(ml.ml_eq(g, 1)) or ml.ml_bool(ml.ml_eq(g, 2)))))):
            h = ml.ml_transpose(ml.mean(ml.ml_transpose(f), ml.ml_sub(3, g)))
        else:
            h = ml.ml_transpose(ml.mean(ml.ml_transpose(f), ml.ml_transpose(g)))
    else:
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            dom = domain(f)
            infEnds = ml.isinf(ml.ml_get(dom, ml.ml_horzcat(1, ml.ml_end(dom, 0, 1))))
            if ml.ml_bool(ml.ml_not(ml.any(infEnds))):
                h = ml.ml_mrdivide(ml.sum(f), ml.diff(ml.ml_get(dom, ml.ml_horzcat(1, ml.ml_end(dom, 0, 1)))))
            elif ml.ml_bool(ml.all(ml.ml_eq(infEnds, ml.ml_horzcat(1, 0)))):
                h = ml.ml_get(ml.ml_getfield(f, 'pointValues', False), 1)
            elif ml.ml_bool(ml.all(ml.ml_eq(infEnds, ml.ml_horzcat(0, 1)))):
                h = ml.ml_get(ml.ml_getfield(f, 'pointValues', False), ml.ml_end(ml.ml_getfield(f, 'pointValues', False), 0, 1))
            elif ml.ml_bool(ml.all(ml.ml_eq(infEnds, ml.ml_horzcat(1, 1)))):
                if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(ml.ml_getfield(f, 'pointValues', False), 1), ml.ml_get(ml.ml_getfield(f, 'pointValues', False), ml.ml_end(ml.ml_getfield(f, 'pointValues', False), 0, 1)))), ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))):
                    h = ml.ml_get(ml.ml_getfield(f, 'pointValues', False), 1)
                else:
                    h = ml.NaN
        else:
            if ml.ml_bool((ml.ml_bool(ml.isscalar(g)) and ml.ml_bool(ml.ml_eq(g, 2)))):
                h = ml.ml_mrdivide(ml.sum(f, 2), ml.size(f, 2))
            elif ml.ml_bool((ml.ml_bool(ml.isscalar(g)) and ml.ml_bool(ml.ml_eq(g, 1)))):
                h = ml.mean(f)
            else:
                h = ml.ml_mtimes(0.5, ml.ml_add(f, g))
    return h
