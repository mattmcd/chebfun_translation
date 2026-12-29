"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@unbndfun/roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
classicfun = LazySymbol('chebfun_target.translated.classicfun._class', 'classicfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def roots(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    if varargin is not _UNSET:
        varargin = ml.ml_copy(varargin)
    r = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 1)) and ml.ml_bool(ml.isstruct(ml.ml_cell_get(varargin, 1))))):
        _nested_tmp = ml.ml_setfield(ml.ml_cell_get(varargin, 1), 'filter', unbndFilter)
        varargin = ml.ml_cell_set(varargin, _nested_tmp, 1)
        r = classicfun.roots(f, *(varargin[0] if varargin else ()))
    else:
        r = classicfun.roots(f, *(varargin[0] if varargin else ()), 'filter', unbndFilter)
    return r

def unbndFilter(r: Any = _UNSET, f: Any = _UNSET) -> Any:
    if r is not _UNSET:
        r = ml.ml_copy(r)
    mask = ml.ml_empty()
    numRoots = ml.length(r)
    mask = ml.ml_false(numRoots, 1)
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.get(f, 'vscale'))
    n = ml.max(numRoots, 20)
    if ml.ml_bool(ml.ml_lt(ml.abs(ml.feval(f, ml.ml_neg(1))), tol)):
        for k in ml.ml_iter(ml.ml_colon(1, numRoots, 1)):
            if ml.ml_bool(ml.ml_gt(ml.ml_get(r, k), 0)):
                continue
            testGrid = ml.linspace(ml.ml_neg(1), ml.ml_get(r, k), n)
            if ml.ml_bool(ml.ml_lt(ml.norm(ml.feval(f, testGrid), ml.Inf), tol)):
                mask = ml.ml_set_cow(mask, ml.true, k)
            else:
                break
    if ml.ml_bool(ml.ml_lt(ml.abs(ml.feval(f, 1)), tol)):
        for k in ml.ml_iter(ml.ml_colon(numRoots, 1, ml.ml_neg(1))):
            if ml.ml_bool(ml.ml_lt(ml.ml_get(r, k), 0)):
                continue
            testGrid = ml.linspace(ml.ml_get(r, k), 1, n)
            if ml.ml_bool(ml.ml_lt(ml.norm(ml.feval(f, testGrid), ml.Inf), tol)):
                mask = ml.ml_set_cow(mask, ml.true, k)
            else:
                break
    r = ml.ml_set_cow(r, ml.ml_empty(), mask)
    return r
