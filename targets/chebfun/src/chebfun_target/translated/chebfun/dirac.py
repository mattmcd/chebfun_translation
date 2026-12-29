"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/dirac.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def dirac(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    if f is not _UNSET:
        f = ml.ml_copy(f)
    d = ml.ml_empty()
    data = ml.ml_empty()
    deltaMag = ml.ml_empty()
    pointValues = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        d = f
        return d
    if ml.ml_bool(ml.ml_gt(ml.ml_dispatch('numColumns', f), 1)):
        f = ml.ml_dispatch('cheb2cell', f)
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
            f = ml.ml_cell_set(f, ml.ml_dispatch('dirac', ml.ml_cell_get(f, k), *(varargin[0] if varargin else ())), k)
        d = ml.ml_horzcat(*ml.ml_cell_expand(f))
        return d
    if ml.ml_bool(ml.ml_gt(_nargin, 1)):
        if ml.ml_bool(ml.ml_gt(_nargin, 2)):
            ml.error('CHEBFUN:CHEBFUN:dirac:dirac', 'Too many input arguments.')
        n = ml.ml_cell_get(varargin, 1)
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isnumeric(n))) or ml.ml_bool(ml.ml_lt(n, 0)))) or ml.ml_bool(ml.ml_ne(ml.round(n), n)))) or ml.ml_bool(ml.ml_not(ml.isscalar(n))))):
            ml.error('CHEBFUN:CHEBFUN:dirac:dirac', 'Order of the derivative must be be a non-negative integer.')
        if ml.ml_bool(ml.ml_eq(n, 0)):
            d = ml.ml_dispatch('dirac', f)
            return d
        else:
            d = ml.diff(ml.ml_dispatch('dirac', f), n)
            return d
    tol = ml.eps
    dom = ml.ml_getfield(f, 'domain')
    a = ml.ml_get(dom, 1)
    b = ml.ml_get(dom, ml.ml_end(dom, 0, 1))
    vscl = ml.ml_dispatch('vscale', f)
    r = ml.roots(f, 'nojump', 'nozerofun')
    r = ml.sort(ml.ml_get(r, ml.ML_COLON))
    if ml.ml_bool(ml.isempty(r)):
        if ml.ml_bool(ml.ml_lt(ml.abs(ml.feval(f, a, 'right')), ml.ml_mtimes(ml.ml_mtimes(100, tol), vscl))):
            rootA = 1
            r = ml.ml_vertcat(r, a)
        else:
            rootA = 0
        if ml.ml_bool(ml.ml_lt(ml.abs(ml.feval(f, b, 'left')), ml.ml_mtimes(ml.ml_mtimes(100, tol), vscl))):
            rootB = 1
            r = ml.ml_vertcat(r, b)
        else:
            rootB = 0
    else:
        if ml.ml_bool(ml.ml_gt(ml.ml_get(r, 1), a)):
            rootA = 0
        elif ml.ml_bool(ml.ml_lt(ml.abs(ml.feval(f, a, 'right')), ml.ml_mtimes(ml.ml_mtimes(100, tol), vscl))):
            rootA = 1
            if ml.ml_bool(ml.ml_ne(ml.ml_get(r, 1), a)):
                r = ml.ml_vertcat(a, r)
        if ml.ml_bool(ml.ml_lt(ml.ml_get(r, ml.ml_end(r, 0, 1)), b)):
            rootB = 0
        elif ml.ml_bool(ml.ml_lt(ml.abs(ml.feval(f, b, 'left')), ml.ml_mtimes(ml.ml_mtimes(100, tol), vscl))):
            rootB = 1
            if ml.ml_bool(ml.ml_ne(ml.ml_get(r, ml.ml_end(r, 0, 1)), b)):
                r = ml.ml_vertcat(r, b)
    d = chebfun(0, ml.ml_horzcat(a, b))
    if ml.ml_bool(ml.isempty(r)):
        return d
    fp = ml.diff(f)
    fpVals = ml.feval(fp, r)
    if ml.ml_bool(ml.any(ml.ml_lt(ml.abs(fpVals), ml.ml_mtimes(ml.ml_mtimes(100, tol), ml.ml_dispatch('vscale', fp))))):
        ml.error('CHEBFUN:CHEBFUN:dirac:dirac', 'Function has a root which is not simple')
    else:
        deltaMag = ml.ml_rdivide(1, ml.abs(fpVals))
    pointValues = ml.ml_vertcat(0, 0)
    if ml.ml_bool(rootA):
        deltaMag = ml.ml_set_cow(deltaMag, ml.ml_mrdivide(ml.ml_get(deltaMag, 1), 2), 1)
        pointValues = ml.ml_set_cow(pointValues, ml.ml_mtimes(ml.sign(ml.ml_get(deltaMag, 1)), ml.inf), 1)
    if ml.ml_bool(rootB):
        deltaMag = ml.ml_set_cow(deltaMag, ml.ml_mrdivide(ml.ml_get(deltaMag, ml.ml_end(deltaMag, 0, 1)), 2), ml.ml_end(deltaMag, 0, 1))
        pointValues = ml.ml_set_cow(pointValues, ml.ml_mtimes(ml.sign(ml.ml_get(deltaMag, ml.ml_end(deltaMag, 0, 1))), ml.inf), 2)
    data = ml.ml_setfield(data, 'deltaMag', ml.ml_transpose(deltaMag))
    data = ml.ml_setfield(data, 'deltaLoc', ml.ml_transpose(r))
    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(d, 'funs'), deltafun(ml.ml_cell_get(ml.ml_getfield(d, 'funs', False), 1), data), 1)
    d = ml.ml_setfield(d, 'funs', _nested_tmp)
    d = ml.ml_setfield(d, 'pointValues', pointValues)
    return d
