"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/randnfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def randnfun(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    f = ml.ml_empty()
    _out_0, _out_1, _out_2, _out_3, _out_4, _out_5 = ml.ml_call_nargout(6, parseInputs, *(varargin[0] if varargin else ()))
    lambda_ = _out_0
    n = _out_1
    dom = _out_2
    makebig = _out_3
    trig = _out_4
    cmplx = _out_5
    if ml.ml_bool(trig):
        L = ml.diff(dom)
        m = ml.floor(ml.ml_mrdivide(L, lambda_))
        c = ml.randn(ml.ml_mtimes(2, n), ml.ml_add(ml.ml_mtimes(2, m), 1))
        ii = ml.ml_horzcat(ml.ml_colon(ml.ml_add(ml.ml_mtimes(2, m), 1), 1, ml.ml_neg(2)), ml.ml_colon(2, ml.ml_mtimes(2, m), 2))
        c = ml.ml_ctranspose(ml.ml_get(c, ml.ML_COLON, ii))
        c = ml.ml_mrdivide(ml.ml_add(ml.ml_get(c, ml.ML_COLON, ml.ml_colon(1, n)), ml.ml_mtimes(1j, ml.ml_get(c, ml.ML_COLON, ml.ml_add(n, ml.ml_colon(1, n))))), ml.sqrt(2))
        if ml.ml_bool(ml.ml_not(cmplx)):
            c = ml.ml_mrdivide(ml.ml_add(c, ml.flipud(ml.conj(c))), ml.sqrt(2))
        if ml.ml_bool(makebig):
            c = ml.ml_mrdivide(c, ml.sqrt(L))
        else:
            c = ml.ml_mrdivide(c, ml.sqrt(ml.ml_add(ml.ml_mtimes(2, m), 1)))
        f = chebfun(c, dom, 'trig', 'coeffs')
    else:
        dx = ml.max(0.2, ml.ml_mrdivide(ml.ml_mtimes(2, lambda_), ml.diff(dom)))
        dom2 = ml.ml_add(ml.ml_get(dom, 1), ml.ml_horzcat(0, ml.ml_mtimes(ml.ml_add(1, dx), ml.diff(dom))))
        m = ml.round(ml.ml_mrdivide(ml.diff(dom), lambda_))
        if ml.ml_bool(ml.ml_eq(lambda_, ml.inf)):
            c = ml.randn()
            if ml.ml_bool(cmplx):
                c = ml.ml_mrdivide(ml.ml_add(c, ml.ml_mtimes(1j, ml.randn())), ml.sqrt(2))
            if ml.ml_bool(makebig):
                c = ml.ml_mrdivide(c, ml.sqrt(ml.diff(dom2)))
            f = chebfun(c, dom)
            return f
        if ml.ml_bool(cmplx):
            if ml.ml_bool(makebig):
                f = randnfun(lambda_, n, dom2, 'big', 'trig', 'complex')
            else:
                f = randnfun(lambda_, n, dom2, 'trig', 'complex')
        else:
            if ml.ml_bool(makebig):
                f = randnfun(lambda_, n, dom2, 'big', 'trig')
            else:
                f = randnfun(lambda_, n, dom2, 'trig')
        x = chebpts(ml.ml_add(ml.ml_mtimes(5, m), 20), dom)
        f = chebfun(ml.ml_get(f, x), dom)
        f = ml.ml_dispatch('simplify', f, 1e-13)
    return f

def parseInputs(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        lambda_ = ml.ml_empty()
        n = ml.ml_empty()
        dom = ml.ml_empty()
        makebig = ml.ml_empty()
        trig = ml.ml_empty()
        cmplx = ml.ml_empty()
        lambda_ = ml.NaN
        n = ml.NaN
        dom = ml.NaN
        makebig = 0
        trig = 0
        cmplx = 0
        for j in ml.ml_iter(ml.ml_colon(1, _nargin)):
            v = ml.ml_cell_get(varargin, j)
            if ml.ml_bool(ml.ischar(v)):
                if ml.ml_bool(ml.ml_or(ml.ml_eq(ml.ml_get(v, 1), 'n'), ml.ml_eq(ml.ml_get(v, 1), 'b'))):
                    makebig = 1
                elif ml.ml_bool(ml.ml_eq(ml.ml_get(v, 1), 't')):
                    trig = 1
                elif ml.ml_bool(ml.ml_eq(ml.ml_get(v, 1), 'c')):
                    cmplx = 1
                else:
                    ml.error('CHEBFUN:randnfun', 'Unrecognized string input')
            elif ml.ml_bool(ml.ml_not(ml.isscalar(v))):
                dom = v
            elif ml.ml_bool(ml.isnan(lambda_)):
                lambda_ = v
            else:
                n = v
        if ml.ml_bool(ml.isnan(lambda_)):
            lambda_ = 1
        if ml.ml_bool(ml.isnan(n)):
            n = 1
        if ml.ml_bool(ml.isnan(dom)):
            dom = ml.ml_horzcat(ml.ml_neg(1), 1)
        return ml.ml_return_n(_nargout, lambda_, n, dom, makebig, trig, cmplx)
