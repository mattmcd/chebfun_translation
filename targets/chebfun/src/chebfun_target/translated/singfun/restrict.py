"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/restrict.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')
smoothfun = LazySymbol('chebfun_target.translated.smoothfun._class', 'smoothfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def restrict(f: Any = _UNSET, s: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    data = ml.ml_empty()
    gtmp = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        return g
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.ml_get(s, 1), ml.ml_neg(1))) or ml.ml_bool(ml.ml_gt(ml.ml_get(s, ml.ml_end(s, 0, 1)), 1)))) or ml.ml_bool(ml.any(ml.ml_le(ml.diff(s), 0))))):
        ml.error('CHEBFUN:SINGFUN:restrict:badInterval', 'Not a valid interval.')
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(s), 2)) and ml.ml_bool(ml.all(ml.ml_eq(s, ml.ml_horzcat(ml.ml_neg(1), 1)))))):
        return g
    numInts = ml.ml_sub(ml.numel(s), 1)
    g = ml.cell(1, numInts)
    for j in ml.ml_iter(ml.ml_colon(1, numInts)):
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.ml_get(s, j), ml.ml_neg(1))) and ml.ml_bool(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 1)))):
            gtmp = singfun()
            gtmp = ml.ml_setfield(gtmp, 'exponents', ml.ml_horzcat(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 1), 0))
            if ml.ml_bool(ml.ml_not(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2))):
                gtmp = ml.ml_setfield(gtmp, 'smoothPart', ml.ml_mtimes(ml.ml_mpower(ml.ml_mrdivide(ml.ml_add(1, ml.ml_get(s, 2)), 2), ml.ml_get(ml.ml_getfield(f, 'exponents', False), 1)), ml.ml_dispatch('restrict', ml.ml_getfield(f, 'smoothPart'), ml.ml_get(s, ml.ml_colon(1, 2)))))
            else:
                gtmp = ml.ml_setfield(gtmp, 'smoothPart', ml.ml_times(ml.ml_mtimes(ml.ml_mpower(ml.ml_mrdivide(ml.ml_add(1, ml.ml_get(s, 2)), 2), ml.ml_get(ml.ml_getfield(f, 'exponents', False), 1)), ml.ml_dispatch('restrict', ml.ml_getfield(f, 'smoothPart'), ml.ml_get(s, ml.ml_colon(1, 2)))), smoothfun.constructor((lambda f=f, s=s: (lambda x: ml.ml_power(ml.ml_sub(ml.ml_sub(1, ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(s, 2), ml.ml_add(x, 1)), 2)), ml.ml_mrdivide(ml.ml_sub(x, 1), 2)), ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2))))())))
            g = ml.ml_cell_set(g, gtmp, 1)
            continue
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.ml_get(s, ml.ml_add(j, 1)), 1)) and ml.ml_bool(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2)))):
            gtmp = singfun()
            gtmp = ml.ml_setfield(gtmp, 'exponents', ml.ml_horzcat(0, ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2)))
            if ml.ml_bool(ml.ml_not(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 1))):
                gtmp = ml.ml_setfield(gtmp, 'smoothPart', ml.ml_mtimes(ml.ml_mpower(ml.ml_mrdivide(ml.ml_sub(1, ml.ml_get(s, ml.ml_sub(ml.ml_end(s, 0, 1), 1))), 2), ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2)), ml.ml_dispatch('restrict', ml.ml_getfield(f, 'smoothPart'), ml.ml_get(s, ml.ml_colon(ml.ml_sub(ml.ml_end(s, 0, 1), 1), ml.ml_end(s, 0, 1))))))
            else:
                gtmp = ml.ml_setfield(gtmp, 'smoothPart', ml.ml_times(ml.ml_mtimes(ml.ml_mpower(ml.ml_mrdivide(ml.ml_sub(1, ml.ml_get(s, ml.ml_sub(ml.ml_end(s, 0, 1), 1))), 2), ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2)), ml.ml_dispatch('restrict', ml.ml_getfield(f, 'smoothPart'), ml.ml_get(s, ml.ml_colon(ml.ml_sub(ml.ml_end(s, 0, 1), 1), ml.ml_end(s, 0, 1))))), smoothfun.constructor((lambda f=f, s=s: (lambda x: ml.ml_power(ml.ml_add(ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(s, ml.ml_sub(ml.ml_end(s, 0, 1), 1)), ml.ml_sub(1, x)), 2), ml.ml_mrdivide(ml.ml_add(x, 1), 2)), 1), ml.ml_get(ml.ml_getfield(f, 'exponents', False), 1))))())))
            g = ml.ml_cell_set(g, gtmp, ml.ml_end(g, 0, 1))
            continue
        op = (lambda f=f, j=j, s=s: (lambda x: ml.feval(f, ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(ml.ml_sub(1, x), ml.ml_get(s, j)), ml.ml_mtimes(ml.ml_add(1, x), ml.ml_get(s, ml.ml_add(j, 1)))), 2))))()
        data = ml.ml_setfield(data, 'vscale', ml.ml_empty())
        data = ml.ml_setfield(data, 'hscale', 1)
        gtmp = smoothfun.constructor(op, data)
        g = ml.ml_cell_set(g, gtmp, j)
    if ml.ml_bool(ml.ml_eq(numInts, 1)):
        g = ml.ml_cell_get(g, ml.ML_COLON)
    return g
