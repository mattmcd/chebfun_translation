"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/fracInt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fracInt(f: Any = _UNSET, mu: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_gt(ml.numel(domain(f)), 2)):
        ml.error('CHEBFUN:CHEBFUN:fracInt:breakpoints', 'FRACINT does not currently support piecewise functions.')
    mu_int = ml.floor(mu)
    mu_frac = ml.ml_sub(mu, mu_int)
    if ml.ml_bool(ml.ml_gt(mu_int, 0)):
        f = ml.cumsum(f, mu_int)
        f = ml.ml_dispatch('fracInt', f, mu_frac)
        return f
    elif ml.ml_bool(ml.ml_eq(mu_frac, 0)):
        return f
    m = ml.ml_dispatch('numColumns', f)
    if ml.ml_bool(ml.ml_gt(m, 1)):
        f = ml.mat2cell(f)
        for k in ml.ml_iter(ml.ml_colon(1, m)):
            f = ml.ml_cell_set(f, ml.ml_dispatch('fracInt', ml.ml_cell_get(f, k), mu_frac), k)
        f = ml.cat(ml.ml_sub(2, ml.ml_getfield(ml.ml_cell_get(f, 1), 'isTransposed')), *ml.ml_cell_expand(f))
        return f
    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.ml_dispatch('fracInt', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), mu_frac), 1)
    f = ml.ml_setfield(f, 'funs', _nested_tmp)
    f = ml.ml_setfield(f, 'pointValues', chebfun.getValuesAtBreakpoints(ml.ml_getfield(f, 'funs')))
    return f
