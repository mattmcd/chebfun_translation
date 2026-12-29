"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/constructBC.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def constructBC(bcArg: Any = _UNSET, bcpos: Any = _UNSET, een: Any = _UNSET, bcn: Any = _UNSET, dom: Any = _UNSET, scl: Any = _UNSET, order: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        bcrow = ml.ml_empty()
        bcvalue = ml.ml_empty()
        if ml.ml_bool(ml.isa(bcArg, 'chebfun')):
            if ml.ml_bool(ml.ml_eq(bcpos, ml.ml_neg(1))):
                bcrow = ml.ml_power(ml.ml_neg(1), ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(bcn, 1))))
            elif ml.ml_bool(ml.ml_eq(bcpos, 1)):
                bcrow = ml.ones(bcn, 1)
            else:
                bcrow = ml.cos(ml.ml_mtimes(ml.ml_colon(0, ml.ml_sub(bcn, 1)), ml.acos(bcpos)))
            bcvalue = resize(ml.ml_get(ml.ml_getfield(bcArg, 'coeffs', False), ml.ML_COLON), een)
        elif ml.ml_bool(ml.isa(bcArg, 'function_handle')):
            if ml.ml_bool(ml.ml_eq(ml.nargin(bcArg), 1)):
                bcArg = (lambda bcArg=bcArg: ml.ml_anon((lambda x, u: ml.ml_sub(u, ml.ml_get(bcArg, x))), '@(x,u)u-bcArg(x)'))()
            if ml.ml_bool(ml.ml_eq(ml.nargin(bcArg), 2)):
                x = chebfun(ml.ml_anon((lambda x: x), '@(x)x'), dom)
                f = ml.ml_get(bcArg, x, ml.ml_mtimes(0, x))
                if ml.ml_bool(ml.isa(f, 'chebmatrix')):
                    nf = ml.size(f, 1)
                elif ml.ml_bool(ml.isa(f, 'chebfun')):
                    nf = ml.size(f, 2)
                    f = chebmatrix(ml.mat2cell(f))
                bcvalue = ml.zeros(een, nf)
                for jj in ml.ml_iter(ml.ml_colon(1, nf)):
                    g = ml.ml_cell_get(f, jj)
                    cg = ml.ml_get(ml.ml_getfield(g, 'coeffs', False), ml.ML_COLON)
                    bcvalue = ml.ml_set_cow(bcvalue, ml.ml_neg(resize(cg, een)), ml.ML_COLON, jj)
                L = ml.ml_dispatch('linearize', chebop(bcArg, dom), ml.ml_empty(), ml.ml_empty(), 0, 0)
                p = chebop2.recoverCoeffs(L)
                if ml.ml_bool(ml.iscell(p)):
                    bcrow = ml.zeros(bcn, ml.length(p))
                    for jj in ml.ml_iter(ml.ml_colon(1, ml.length(p))):
                        pp = ml.ml_cell_get(p, jj)
                        for kk in ml.ml_iter(ml.ml_colon(1, ml.size(pp, 2))):
                            c = ml.feval(chebfun(ml.ml_get(pp, ml.ML_COLON, kk)), bcpos)
                            if ml.ml_bool(ml.ml_gt(ml.abs(c), 0)):
                                dx_scaling = ml.ml_power(ml.abs(ml.ml_mrdivide(2, ml.diff(scl))), ml.ml_sub(kk, 1))
                                val = ml.ml_mtimes(dx_scaling, chebValues(ml.ml_sub(kk, 1), bcn, bcpos))
                                bcrow = ml.ml_set_cow(bcrow, ml.ml_add(ml.ml_get(bcrow, ml.ML_COLON, jj), ml.ml_mtimes(c, val)), ml.ML_COLON, jj)
                else:
                    bcrow = ml.zeros(bcn, 1)
                    c = ml.feval(p, bcpos)
                    if ml.ml_bool(ml.ml_gt(ml.abs(c), 0)):
                        val = chebValues(0, bcn, bcpos)
                        bcrow = ml.ml_add(bcrow, ml.ml_mtimes(c, val))
        elif ml.ml_bool(ml.isa(bcArg, 'char')):
            if ml.ml_bool(ml.strcmpi(bcArg, 'periodic')):
                bcrow = ml.zeros(bcn, order)
                bcvalue = ml.zeros(een, order)
                for jj in ml.ml_iter(ml.ml_colon(1, order)):
                    bcrow = ml.ml_set_cow(bcrow, ml.ml_sub(chebValues(ml.ml_sub(jj, 1), bcn, 1), chebValues(ml.ml_sub(jj, 1), bcn, ml.ml_neg(1))), ml.ML_COLON, jj)
            else:
                ml.error('CHEBFUN:CHEBOP2:constructBC:word', 'Unrecognised boundary condition string.')
        else:
            ml.error('CHEBFUN:CHEBOP2:constructBC:type', 'Unrecognised boundary condition syntax.')
        return ml.ml_return_n(_nargout, bcrow, bcvalue)

def resize(v: Any = _UNSET, n: Any = _UNSET) -> Any:
    if v is not _UNSET:
        v = ml.ml_copy(v)
    if ml.ml_bool(ml.ml_lt(ml.length(v), n)):
        v = ml.ml_set_cow(v, 0, ml.ml_colon(ml.ml_add(ml.length(v), 1), n))
    else:
        v = ml.ml_get(v, ml.ml_colon(1, n))
    v = ml.ml_get(v, ml.ML_COLON)
    return v

def chebValues(k: Any = _UNSET, n: Any = _UNSET, x: Any = _UNSET) -> Any:
    val = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(k, 0)):
        val = ml.ml_power(x, ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(n, 1))))
    else:
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.ml_colon(0, ml.ml_sub(n, 1)), ml.ml_colon(0, ml.ml_sub(k, 1)))
        ll = _out_0
        kk = _out_1
        val = ml.ml_times(ml.ml_power(x, ml.ml_transpose(ml.ml_colon(1, n))), ml.ml_transpose(ml.prod(ml.ml_rdivide(ml.ml_sub(ml.ml_power(ll, 2), ml.ml_power(kk, 2)), ml.ml_add(ml.ml_mtimes(2, kk), 1)), 1)))
    return val
