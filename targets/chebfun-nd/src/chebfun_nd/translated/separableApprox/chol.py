"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/chol.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chol(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.cell(1, _nargout)
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', ml.ml_getfield(f, 'cols'), ml.ml_getfield(f, 'rows')))):
            ml.error('CHEBFUN:SEPARABLEAPPROX:chol:domain', 'SEPARABLEAPPROX is not on a square domain.')
        k = ml.length(f)
        PivLoc = ml.ml_getfield(f, 'pivotLocations')
        if ml.ml_bool(ml.isempty(PivLoc)):
            f = ml.compose(f, ml.ml_add, 0)
            varargout = ml.ml_cell((ml.chol(f),))
            return ml.ml_unpack_varargout(varargout, _nargout)
        Diagk = ml.find(ml.ml_ne(ml.ml_get(PivLoc, ml.ML_COLON, 1), ml.ml_get(PivLoc, ml.ML_COLON, 2)), 1, 'first')
        k = ml.min(k, Diagk)
        Posk = ml.find(ml.ml_lt(ml.ml_dispatch('pivots', f), 0), 1, 'first')
        k = ml.min(k, Posk)
        posdef = ml.ml_eq(k, ml.length(f))
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargout, 2)) and ml.ml_bool(ml.ml_not(ml.isempty(posdef))))) and ml.ml_bool(ml.ml_not(posdef)))):
            ml.error('CHEBFUN:SEPARABLEAPPROX:chol:definite', 'SEPARABLEAPPROX is not nonnegative definite.')
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        C = _out_0
        D = _out_1
        R = _out_2
        dom = ml.ml_getfield(f, 'domain')
        r = 0.0192475
        s = ml.ml_neg(0.34756987)
        r = ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2))), 2), r), ml.mean(ml.ml_get(dom, ml.ml_colon(1, 2))))
        s = ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.diff(ml.ml_get(dom, ml.ml_colon(3, 4))), 2), s), ml.mean(ml.ml_get(dom, ml.ml_colon(3, 4))))
        symTest = ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(f, r, s), ml.feval(f, s, r))), ml.ml_mtimes(1e2, ml.eps))
        if ml.ml_bool(ml.ml_not(symTest)):
            ml.error('CHEBFUN:SEPARABLEAPPROX:chol:symmetric', 'The SEPARABLEAPPROX must be a symmetric function.')
        p = k
        if ml.ml_bool(ml.isempty(p)):
            p = ml.length(f)
        C = ml.ml_get(C, ml.ML_COLON, ml.ml_colon(1, p))
        D = ml.ml_get(D, ml.ml_colon(1, p), ml.ml_colon(1, p))
        R = ml.ml_get(R, ml.ML_COLON, ml.ml_colon(1, p))
        C = ml.ml_mtimes(C, ml.sqrt(D))
        R = ml.ml_mtimes(R, ml.sqrt(D))
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargout, 2)) and ml.ml_bool(ml.ml_eq(_nargin, 1)))):
            varargout = ml.ml_cell((ml.ml_transpose(R),))
        elif ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargout, 2)) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'lower')))):
            varargout = ml.ml_cell((C,))
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargout, 2)) and ml.ml_bool(ml.ml_eq(_nargin, 1)))):
            varargout = ml.ml_cell((ml.ml_transpose(R), p))
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargout, 2)) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'lower')))):
            varargout = ml.ml_cell((C, p))
        return ml.ml_unpack_varargout(varargout, _nargout)
