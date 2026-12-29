"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isa(f, 'separableApprox'))):
        h = ml.ml_add(g, f)
    elif ml.ml_bool(ml.isempty(g)):
        h = f
    elif ml.ml_bool(ml.isempty(f)):
        h = g
    elif ml.ml_bool(ml.isa(g, 'double')):
        g = ml.compose(ml.ml_mtimes(0, f), ml.ml_add, g)
        h = ml.ml_add(f, g)
    elif ml.ml_bool(ml.ml_not(ml.isa(g, 'separableApprox'))):
        ml.error('CHEBFUN:SEPARABLEAPPROX:plus:unknown', ml.ml_horzcat("Undefined function 'plus' for input arguments of type %s ", 'and %s.'), ml.class_(f), ml.class_(g))
    else:
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', f, g))):
            ml.error('CHEBFUN:SEPARABLEAPPROX:plus:domain', 'Inconsistent domains.')
        if ml.ml_bool(ml.ml_not(ml.strcmp(ml.class_(f), ml.class_(g)))):
            ml.error('CHEBFUN:SEPARABLEAPPROX:plus:unknown', ml.ml_horzcat("Undefined function 'plus' for input arguments of type %s ", 'and %s. Try converting to the same type.'), ml.class_(f), ml.class_(g))
        if ml.ml_bool(ml.ml_dispatch('iszero', f)):
            h = g
        elif ml.ml_bool(ml.ml_dispatch('iszero', g)):
            h = f
        else:
            h = compression_plus(f, g)
    return h

def compression_plus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    h = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_getfield(f, 'pivotValues'), ml.ml_neg(ml.inf)), ml.norm(ml.ml_getfield(g, 'pivotValues'), ml.ml_neg(ml.inf)))):
        h = compression_plus(g, f)
        return h
    fScl = ml.diag(ml.ml_rdivide(1, ml.ml_getfield(f, 'pivotValues')))
    gScl = ml.diag(ml.ml_rdivide(1, ml.ml_getfield(g, 'pivotValues')))
    cols = ml.ml_horzcat(ml.ml_getfield(f, 'cols'), ml.ml_getfield(g, 'cols'))
    rows = ml.ml_horzcat(ml.ml_getfield(f, 'rows'), ml.ml_getfield(g, 'rows'))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, cols)
    Qcols = _out_0
    Rcols = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, rows)
    Qrows = _out_0
    Rrows = _out_1
    Z = ml.zeros(ml.length(fScl), ml.length(gScl))
    D = ml.ml_vertcat(ml.ml_horzcat(fScl, Z), ml.ml_horzcat(ml.ml_transpose(Z), gScl))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ml.ml_mtimes(ml.ml_mtimes(Rcols, D), ml.ml_transpose(Rrows)))
    U = _out_0
    S = _out_1
    V = _out_2
    s = ml.diag(S)
    vf = ml.ml_dispatch('vscale', f)
    vg = ml.ml_dispatch('vscale', g)
    vscl = ml.ml_mtimes(2, ml.max(vf, vg))
    idx = ml.find(ml.ml_gt(s, ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), vscl)), 1, 'last')
    if ml.ml_bool(ml.isempty(idx)):
        h = ml.ml_mtimes(0, f)
    else:
        U = ml.ml_get(U, ml.ML_COLON, ml.ml_colon(1, idx))
        V = ml.ml_get(V, ml.ML_COLON, ml.ml_colon(1, idx))
        s = ml.ml_get(s, ml.ml_colon(1, idx))
        h = f
        h = ml.ml_setfield(h, 'cols', ml.ml_mtimes(Qcols, U))
        h = ml.ml_setfield(h, 'rows', ml.ml_mtimes(Qrows, ml.conj(V)))
        h = ml.ml_setfield(h, 'pivotValues', ml.ml_rdivide(1, s))
    return h
