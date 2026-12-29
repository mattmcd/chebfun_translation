"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def roots(f: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    out = ml.ml_empty()
    r = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        out = ml.ml_empty()
        return out
    if ml.ml_bool(ml.ml_eq(ml.size(ml.ml_getfield(f, 'coeffs'), 2), 1)):
        out = roots_scalar(f, *(varargin[0] if varargin else ()))
    else:
        r = ml.cell(1, ml.size(ml.ml_getfield(f, 'coeffs'), 2))
        g = ml.mat2cell(f)
        for j in ml.ml_iter(ml.ml_colon(1, ml.size(ml.ml_getfield(f, 'coeffs'), 2))):
            r = ml.ml_cell_set(r, roots_scalar(ml.ml_cell_get(g, j), *(varargin[0] if varargin else ())), j)
        mlr = ml.max(ml.cellfun(ml.length, r))
        r = ml.cellfun((lambda mlr=mlr: (lambda x: ml.ml_vertcat(x, ml.ml_nan(ml.ml_sub(mlr, ml.length(x)), 1))))(), r, 'UniformOutput', ml.false)
        out = ml.cell2mat(r)
    return out

def roots_scalar(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    if varargin is not _UNSET:
        varargin = ml.ml_copy(varargin)
    out = ml.ml_empty()
    rho_roots = ml.ml_empty()
    rootsPref = ml.ml_empty()
    def roots_main(c: Any = _UNSET, htol: Any = _UNSET) -> Any:
        nonlocal rho, rho_roots
        if c is not _UNSET:
            c = ml.ml_copy(c)
        r = ml.ml_empty()
        A = ml.ml_empty()
        B = ml.ml_empty()
        TLeft = ml.ml_empty()
        TRight = ml.ml_empty()
        cOld = ml.ml_empty()
        maxEigSize = 50
        TLeft = _PERSIST.get('roots_scalar.roots_main:TLeft', ml.ml_empty())
        TRight = _PERSIST.get('roots_scalar.roots_main:TRight', ml.ml_empty())
        tailMmax = ml.ml_mtimes(ml.ml_mtimes(5, ml.eps), ml.norm(c, 1))
        n = ml.find(ml.ml_gt(ml.abs(c), tailMmax), 1, 'last')
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(n))) and ml.ml_bool(ml.ml_gt(n, 1)))) and ml.ml_bool(ml.ml_lt(n, ml.length(c))))):
            c = ml.ml_get(c, ml.ml_colon(1, n))
        if ml.ml_bool(ml.isempty(n)):
            if ml.ml_bool(ml.ml_getfield(rootsPref, 'zeroFun')):
                r = 0
            else:
                r = ml.ml_empty()
        elif ml.ml_bool(ml.ml_eq(n, 1)):
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.ml_get(c, 1), 0)) and ml.ml_bool(ml.ml_getfield(rootsPref, 'zeroFun')))):
                r = 0
            else:
                r = ml.ml_empty()
        elif ml.ml_bool(ml.ml_eq(n, 2)):
            r = ml.ml_mrdivide(ml.ml_neg(ml.ml_get(c, 1)), ml.ml_get(c, 2))
            if ml.ml_bool(ml.ml_not(ml.ml_getfield(rootsPref, 'all'))):
                if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.abs(ml.imag(r)), htol)) or ml.ml_bool(ml.ml_lt(r, ml.ml_neg(ml.ml_add(1, htol)))))) or ml.ml_bool(ml.ml_gt(r, ml.ml_add(1, htol))))):
                    r = ml.ml_empty()
                else:
                    r = ml.max(ml.min(ml.real(r), 1), ml.ml_neg(1))
        elif ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_getfield(rootsPref, 'recurse'))) or ml.ml_bool(ml.ml_le(n, maxEigSize)))):
            cOld = ml.ml_get(c, ml.ML_COLON)
            c = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(0.5), ml.ml_get(c, ml.ml_colon(1, ml.ml_sub(ml.ml_end(c, 0, 1), 1)))), ml.ml_get(c, ml.ml_end(c, 0, 1)))
            c = ml.ml_set_cow(c, ml.ml_add(ml.ml_get(c, ml.ml_sub(ml.ml_end(c, 0, 1), 1)), 0.5), ml.ml_sub(ml.ml_end(c, 0, 1), 1))
            oh = ml.ml_mtimes(0.5, ml.ones(ml.ml_sub(ml.length(c), 1), 1))
            A = ml.ml_add(ml.diag(oh, 1), ml.diag(oh, ml.ml_neg(1)))
            A = ml.ml_set_cow(A, 1, ml.ml_sub(ml.ml_end(A, 0, 2), 1), ml.ml_end(A, 1, 2))
            A = ml.ml_set_cow(A, ml.flipud(c), ml.ML_COLON, 1)
            if ml.ml_bool((ml.ml_bool(ml.isfield(rootsPref, 'qz')) and ml.ml_bool(ml.ml_getfield(rootsPref, 'qz')))):
                B = ml.eye(ml.size(A))
                cOld = ml.ml_mrdivide(cOld, ml.norm(cOld, ml.inf))
                B = ml.ml_set_cow(B, ml.ml_get(cOld, ml.ml_end(cOld, 0, 1)), 1, 1)
                cOld = ml.ml_mtimes(ml.ml_neg(0.5), ml.ml_get(cOld, ml.ml_colon(1, ml.ml_sub(ml.ml_end(cOld, 0, 1), 1))))
                cOld = ml.ml_set_cow(cOld, ml.ml_add(ml.ml_get(cOld, ml.ml_sub(ml.ml_end(cOld, 0, 1), 1)), ml.ml_mtimes(0.5, ml.ml_get(B, 1, 1))), ml.ml_sub(ml.ml_end(cOld, 0, 1), 1))
                A = ml.ml_set_cow(A, ml.flipud(cOld), ml.ML_COLON, 1)
                r = ml.eig(A, B)
            else:
                r = ml.eig(A)
            if ml.ml_bool(ml.ml_not(ml.ml_getfield(rootsPref, 'all'))):
                mask = ml.ml_lt(ml.abs(ml.imag(r)), htol)
                r = ml.real(ml.ml_get(r, mask))
                r = ml.sort(ml.ml_get(r, ml.ml_le(ml.abs(r), ml.ml_add(1, htol))))
                if ml.ml_bool(ml.ml_not(ml.isempty(r))):
                    r = ml.ml_set_cow(r, ml.max(ml.ml_get(r, 1), ml.ml_neg(1)), 1)
                    r = ml.ml_set_cow(r, ml.min(ml.ml_get(r, ml.ml_end(r, 0, 1)), 1), ml.ml_end(r, 0, 1))
            elif ml.ml_bool(ml.ml_getfield(rootsPref, 'prune')):
                rho = ml.ml_mpower(ml.sqrt(ml.eps), ml.ml_mrdivide(ml.ml_neg(1), n))
                rho_roots = ml.abs(ml.ml_add(r, ml.sqrt(ml.ml_sub(ml.ml_power(r, 2), 1))))
                rho_roots = ml.ml_set_cow(rho_roots, ml.ml_rdivide(1, ml.ml_get(rho_roots, ml.ml_lt(rho_roots, 1))), ml.ml_lt(rho_roots, 1))
                r = ml.ml_get(r, ml.ml_le(rho_roots, rho))
        elif ml.ml_bool(ml.ml_le(n, 513)):
            if ml.ml_bool(ml.isempty(TLeft)):
                x = chebptsAB(513, ml.ml_horzcat(ml.ml_neg(1), splitPoint))
                TLeft = ml.ones(513)
                _PERSIST['roots_scalar.roots_main:TLeft'] = TLeft
                TLeft = ml.ml_set_cow(TLeft, x, ml.ML_COLON, 2)
                _PERSIST['roots_scalar.roots_main:TLeft'] = TLeft
                for k in ml.ml_iter(ml.ml_colon(3, 513)):
                    TLeft = ml.ml_set_cow(TLeft, ml.ml_sub(ml.ml_times(ml.ml_mtimes(2, x), ml.ml_get(TLeft, ml.ML_COLON, ml.ml_sub(k, 1))), ml.ml_get(TLeft, ml.ML_COLON, ml.ml_sub(k, 2))), ml.ML_COLON, k)
                    _PERSIST['roots_scalar.roots_main:TLeft'] = TLeft
                TLeft = ml.ml_vertcat(ml.ml_get(TLeft, ml.ml_colon(513, 2, ml.ml_neg(1)), ml.ML_COLON), ml.ml_get(TLeft, ml.ml_colon(1, 512), ml.ML_COLON))
                _PERSIST['roots_scalar.roots_main:TLeft'] = TLeft
                TLeft = ml.real(ml.ml_mrdivide(ml.fft(TLeft), 512))
                _PERSIST['roots_scalar.roots_main:TLeft'] = TLeft
                TLeft = ml.triu(ml.ml_vertcat(ml.ml_mtimes(0.5, ml.ml_get(TLeft, 1, ml.ML_COLON)), ml.ml_get(TLeft, ml.ml_colon(2, 512), ml.ML_COLON), ml.ml_mtimes(0.5, ml.ml_get(TLeft, 513, ml.ML_COLON))))
                _PERSIST['roots_scalar.roots_main:TLeft'] = TLeft
                x = chebptsAB(513, ml.ml_horzcat(splitPoint, 1))
                TRight = ml.ones(513)
                _PERSIST['roots_scalar.roots_main:TRight'] = TRight
                TRight = ml.ml_set_cow(TRight, x, ml.ML_COLON, 2)
                _PERSIST['roots_scalar.roots_main:TRight'] = TRight
                for k in ml.ml_iter(ml.ml_colon(3, 513)):
                    TRight = ml.ml_set_cow(TRight, ml.ml_sub(ml.ml_times(ml.ml_mtimes(2, x), ml.ml_get(TRight, ml.ML_COLON, ml.ml_sub(k, 1))), ml.ml_get(TRight, ml.ML_COLON, ml.ml_sub(k, 2))), ml.ML_COLON, k)
                    _PERSIST['roots_scalar.roots_main:TRight'] = TRight
                TRight = ml.ml_vertcat(ml.ml_get(TRight, ml.ml_colon(513, 2, ml.ml_neg(1)), ml.ML_COLON), ml.ml_get(TRight, ml.ml_colon(1, 512), ml.ML_COLON))
                _PERSIST['roots_scalar.roots_main:TRight'] = TRight
                TRight = ml.real(ml.ml_mrdivide(ml.fft(TRight), 512))
                _PERSIST['roots_scalar.roots_main:TRight'] = TRight
                TRight = ml.triu(ml.ml_vertcat(ml.ml_mtimes(0.5, ml.ml_get(TRight, 1, ml.ML_COLON)), ml.ml_get(TRight, ml.ml_colon(2, 512), ml.ML_COLON), ml.ml_mtimes(0.5, ml.ml_get(TRight, 513, ml.ML_COLON))))
                _PERSIST['roots_scalar.roots_main:TRight'] = TRight
            cLeft = ml.ml_mtimes(ml.ml_get(TLeft, ml.ml_colon(1, n), ml.ml_colon(1, n)), c)
            cRight = ml.ml_mtimes(ml.ml_get(TRight, ml.ml_colon(1, n), ml.ml_colon(1, n)), c)
            rLeft = roots_main(cLeft, ml.ml_mtimes(2, htol))
            rRight = roots_main(cRight, ml.ml_mtimes(2, htol))
            r = ml.ml_vertcat(ml.ml_add(ml.ml_mrdivide(ml.ml_sub(splitPoint, 1), 2), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_add(splitPoint, 1), 2), rLeft)), ml.ml_add(ml.ml_mrdivide(ml.ml_add(splitPoint, 1), 2), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(1, splitPoint), 2), rRight)))
        else:
            xLeft = chebptsAB(n, ml.ml_horzcat(ml.ml_neg(1), splitPoint))
            xRight = chebptsAB(n, ml.ml_horzcat(splitPoint, 1))
            if ml.ml_bool(ml.ml_le(n, 4000)):
                v = chebtech.clenshaw(ml.ml_vertcat(xLeft, xRight), c)
            else:
                v = chebfun.ndct(ml.ml_vertcat(xLeft, xRight), c)
            cLeft = chebtech2.vals2coeffs(ml.ml_get(v, ml.ml_colon(1, n)))
            cRight = chebtech2.vals2coeffs(ml.ml_get(v, ml.ml_colon(ml.ml_add(n, 1), ml.ml_end(v, 0, 1))))
            rLeft = roots_main(cLeft, ml.ml_mtimes(2, htol))
            rRight = roots_main(cRight, ml.ml_mtimes(2, htol))
            r = ml.ml_vertcat(ml.ml_add(ml.ml_mrdivide(ml.ml_sub(splitPoint, 1), 2), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_add(splitPoint, 1), 2), rLeft)), ml.ml_add(ml.ml_mrdivide(ml.ml_add(splitPoint, 1), 2), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(1, splitPoint), 2), rRight)))
        return r

    rootsPref = ml.struct('all', 0, 'recurse', 1, 'prune', 0, 'zeroFun', 1, 'qz', 0, 'filter', ml.ml_empty())
    splitPoint = ml.ml_neg(0.004849834917525)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 1)) and ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'struct')))):
        rootsPref = ml.ml_cell_get(varargin, 1)
        varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
    j = 1
    while ml.ml_bool(ml.ml_lt(j, ml.length(varargin))):
        if ml.ml_bool((ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, j), 'complex')) and ml.ml_bool(ml.ml_cell_get(varargin, ml.ml_add(j, 1))))):
            rootsPref = ml.ml_setfield(rootsPref, 'prune', ml.true)
            rootsPref = ml.ml_setfield(rootsPref, 'all', ml.true)
            j = ml.ml_add(j, 2)
        elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, j), 'all')):
            rootsPref = ml.ml_setfield(rootsPref, 'all', ml.ml_cell_get(varargin, ml.ml_add(j, 1)))
        elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, j), 'recurse')):
            rootsPref = ml.ml_setfield(rootsPref, 'recurse', ml.ml_cell_get(varargin, ml.ml_add(j, 1)))
            j = ml.ml_add(j, 2)
        elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, j), 'prune')):
            rootsPref = ml.ml_setfield(rootsPref, 'prune', ml.ml_cell_get(varargin, ml.ml_add(j, 1)))
            j = ml.ml_add(j, 2)
        elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, j), 'zeroFun')):
            rootsPref = ml.ml_setfield(rootsPref, 'zeroFun', ml.ml_cell_get(varargin, ml.ml_add(j, 1)))
            j = ml.ml_add(j, 2)
        elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, j), 'qz')):
            rootsPref = ml.ml_setfield(rootsPref, 'qz', ml.ml_cell_get(varargin, ml.ml_add(j, 1)))
            j = ml.ml_add(j, 2)
        elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, j), 'filter')):
            rootsPref = ml.ml_setfield(rootsPref, 'filter', ml.ml_cell_get(varargin, ml.ml_add(j, 1)))
            j = ml.ml_add(j, 2)
        else:
            j = ml.ml_add(j, 1)
    if ml.ml_bool(ml.ml_eq(ml.length(f), 1)):
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(f, 'coeffs', False), 1), 0)) and ml.ml_bool(ml.ml_getfield(rootsPref, 'zeroFun')))):
            out = 0
        else:
            out = ml.ml_empty()
        return out
    c = ml.ml_mrdivide(ml.ml_getfield(f, 'coeffs'), ml.ml_dispatch('vscale', f))
    r = roots_main(c, ml.ml_mtimes(100, ml.eps))
    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(rootsPref, 'filter')))):
        r = ml.sort(r, 'ascend')
        r = rootsPref.filter(r, f)
    if ml.ml_bool((ml.ml_bool(ml.ml_getfield(rootsPref, 'prune')) and ml.ml_bool(ml.ml_not(ml.ml_getfield(rootsPref, 'recurse'))))):
        rho = ml.ml_mpower(ml.sqrt(ml.eps), ml.ml_mrdivide(ml.ml_neg(1), ml.length(f)))
        rho_roots = ml.abs(ml.ml_add(r, ml.sqrt(ml.ml_sub(ml.ml_power(r, 2), 1))))
        rho_roots = ml.ml_set_cow(rho_roots, ml.ml_rdivide(1, ml.ml_get(rho_roots, ml.ml_lt(rho_roots, 1))), ml.ml_lt(rho_roots, 1))
        out = ml.ml_get(r, ml.ml_le(rho_roots, rho))
    else:
        out = r
    return out

def chebptsAB(n: Any = _UNSET, ab: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    a = ml.ml_get(ab, 1)
    b = ml.ml_get(ab, 2)
    x = chebtech2.chebpts(n)
    y = ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(b, ml.ml_add(x, 1)), 2), ml.ml_mrdivide(ml.ml_mtimes(a, ml.ml_sub(1, x)), 2))
    return y
