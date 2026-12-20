"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/newDomain.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def newDomain(g: Any = _UNSET, newDom: Any = _UNSET) -> Any:
    if g is not _UNSET:
        g = ml.ml_copy(g)
    oldDom = ml.ml_getfield(g, 'domain')
    if ml.ml_bool(ml.ml_eq(ml.numel(newDom), ml.numel(oldDom))):
        pass
    elif ml.ml_bool(ml.ml_eq(ml.numel(newDom), 2)):
        c = ml.ml_get(oldDom, 1)
        d = ml.ml_get(oldDom, ml.ml_end(oldDom, 0, 1))
        a = ml.ml_get(newDom, 1)
        b = ml.ml_get(newDom, 2)
        newDom = ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_sub(b, a), ml.ml_sub(oldDom, c)), ml.ml_sub(d, c)), a)
    else:
        ml.error('CHEBFUN:CHEBFUN:newDomain:numints', 'Inconsistent domains.')
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(g, 'funs')))):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(g, 'funs'), ml.ml_dispatch('changeMap', ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), k), ml.ml_get(newDom, ml.ml_colon(k, ml.ml_add(k, 1)))), k)
        g = ml.ml_setfield(g, 'funs', _nested_tmp)
    g = ml.ml_setfield(g, 'domain', newDom)
    return g
