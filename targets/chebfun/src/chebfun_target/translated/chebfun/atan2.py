"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/atan2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def atan2(y: Any = _UNSET, x: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (y, x, pref) if _a is not _UNSET])
    p = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        pref = chebfunpref()
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isreal(y))) or ml.ml_bool(ml.ml_not(ml.isreal(x))))):
        ml.error('CHEBFUN:CHEBFUN:atan2:real', 'Inputs ust be real.')
    numColsY = ml.ml_dispatch('numColumns', y)
    numColsX = ml.ml_dispatch('numColumns', x)
    if ml.ml_bool(ml.ml_ne(numColsY, numColsX)):
        ml.error('CHEBFUN:CHEBFUN:atan2:dim', 'Quasimatrix dimensions must agree.')
    y = ml.num2cell(y)
    x = ml.num2cell(x)
    for k in ml.ml_iter(ml.ml_colon(ml.numel(y), 1, ml.ml_neg(1))):
        p = ml.ml_set_cow(p, columnAtan(ml.ml_cell_get(y, k), ml.ml_cell_get(x, k), pref), k)
    return p

def columnAtan(y: Any = _UNSET, x: Any = _UNSET, pref: Any = _UNSET) -> Any:
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    p = ml.ml_empty()
    r = ml.ml_empty()
    ry = ml.ml_empty()
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'extrapolate', ml.true)
    pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
    tol = ml.ml_mtimes(ml.ml_mtimes(2, ml.eps), ml.max(ml.ml_dispatch('vscale', y), ml.ml_dispatch('vscale', x)))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'overlap', x, y)
    x = _out_0
    y = _out_1
    ry = ml.roots(y)
    ry = ml.ml_set_cow(ry, ml.ml_empty(), ml.ml_gt(ml.feval(x, ry), tol))
    rx = ml.ml_empty()
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(y, 'funs')))):
        if ml.ml_bool(ml.ml_dispatch('iszero', ml.ml_cell_get(ml.ml_getfield(y, 'funs', False), k))):
            rx = ml.ml_vertcat(rx, ml.roots(ml.ml_cell_get(ml.ml_getfield(x, 'funs', False), k)))
    r = ml.unique(ml.ml_vertcat(ry, rx))
    nr = ml.ml_add(ml.numel(r), 1)
    while ml.ml_bool(ml.ml_ne(nr, ml.numel(r))):
        nr = ml.numel(r)
        r = ml.ml_set_cow(r, ml.ml_empty(), ml.ml_vertcat(ml.ml_lt(ml.diff(r), tol), ml.false))
    if ml.ml_bool(ml.ml_not(ml.isempty(r))):
        newDom = ml.union(ml.ml_getfield(x, 'domain'), ml.ml_transpose(r))
        x = ml.ml_dispatch('restrict', x, newDom)
        y = ml.ml_dispatch('restrict', y, newDom)
    p = ml.compose(x, (lambda x, y: ml.atan2(y, x)), y, pref)
    if ml.ml_bool(ml.ml_not(ml.isempty(r))):
        idx = ml.ml_and(ml.ml_lt(ml.abs(ml.ml_getfield(x, 'pointValues')), tol), ml.ml_lt(ml.abs(ml.ml_getfield(y, 'pointValues')), tol))
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(p, 'pointValues'), 0, idx)
        p = ml.ml_setfield(p, 'pointValues', _nested_tmp)
    return p
