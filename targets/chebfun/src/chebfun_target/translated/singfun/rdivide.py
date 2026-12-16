"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/rdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rdivide(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    s = ml.ml_empty()
    data = ml.ml_empty()
    pref = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        s = singfun()
        return s
    if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(f, 'singfun'))) and ml.ml_bool(ml.ml_not(ml.isa(f, 'smoothfun'))))) and ml.ml_bool(ml.ml_not(ml.isa(f, 'double'))))) or ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(g, 'singfun'))) and ml.ml_bool(ml.ml_not(ml.isa(g, 'smoothfun'))))) and ml.ml_bool(ml.ml_not(ml.isa(g, 'double'))))))):
        ml.error('CHEBFUN:SINGFUN:rdivide:rdivide', 'Input can only be a singfun, a smoothfun or a double')
    if ml.ml_bool((ml.ml_bool(ml.isa(g, 'double')) or ml.ml_bool(ml.isa(g, 'smoothfun')))):
        s = f
        s = ml.ml_setfield(s, 'smoothPart', ml.ml_times(ml.ml_rdivide(1, g), ml.ml_getfield(f, 'smoothPart')))
        if ml.ml_bool(ml.ml_dispatch('issmooth', s)):
            s = ml.ml_getfield(s, 'smoothPart')
        return s
    if ml.ml_bool(ml.isa(f, 'double')):
        f = ml.ml_getfield(g, 'smoothPart').make(f)
        f = singfun.smoothFun2SingFun(f)
    if ml.ml_bool(ml.isa(f, 'smoothfun')):
        f = singfun.smoothFun2SingFun(f)
    g = ml.ml_dispatch('extractBoundaryRoots', g)
    boundaryValues = ml.ml_horzcat(ml.get(ml.ml_getfield(g, 'smoothPart'), 'lval'), ml.get(ml.ml_getfield(g, 'smoothPart'), 'rval'))
    tol = ml.ml_mtimes(ml.ml_mtimes(1e2, ml.get(g, 'vscale')), ml.eps)
    if ml.ml_bool(ml.all(ml.ml_gt(ml.abs(boundaryValues), tol))):
        pref = ml.ml_setfield(pref, 'extrapolate', 1)
        h = f.constructSmoothPart((lambda f=f, g=g: (lambda x: ml.ml_rdivide(ml.feval(ml.ml_getfield(f, 'smoothPart'), x), ml.feval(ml.ml_getfield(g, 'smoothPart'), x))))(), ml.ml_empty(), pref)
        data = ml.ml_setfield(data, 'exponents', ml.ml_sub(ml.ml_getfield(f, 'exponents'), ml.ml_getfield(g, 'exponents')))
        s = singfun(h, data)
    else:
        s = singfun((lambda f=f, g=g: (lambda x: ml.ml_rdivide(ml.feval(f, x), ml.feval(g, x))))())
    s = ml.ml_dispatch('cancelExponents', s)
    s = ml.ml_dispatch('simplify', s)
    if ml.ml_bool(ml.ml_dispatch('issmooth', s)):
        s = ml.ml_getfield(s, 'smoothPart')
    return s
