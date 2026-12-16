"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/cumsum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cumsum(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        dim = 1
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        g = ml.cumsum(ml.ml_getfield(f, 'onefun'))
        if ml.ml_bool(ml.iscell(g)):
            dom = ml.ml_getfield(f, 'domain')
            emptyBndfun = bndfun()
            f = ml.ml_cell((emptyBndfun, emptyBndfun))
            _nested_tmp = ml.ml_setfield(ml.ml_cell_get(f, 1), 'domain', ml.ml_horzcat(ml.ml_get(dom, 1), ml.mean(dom)))
            f = ml.ml_cell_set(f, _nested_tmp, 1)
            _nested_tmp = ml.ml_setfield(ml.ml_cell_get(f, 1), 'mapping', bndfun.createMap(ml.ml_getfield(ml.ml_cell_get(f, 1), 'domain')))
            f = ml.ml_cell_set(f, _nested_tmp, 1)
            _nested_tmp = ml.ml_setfield(ml.ml_cell_get(f, 1), 'onefun', ml.ml_mtimes(ml.ml_cell_get(g, 1), ml.diff(ml.ml_getfield(ml.ml_cell_get(f, 1), 'domain'))))
            f = ml.ml_cell_set(f, _nested_tmp, 1)
            _nested_tmp = ml.ml_setfield(ml.ml_cell_get(f, 2), 'domain', ml.ml_horzcat(ml.mean(dom), ml.ml_get(dom, 2)))
            f = ml.ml_cell_set(f, _nested_tmp, 2)
            _nested_tmp = ml.ml_setfield(ml.ml_cell_get(f, 2), 'mapping', bndfun.createMap(ml.ml_getfield(ml.ml_cell_get(f, 2), 'domain')))
            f = ml.ml_cell_set(f, _nested_tmp, 2)
            _nested_tmp = ml.ml_setfield(ml.ml_cell_get(f, 2), 'onefun', ml.ml_mtimes(ml.ml_cell_get(g, 2), ml.diff(ml.ml_getfield(ml.ml_cell_get(f, 2), 'domain'))))
            f = ml.ml_cell_set(f, _nested_tmp, 2)
        else:
            f = ml.ml_setfield(f, 'onefun', ml.ml_mtimes(ml.ml_mtimes(0.5, ml.diff(ml.ml_getfield(f, 'domain'))), g))
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        f = ml.ml_setfield(f, 'onefun', ml.cumsum(ml.ml_getfield(f, 'onefun'), dim))
    else:
        ml.error('CHEBFUN:BNDFUN:cumsum:input', 'The third argument is unrecognizable.')
    if ml.ml_bool(ml.iscell(f)):
        rVal = ml.cellfun((lambda f: ml.get(f, 'rval')), f)
    else:
        rVal = ml.get(f, 'rval')
    return f
