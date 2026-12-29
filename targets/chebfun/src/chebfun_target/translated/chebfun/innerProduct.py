"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/innerProduct.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def innerProduct(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isnumeric(f)):
        f = chebfun(f, domain(g))
    elif ml.ml_bool(ml.isnumeric(g)):
        g = chebfun(g, domain(f))
    if ml.ml_bool((ml.ml_bool(ml.any(ml.isinf(domain(f)))) or ml.ml_bool(ml.any(ml.isinf(domain(g)))))):
        f = ml.ml_dispatch('cheb2quasi', f)
        g = ml.ml_dispatch('cheb2quasi', g)
    numColsF = ml.ml_dispatch('numColumns', f)
    numColsG = ml.ml_dispatch('numColumns', g)
    out = ml.zeros(numColsF, numColsG)
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(f), 1)) and ml.ml_bool(ml.ml_eq(ml.numel(g), 1)))):
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_dispatch('isPeriodicTech', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1)))) and ml.ml_bool(ml.ml_dispatch('isPeriodicTech', ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), 1))))):
            g = chebfun(g, ml.ml_getfield(g, 'domain'), 'tech', ml.get(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 'tech'))
        elif ml.ml_bool((ml.ml_bool(ml.ml_dispatch('isPeriodicTech', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1))) and ml.ml_bool(ml.ml_not(ml.ml_dispatch('isPeriodicTech', ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), 1)))))):
            f = chebfun(f, ml.ml_getfield(f, 'domain'), 'tech', ml.get(ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), 1), 'tech'))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'overlap', f, g)
        f = _out_0
        g = _out_1
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
            out = ml.ml_add(out, ml.ml_dispatch('innerProduct', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), k)))
    else:
        f = ml.mat2cell(f)
        g = ml.mat2cell(g)
        for j in ml.ml_iter(ml.ml_colon(1, numColsF)):
            for k in ml.ml_iter(ml.ml_colon(1, numColsG)):
                out = ml.ml_set_cow(out, ml.ml_dispatch('innerProduct', ml.ml_cell_get(f, j), ml.ml_cell_get(g, k)), j, k)
    return out
