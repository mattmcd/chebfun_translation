"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/smoothie.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def smoothie(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    f = ml.ml_empty()
    c = ml.ml_empty()
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, parseInputs, *(varargin[0] if varargin else ()))
    n = _out_0
    dom = _out_1
    trig = _out_2
    cmplx = _out_3
    L = ml.diff(dom)
    m = ml.ml_add(ml.round(ml.ceil(ml.ml_mtimes(2000, L))), 1)
    if ml.ml_bool(cmplx):
        if ml.ml_bool(trig):
            f = ml.ml_mrdivide(ml.ml_add(smoothie(n, dom, 'trig'), ml.ml_mtimes(1j, smoothie(n, dom, 'trig'))), ml.sqrt(2))
        else:
            f = ml.ml_mrdivide(ml.ml_add(smoothie(n, dom), ml.ml_mtimes(1j, smoothie(n, dom))), ml.sqrt(2))
        return f
    if ml.ml_bool(ml.ml_not(trig)):
        dom2 = ml.ml_add(ml.ml_get(dom, 1), ml.ml_horzcat(0, ml.ml_mtimes(1.2, ml.diff(dom))))
        f = smoothie(n, dom2, 'trig')
        x = chebpts(ml.ml_add(ml.round(ml.ml_mtimes(2.5, m)), 20), dom)
        f = chebfun(ml.ml_get(f, x), dom)
        f = ml.ml_dispatch('simplify', f)
        return f
    c = ml.ml_add(ml.randn(m, n), ml.ml_mtimes(1j, ml.randn(m, n)))
    c = ml.ml_set_cow(c, ml.ml_mtimes(ml.sqrt(2), ml.real(ml.ml_get(c, 1, ml.ML_COLON))), 1, ml.ML_COLON)
    c = ml.ml_mrdivide(ml.ml_times(ml.exp(ml.ml_neg(ml.sqrt(ml.ml_mrdivide(ml.ml_ctranspose(ml.ml_colon(1, m)), L)))), c), ml.sqrt(L))
    c = ml.ml_vertcat(ml.conj(ml.ml_get(c, ml.ml_colon(ml.ml_end(c, 0, 2), 2, ml.ml_neg(1)), ml.ML_COLON)), c)
    if ml.ml_bool(cmplx):
        ml.error('CHEBFUN:smoothie:UnknownOption', 'Unknown input parameter.')
    f = chebfun(c, dom, 'trig', 'coeffs')
    return f

def parseInputs(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        n = ml.ml_empty()
        dom = ml.ml_empty()
        trig = ml.ml_empty()
        cmplx = ml.ml_empty()
        n = ml.NaN
        dom = ml.NaN
        trig = 0
        cmplx = 0
        for j in ml.ml_iter(ml.ml_colon(1, _nargin)):
            v = ml.ml_cell_get(varargin, j)
            if ml.ml_bool(ml.ischar(v)):
                if ml.ml_bool(ml.ml_eq(ml.ml_get(v, 1), 't')):
                    trig = 1
                elif ml.ml_bool(ml.ml_eq(ml.ml_get(v, 1), 'c')):
                    cmplx = 1
                else:
                    ml.error('CHEBFUN:smoothie', 'Unrecognized string input')
            elif ml.ml_bool(ml.ml_not(ml.isscalar(v))):
                dom = v
            else:
                n = v
        if ml.ml_bool(ml.isnan(n)):
            n = 1
        if ml.ml_bool(ml.isnan(dom)):
            dom = ml.ml_horzcat(ml.ml_neg(1), 1)
        return ml.ml_return_n(_nargout, n, dom, trig, cmplx)
