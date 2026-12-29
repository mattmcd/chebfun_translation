"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/solvepde.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def solvepde(N: Any = _UNSET, f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (N, f) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    u = ml.ml_empty()
    if ml.ml_bool(ml.isa(f, 'chebfun')):
        f = (lambda f=f: ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_get(f, x), ml.ml_mtimes(0, y))), '@(x,y)f(x)+0*y'))()
        ml.warning('CHEBFUN:CHEBOP2:solvepde:rhs', 'Univariate righthand side.')
    if ml.ml_bool(ml.isa(f, 'double')):
        f = (lambda f=f: ml.ml_anon((lambda x, y: ml.ml_add(f, ml.ml_mtimes(0, x))), '@(x,y)f+0*x'))()
    rect = ml.ml_getfield(N, 'domain')
    f = chebfun2(f, rect)
    pref = chebfunpref()
    tol = ml.max(ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'), 1e-14)
    maxDiscretise_x = ml.ml_mtimes(2, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'maxRank'))
    maxDiscretise_y = maxDiscretise_x
    minsample = 9
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 3)) and ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'double')))):
        m = ml.ml_cell_get(varargin, 1)
        n = m
        adaptive_x = 0
        adaptive_y = 0
        maxDiscretise_x = ml.ml_add(n, 1)
        maxDiscretise_y = ml.ml_add(m, 1)
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 4)) and ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'double')))) and ml.ml_bool(ml.ml_not(ml.isinf(ml.ml_cell_get(varargin, 1)))))) and ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 2), 'double')))) and ml.ml_bool(ml.ml_not(ml.isinf(ml.ml_cell_get(varargin, 2)))))):
        m = ml.ml_cell_get(varargin, 1)
        n = ml.ml_cell_get(varargin, 2)
        adaptive_x = 0
        adaptive_y = 0
        maxDiscretise_x = ml.ml_add(n, 1)
        maxDiscretise_y = ml.ml_add(m, 1)
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 4)) and ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'double')))) and ml.ml_bool(ml.ml_not(ml.isinf(ml.ml_cell_get(varargin, 1)))))) and ml.ml_bool(ml.isinf(ml.ml_cell_get(varargin, 2))))):
        m = ml.ml_cell_get(varargin, 1)
        n = minsample
        adaptive_x = 1
        adaptive_y = 0
        maxDiscretise_y = ml.ml_add(m, 1)
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 4)) and ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 2), 'double')))) and ml.ml_bool(ml.ml_not(ml.isinf(ml.ml_cell_get(varargin, 2)))))) and ml.ml_bool(ml.isinf(ml.ml_cell_get(varargin, 1))))):
        n = ml.ml_cell_get(varargin, 2)
        m = minsample
        adaptive_x = 0
        adaptive_y = 1
        maxDiscretise_x = ml.ml_add(n, 1)
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) or ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 4)) and ml.ml_bool(ml.isinf(ml.ml_cell_get(varargin, 2))))) and ml.ml_bool(ml.isinf(ml.ml_cell_get(varargin, 1))))))):
        n = minsample
        m = minsample
        adaptive_x = 1
        adaptive_y = 1
    else:
        ml.error('CHEBFUN:CHEBOP2:solvepde:syntax', 'Unrecognized input syntax.')
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(ml.round(n), n)), 0)) or ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(ml.round(m), m)), 0)))):
        ml.error('CHEBFUN:CHEBOP2:solvepde:discSize', 'Discretization size should be an integer.')
    Resolved_x = 0
    Resolved_y = 0
    Resolved = ml.ml_and(Resolved_x, Resolved_y)
    bctype = chebop2.checkBC(N, 2, 2)
    while ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(Resolved)) and ml.ml_bool(ml.ml_lt(m, maxDiscretise_y)))) and ml.ml_bool(ml.ml_lt(n, maxDiscretise_x)))):
        X = chebop2.denseSolve(N, f, m, n)
        old_m = m
        old_n = n
        if ml.ml_bool(adaptive_y):
            _out_0, _out_1 = ml.ml_call_nargout(2, resolveCheck, ml.ml_transpose(X), old_m, old_n, tol, ml.ml_getfield(N, 'lbc'), ml.ml_getfield(N, 'rbc'), bctype)
            Resolved_y = _out_0
            m = _out_1
        else:
            Resolved_y = 1
        if ml.ml_bool(adaptive_x):
            _out_0, _out_1 = ml.ml_call_nargout(2, resolveCheck, X, old_n, old_m, tol, ml.ml_getfield(N, 'dbc'), ml.ml_getfield(N, 'ubc'), bctype)
            Resolved_x = _out_0
            n = _out_1
        else:
            Resolved_x = 1
        tol = updateTolerance(tol, m, n)
        Resolved = ml.ml_and(Resolved_x, Resolved_y)
        if ml.ml_bool(ml.any(ml.ml_or(ml.isnan(ml.ml_get(X, ml.ML_COLON)), ml.isinf(ml.ml_get(X, ml.ML_COLON))))):
            ml.error('CHEBFUN:CHEBOP2:solvepde:nanInf', 'Nonunique solution to PDE.')
    if ml.ml_bool((ml.ml_bool(ml.ml_ge(m, maxDiscretise_y)) or ml.ml_bool(ml.ml_ge(n, maxDiscretise_x)))):
        ml.warning('CHEBFUN:CHEBOP2:solvepde:maxDisc', 'Maximum discretization reached. Solution may not be accurate.')
    X = cutTrailingCoefficients(X)
    u = chebfun2(X, rect, 'coeffs')
    return u

def resolveCheck(coeffs: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, tol: Any = _UNSET, lbc: Any = _UNSET, rbc: Any = _UNSET, bctype: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        Resolved = ml.ml_empty()
        newDisc = ml.ml_empty()
        tail = ml.max(ml.abs(ml.ml_get(coeffs, ml.ML_COLON, ml.ml_colon(ml.ml_sub(ml.ml_end(coeffs, 1, 2), 8), ml.ml_end(coeffs, 1, 2)))))
        Resolved = ml.all(ml.ml_lt(tail, ml.ml_mtimes(ml.ml_mtimes(20, m), tol)))
        if ml.ml_bool(ml.ml_eq(bctype, 1)):
            lval = ml.ml_mtimes(ml.ml_power(ml.ml_neg(1), ml.ml_colon(0, ml.ml_sub(n, 1))), coeffs)
            lbc_cfs = ml.chebcoeffs(lbc, m)
            rval = ml.ml_mtimes(ml.ones(1, n), coeffs)
            rbc_cfs = ml.chebcoeffs(rbc, m)
            Resolved = ml.ml_and(ml.ml_and(Resolved, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_ctranspose(lval), lbc_cfs)), tol)), ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_ctranspose(rval), rbc_cfs)), tol))
        if ml.ml_bool(ml.ml_not(Resolved)):
            newDisc = ml.ml_add(ml.ml_mpower(2, ml.ml_add(ml.floor(ml.log2(m)), 1)), 1)
        else:
            newDisc = m
        return ml.ml_return_n(_nargout, Resolved, newDisc)

def updateTolerance(tol: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.ml_gt(ml.max(m, n), 250)):
        tol = ml.max(tol, 1e-11)
    return tol

def cutTrailingCoefficients(X: Any = _UNSET) -> Any:
    return X
