"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@unbndfun/sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum(g: Any = _UNSET) -> Any:
    if g is not _UNSET:
        g = ml.ml_copy(g)
    out = ml.ml_empty()
    data = ml.ml_empty()
    techPrefs = ml.ml_empty()
    unbounded = ml.ml_empty()
    dom = ml.ml_getfield(g, 'domain')
    if ml.ml_bool(ml.isa(ml.ml_getfield(g, 'onefun'), 'singfun')):
        exponents = ml.ml_getfield(ml.ml_getfield(g, 'onefun'), 'exponents')
    else:
        exponents = ml.ml_empty()
    g = ml.ml_setfield(g, 'onefun', ml.ml_dispatch('cancelExponents', ml.ml_getfield(g, 'onefun')))
    vends = ml.ml_vertcat(ml.get(g, 'lval'), ml.get(g, 'rval'))
    tol = ml.ml_mtimes(ml.eps, ml.get(g, 'vscale'))
    unbounded = ml.zeros(2, ml.size(g, 2))
    maskLeft = ml.ml_gt(ml.abs(ml.ml_get(vends, 1, ml.ML_COLON)), ml.ml_mtimes(1e5, tol))
    maskRight = ml.ml_gt(ml.abs(ml.ml_get(vends, 2, ml.ML_COLON)), ml.ml_mtimes(1e5, tol))
    if ml.ml_bool((ml.ml_bool(ml.isinf(ml.ml_get(dom, 1))) and ml.ml_bool(ml.any(maskLeft)))):
        unbounded = ml.ml_set_cow(unbounded, ml.ml_mtimes(ml.sign(ml.ml_get(vends, 1, maskLeft)), ml.Inf), 1, maskLeft)
    if ml.ml_bool((ml.ml_bool(ml.isinf(ml.ml_get(dom, 2))) and ml.ml_bool(ml.any(maskRight)))):
        unbounded = ml.ml_set_cow(unbounded, ml.ml_mtimes(ml.sign(ml.ml_get(vends, 2, maskRight)), ml.Inf), 2, maskRight)
    if ml.ml_bool(ml.any(ml.ml_get(unbounded, ml.ML_COLON))):
        out = ml.sum(unbounded)
    else:
        out = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(out))) and ml.ml_bool((ml.ml_bool(ml.all(ml.isinf(out))) or ml.ml_bool(ml.all(ml.isnan(out))))))):
        return out
    tmp_out = out
    if ml.ml_bool(ml.any(ml.ml_and(ml.ml_and(ml.ml_not(ml.ml_dispatch('isdecay', ml.ml_getfield(g, 'onefun'))), ml.isinf(ml.repmat(ml.ml_transpose(dom), 1, ml.size(g, 2)))), ml.ml_not(unbounded)))):
        ml.warning('CHEBFUN:UNBNDFUN:sum:slowDecay', ml.ml_horzcat('Result may not be accurate ', 'as the function decays slowly at infinity.'))
    if ml.ml_bool(ml.isempty(exponents)):
        tech = ml.get(ml.ml_getfield(g, 'onefun'), 'tech')
        data = ml.ml_empty()
        if ml.ml_bool(ml.isa(tech(), 'chebtech')):
            techPrefs = ml.ml_setfield(techPrefs, 'fixedLength', ml.length(g))
        else:
            techPrefs = ml.ml_empty()
    else:
        tech = singfun
        newExponents = ml.mod(ml.ml_sub(exponents, ml.ml_mtimes(2, ml.isinf(dom))), 1)
        data = ml.ml_setfield(data, 'exponents', newExponents)
        techPrefs = ml.ml_empty()
    integrand = ml.ml_get(tech, (lambda g=g: (lambda x: unbndfunIntegrand(x, g)))(), data, techPrefs)
    out = ml.sum(integrand)
    mask = ml.isinf(tmp_out)
    out = ml.ml_set_cow(out, ml.ml_get(tmp_out, mask), mask)
    return out

def unbndfunIntegrand(x: Any = _UNSET, g: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.get(g, 'vscale'))
    y = ml.feval(g, ml.ml_get(ml.ml_getfield(ml.ml_getfield(g, 'mapping'), 'For', False), x))
    y = ml.ml_set_cow(y, 0, ml.ml_lt(ml.abs(y), ml.repmat(tol, ml.size(y, 1), 1)))
    y = ml.ml_times(y, ml.repmat(ml.ml_get(ml.ml_getfield(ml.ml_getfield(g, 'mapping'), 'Der', False), x), 1, ml.size(y, 2)))
    return y
