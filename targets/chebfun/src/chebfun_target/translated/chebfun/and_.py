"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/and.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def and_(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    h = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        h = chebfun()
        return h
    if ml.ml_bool(ml.ml_not(ml.isequal(ml.size(f), ml.size(g)))):
        ml.error('CHEBFUN:CHEBFUN:and:dims', 'Dimensions of f and g must agree.')
    elif ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', f, g))):
        ml.error('CHEBFUN:CHEBFUN:and:doms', 'Domains of f and g must agree.')
    f = ml.ml_dispatch('addBreaksAtRoots', f)
    g = ml.ml_dispatch('addBreaksAtRoots', g)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'overlap', f, g)
    f = _out_0
    g = _out_1
    h = f
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(h, 'funs')), 1)):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(h, 'funs'), ml.ml_and(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), k)), k)
        h = ml.ml_setfield(h, 'funs', _nested_tmp)
    h = ml.ml_setfield(h, 'pointValues', ml.ml_and(ml.ml_getfield(f, 'pointValues'), ml.ml_getfield(g, 'pointValues')))
    h = ml.ml_dispatch('merge', h)
    return h
