"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/permute.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def permute(f: Any = _UNSET, dims: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    g = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = chebfun3()
        return g
    g = f
    dom = ml.ml_getfield(f, 'domain')
    if ml.ml_bool(ml.ml_eq(dims, ml.ml_horzcat(1, 2, 3))):
        return g
    elif ml.ml_bool(ml.ml_eq(dims, ml.ml_horzcat(1, 3, 2))):
        temp = ml.ml_getfield(g, 'rows')
        g = ml.ml_setfield(g, 'rows', ml.ml_getfield(g, 'tubes'))
        g = ml.ml_setfield(g, 'tubes', temp)
        g = ml.ml_setfield(g, 'core', ml.permute(ml.ml_getfield(g, 'core'), dims))
        g = ml.ml_setfield(g, 'domain', ml.ml_get(dom, ml.ml_horzcat(1, 2, 5, 6, 3, 4)))
    elif ml.ml_bool(ml.ml_eq(dims, ml.ml_horzcat(2, 1, 3))):
        temp = ml.ml_getfield(g, 'cols')
        g = ml.ml_setfield(g, 'cols', ml.ml_getfield(g, 'rows'))
        g = ml.ml_setfield(g, 'rows', temp)
        g = ml.ml_setfield(g, 'core', ml.permute(ml.ml_getfield(g, 'core'), dims))
        g = ml.ml_setfield(g, 'domain', ml.ml_get(dom, ml.ml_horzcat(3, 4, 1, 2, 5, 6)))
    elif ml.ml_bool(ml.ml_eq(dims, ml.ml_horzcat(2, 3, 1))):
        temp = ml.ml_getfield(g, 'cols')
        g = ml.ml_setfield(g, 'cols', ml.ml_getfield(g, 'rows'))
        g = ml.ml_setfield(g, 'rows', ml.ml_getfield(g, 'tubes'))
        g = ml.ml_setfield(g, 'tubes', temp)
        g = ml.ml_setfield(g, 'core', ml.permute(ml.ml_getfield(g, 'core'), dims))
        g = ml.ml_setfield(g, 'domain', ml.ml_get(dom, ml.ml_horzcat(3, 4, 5, 6, 1, 2)))
    elif ml.ml_bool(ml.ml_eq(dims, ml.ml_horzcat(3, 1, 2))):
        temp = ml.ml_getfield(g, 'rows')
        g = ml.ml_setfield(g, 'rows', ml.ml_getfield(g, 'cols'))
        g = ml.ml_setfield(g, 'cols', ml.ml_getfield(g, 'tubes'))
        g = ml.ml_setfield(g, 'tubes', temp)
        g = ml.ml_setfield(g, 'core', ml.permute(ml.ml_getfield(g, 'core'), dims))
        g = ml.ml_setfield(g, 'domain', ml.ml_get(dom, ml.ml_horzcat(5, 6, 1, 2, 3, 4)))
    elif ml.ml_bool(ml.ml_eq(dims, ml.ml_horzcat(3, 2, 1))):
        temp = ml.ml_getfield(g, 'cols')
        g = ml.ml_setfield(g, 'cols', ml.ml_getfield(g, 'tubes'))
        g = ml.ml_setfield(g, 'tubes', temp)
        g = ml.ml_setfield(g, 'core', ml.permute(ml.ml_getfield(g, 'core'), dims))
        g = ml.ml_setfield(g, 'domain', ml.ml_get(dom, ml.ml_horzcat(5, 6, 3, 4, 1, 2)))
    return g
