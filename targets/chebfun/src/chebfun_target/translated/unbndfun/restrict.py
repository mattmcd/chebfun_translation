"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@unbndfun/restrict.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
classicfun = LazySymbol('chebfun_target.translated.classicfun._class', 'classicfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def restrict(f: Any = _UNSET, s: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    data = ml.ml_empty()
    exps = ml.ml_empty()
    pref = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = f
        return g
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.ml_get(s, 1), ml.ml_get(ml.ml_getfield(f, 'domain', False), 1))) or ml.ml_bool(ml.ml_gt(ml.ml_get(s, ml.ml_end(s, 0, 1)), ml.ml_get(ml.ml_getfield(f, 'domain', False), 2))))) or ml.ml_bool(ml.any(ml.ml_le(ml.diff(s), 0))))):
        ml.error('CHEBFUN:UNBNDFUN:restrict:badInterval', 'Not a valid interval.')
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(s), 2)) and ml.ml_bool(ml.all(ml.ml_eq(s, ml.ml_getfield(f, 'domain')))))):
        g = f
        return g
    numSubDom = ml.ml_sub(ml.numel(s), 1)
    g = ml.cell(1, numSubDom)
    exps = ml.ml_empty()
    if ml.ml_bool(ml.ml_dispatch('issing', f)):
        exps = ml.get(f, 'exponents')
        if ml.ml_bool(ml.any(exps)):
            interiorExps = ml.zeros(1, ml.ml_sub(numSubDom, 1))
            exps = ml.ml_horzcat(ml.ml_get(exps, 1), interiorExps, ml.ml_get(exps, 2))
            if ml.ml_bool(ml.ml_eq(ml.ml_get(s, 1), ml.ml_neg(ml.Inf))):
                exps = ml.ml_set_cow(exps, ml.ml_neg(ml.ml_get(exps, 1)), 1)
            elif ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(f, 'domain', False), 1), ml.ml_neg(ml.Inf))):
                exps = ml.ml_set_cow(exps, 0, 1)
            if ml.ml_bool(ml.ml_eq(ml.ml_get(s, ml.ml_end(s, 0, 1)), ml.Inf)):
                exps = ml.ml_set_cow(exps, ml.ml_neg(ml.ml_get(exps, ml.ml_end(exps, 0, 1))), ml.ml_end(exps, 0, 1))
            elif ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)), ml.Inf)):
                exps = ml.ml_set_cow(exps, 0, ml.ml_end(exps, 0, 1))
    vscale = ml.get(f, 'vscale')
    for k in ml.ml_iter(ml.ml_colon(1, numSubDom)):
        pref = chebfunpref()
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(exps))) and ml.ml_bool(ml.any(ml.ml_get(exps, ml.ml_colon(k, ml.ml_add(k, 1))))))):
            data = ml.ml_setfield(data, 'exponents', ml.ml_get(exps, ml.ml_colon(k, ml.ml_add(k, 1))))
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(k, 1)) or ml.ml_bool(ml.ml_eq(k, numSubDom)))):
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'extrapolate', 1)
                pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
        else:
            data = ml.ml_setfield(data, 'exponents', ml.ml_empty())
        data = ml.ml_setfield(data, 'domain', ml.ml_get(s, ml.ml_colon(k, ml.ml_add(k, 1))))
        data = ml.ml_setfield(data, 'vscale', vscale)
        g = ml.ml_cell_set(g, classicfun.constructor((lambda f=f: (lambda x: ml.feval(f, x)))(), data, pref), k)
    if ml.ml_bool(ml.ml_eq(numSubDom, 1)):
        g = ml.ml_cell_get(g, 1)
    return g
