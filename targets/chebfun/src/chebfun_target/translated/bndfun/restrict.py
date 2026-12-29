"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/restrict.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def restrict(f: Any = _UNSET, s: Any = _UNSET) -> Any:
    if s is not _UNSET:
        s = ml.ml_copy(s)
    g = ml.ml_empty()
    gTemp = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = f
        return g
    hs = ml.ml_mtimes(ml.diff(ml.ml_getfield(f, 'domain')), ml.eps)
    if ml.ml_bool(ml.ml_lt(ml.ml_get(s, 1), ml.ml_get(ml.ml_getfield(f, 'domain', False), 1))):
        if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(s, 1), ml.ml_get(ml.ml_getfield(f, 'domain', False), 1))), hs)):
            s = ml.ml_set_cow(s, ml.ml_get(ml.ml_getfield(f, 'domain', False), 1), 1)
        else:
            ml.error('CHEBFUN:BNDFUN:restrict:badInterval', 'Not a valid interval.')
    if ml.ml_bool(ml.ml_gt(ml.ml_get(s, ml.ml_end(s, 0, 1)), ml.ml_get(ml.ml_getfield(f, 'domain', False), 2))):
        if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(s, ml.ml_end(s, 0, 1)), ml.ml_get(ml.ml_getfield(f, 'domain', False), 2))), hs)):
            s = ml.ml_set_cow(s, ml.ml_get(ml.ml_getfield(f, 'domain', False), 2), ml.ml_end(s, 0, 1))
        else:
            ml.error('CHEBFUN:BNDFUN:restrict:badInterval', 'Not a valid interval.')
    if ml.ml_bool(ml.any(ml.ml_le(ml.diff(s), 0))):
        ml.error('CHEBFUN:BNDFUN:restrict:badInterval', 'Not a valid interval.')
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(s), 2)) and ml.ml_bool(ml.all(ml.ml_eq(s, ml.ml_getfield(f, 'domain')))))):
        g = f
        return g
    t = ml.ml_get(ml.ml_getfield(ml.ml_getfield(f, 'mapping'), 'Inv', False), s)
    restrictedOnefuns = ml.ml_dispatch('restrict', ml.ml_getfield(f, 'onefun'), t)
    if ml.ml_bool(ml.ml_eq(ml.length(s), 2)):
        g = bndfun()
        g = ml.ml_setfield(g, 'onefun', restrictedOnefuns)
        g = ml.ml_setfield(g, 'domain', s)
        g = ml.ml_setfield(g, 'mapping', bndfun.createMap(s))
    else:
        g = ml.cell(1, ml.ml_sub(ml.numel(s), 1))
        emptyBndfun = bndfun()
        for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.numel(s), 1))):
            gTemp = emptyBndfun
            gTemp = ml.ml_setfield(gTemp, 'onefun', ml.ml_cell_get(restrictedOnefuns, k))
            gTemp = ml.ml_setfield(gTemp, 'domain', ml.ml_get(s, ml.ml_colon(k, ml.ml_add(k, 1))))
            gTemp = ml.ml_setfield(gTemp, 'mapping', bndfun.createMap(ml.ml_get(s, ml.ml_colon(k, ml.ml_add(k, 1)))))
            g = ml.ml_cell_set(g, gTemp, k)
    return g
