"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/std2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def std2(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    g = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = chebfun()
        return g
    dom = ml.ml_getfield(f, 'domain')
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        dim1 = 1
        dim2 = 2
    elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
        dims = ml.ml_cell_get(varargin, 2)
        dim1 = ml.ml_get(dims, 1)
        dim2 = ml.ml_get(dims, 2)
    else:
        ml.error('CHEBFUN:CHEBFUN3:std2:nargin', 'Too many input arguments.')
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 1)) and ml.ml_bool(ml.ml_eq(dim2, 2)))) or ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 2)) and ml.ml_bool(ml.ml_eq(dim2, 1)))))):
        mxy = chebfun3((lambda f=f: ml.ml_anon((lambda x, y, z: ml.feval(ml.ml_dispatch('mean2', f, ml.ml_horzcat(1, 2)), z)), '@(x,y,z)feval(mean2(f,[1 2]),z)'))(), dom)
        g = ml.sqrt(ml.ml_mtimes(ml.ml_mrdivide(1, ml.ml_mtimes(ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2))), ml.diff(ml.ml_get(dom, ml.ml_colon(3, 4))))), ml.ml_dispatch('sum2', ml.ml_power(ml.ml_sub(f, mxy), 2), ml.ml_horzcat(1, 2))))
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 1)) and ml.ml_bool(ml.ml_eq(dim2, 3)))) or ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 3)) and ml.ml_bool(ml.ml_eq(dim2, 1)))))):
        mxz = chebfun3((lambda f=f: ml.ml_anon((lambda x, y, z: ml.feval(ml.ml_dispatch('mean2', f, ml.ml_horzcat(1, 3)), y)), '@(x,y,z)feval(mean2(f,[1 3]),y)'))(), dom)
        g = ml.sqrt(ml.ml_mtimes(ml.ml_mrdivide(1, ml.ml_mtimes(ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2))), ml.diff(ml.ml_get(dom, ml.ml_colon(5, 6))))), ml.ml_dispatch('sum2', ml.ml_power(ml.ml_sub(f, mxz), 2), ml.ml_horzcat(1, 3))))
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 2)) and ml.ml_bool(ml.ml_eq(dim2, 3)))) or ml.ml_bool((ml.ml_bool(ml.ml_eq(dim1, 3)) and ml.ml_bool(ml.ml_eq(dim2, 2)))))):
        myz = chebfun3((lambda f=f: ml.ml_anon((lambda x, y, z: ml.feval(ml.ml_dispatch('mean2', f, ml.ml_horzcat(2, 3)), x)), '@(x,y,z)feval(mean2(f,[2 3]),x)'))(), dom)
        g = ml.sqrt(ml.ml_mtimes(ml.ml_mrdivide(1, ml.ml_mtimes(ml.diff(ml.ml_get(dom, ml.ml_colon(3, 4))), ml.diff(ml.ml_get(dom, ml.ml_colon(5, 6))))), ml.ml_dispatch('sum2', ml.ml_power(ml.ml_sub(f, myz), 2), ml.ml_horzcat(2, 3))))
    else:
        ml.error('CHEBFUN:CHEBFUN3:std2:dims', 'Third argument should contain two distinct values from 1, 2 or 3.')
    return g
