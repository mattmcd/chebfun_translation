"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/randnfun2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def randnfun2(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    f = ml.ml_empty()
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, parseInputs, *(varargin[0] if varargin else ()))
    lambda_ = _out_0
    dom = _out_1
    makebig = _out_2
    trig = _out_3
    if ml.ml_bool(trig):
        m = ml.round(ml.ml_mrdivide(ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2))), lambda_))
        m2 = ml.ml_add(ml.ml_mtimes(2, m), 1)
        n = ml.round(ml.ml_mrdivide(ml.diff(ml.ml_get(dom, ml.ml_colon(3, 4))), lambda_))
        n2 = ml.ml_add(ml.ml_mtimes(2, n), 1)
        c = ml.ml_add(ml.randn(n2, m2), ml.ml_mtimes(1j, ml.randn(n2, m2)))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.ml_colon(ml.ml_neg(m), m), ml.ml_colon(ml.ml_neg(n), n))
        x = _out_0
        y = _out_1
        if ml.ml_bool(ml.ml_and(ml.ml_gt(m, 0), ml.ml_gt(n, 0))):
            c = ml.ml_times(c, ml.ml_le(ml.ml_add(ml.ml_power(ml.ml_mrdivide(x, m), 2), ml.ml_power(ml.ml_mrdivide(y, n), 2)), 1))
        c = ml.ml_mrdivide(c, ml.sqrt(ml.nnz(c)))
        f = chebfun2(c, dom, 'coeffs', 'trig')
        f = ml.real(f)
        if ml.ml_bool(makebig):
            f = ml.ml_mrdivide(f, ml.sqrt(lambda_))
    else:
        if ml.ml_bool(ml.ml_eq(lambda_, ml.inf)):
            f = chebfun2(ml.randn(), dom)
            if ml.ml_bool(makebig):
                f = ml.ml_mrdivide(f, ml.sqrt(lambda_))
            return f
        m = ml.round(ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(1.2, ml.ml_sub(ml.ml_get(dom, 2), ml.ml_get(dom, 1))), lambda_), 2))
        n = ml.round(ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(1.2, ml.ml_sub(ml.ml_get(dom, 4), ml.ml_get(dom, 3))), lambda_), 2))
        dom2 = ml.ml_horzcat(ml.ml_get(dom, 1), ml.ml_add(ml.ml_get(dom, 1), ml.ml_mtimes(m, lambda_)), ml.ml_get(dom, 3), ml.ml_add(ml.ml_get(dom, 3), ml.ml_mtimes(n, lambda_)))
        if ml.ml_bool(makebig):
            f = randnfun2(lambda_, dom2, 'big', 'trig')
        else:
            f = randnfun2(lambda_, dom2, 'trig')
        f = ml.ml_cell_get(f, ml.ml_get(dom, 1), ml.ml_get(dom, 2), ml.ml_get(dom, 3), ml.ml_get(dom, 4))
    return f

def parseInputs(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        lambda_ = ml.ml_empty()
        dom = ml.ml_empty()
        makebig = ml.ml_empty()
        trig = ml.ml_empty()
        lambda_ = ml.NaN
        dom = ml.NaN
        makebig = 0
        trig = 0
        for j in ml.ml_iter(ml.ml_colon(1, _nargin)):
            v = ml.ml_cell_get(varargin, j)
            if ml.ml_bool(ml.ischar(v)):
                if ml.ml_bool(ml.ml_or(ml.ml_eq(ml.ml_get(v, 1), 'n'), ml.ml_eq(ml.ml_get(v, 1), 'b'))):
                    makebig = 1
                elif ml.ml_bool(ml.ml_eq(ml.ml_get(v, 1), 't')):
                    trig = 1
                else:
                    ml.error('CHEBFUN:randnfun2', 'Unrecognized string input')
            elif ml.ml_bool(ml.ml_not(ml.isscalar(v))):
                dom = v
            else:
                lambda_ = v
        if ml.ml_bool(ml.isnan(lambda_)):
            lambda_ = 1
        if ml.ml_bool(ml.isnan(dom)):
            dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)
        return ml.ml_return_n(_nargout, lambda_, dom, makebig, trig)
