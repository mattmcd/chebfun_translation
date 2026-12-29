"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/trigpade.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def trigpade(f: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell_set(varargout, f, 1)
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('isPeriodicTech', f))):
            ml.error('CHEBFUN:CHEBFUN:trigpade:trig', 'Input chebfun F must have a periodic representation')
        dom = ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)))
        coeffs = ml.ml_dispatch('trigcoeffs', f)
        N = ml.ml_mrdivide(ml.ml_sub(ml.length(coeffs), 1), 2)
        if ml.ml_bool(ml.ml_ne(N, ml.round(N))):
            ml.error('c must have odd length')
        tol = ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.norm(coeffs, ml.inf))
        if ml.ml_bool(ml.ml_eq(n, 0)):
            if ml.ml_bool(ml.ml_ge(m, N)):
                p = f
            else:
                p = chebfun(ml.ml_get(coeffs, ml.ml_colon(ml.ml_sub(ml.ml_add(N, 1), m), ml.ml_add(ml.ml_add(N, 1), m))), dom, 'trig')
            q = chebfun(1, dom, 'trig')
            r_h = (lambda p=p: (lambda x: ml.feval(p, x)))()
            tn_p = ml.ml_mrdivide(p, 2)
            tn_m = ml.ml_mrdivide(p, 2)
            td_p = q
            td_m = q
        else:
            _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6 = ml.ml_call_nargout(7, trig_pade, coeffs, m, n, N, dom, tol)
            p = _out_0
            q = _out_1
            r_h = _out_2
            tn_p = _out_3
            td_p = _out_4
            tn_m = _out_5
            td_m = _out_6
        outArgs = ml.ml_cell((p, q, r_h, tn_p, td_p, tn_m, td_m))
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell_set(varargout, r_h, 1)
        elif ml.ml_bool(ml.ml_le(_nargout, 7)):
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(ml.ml_nargout_count(_cell_idx), ml.ml_cell_get, outArgs, ml.ml_colon(1, _nargout)), _cell_idx)
        else:
            ml.error('CHEBFUN:CHEBFUN:trigpade:nargout', 'Incorrect number of output arguments.')
        return ml.ml_unpack_varargout(varargout, _nargout)

def trig_pade(coeffs: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, N: Any = _UNSET, dom: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        q = ml.ml_empty()
        r_h = ml.ml_empty()
        tn_p = ml.ml_empty()
        td_p = ml.ml_empty()
        tn_m = ml.ml_empty()
        td_m = ml.ml_empty()
        d = ml.ml_sub(ml.ml_mtimes(2, ml.max(ml.ml_horzcat(m, n))), N)
        if ml.ml_bool(ml.ml_gt(d, 0)):
            coeffs = ml.ml_vertcat(ml.zeros(d, 1), coeffs, ml.zeros(d, 1))
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, laurent_pade, coeffs, m, n)
        ap = _out_0
        bp = _out_1
        am = _out_2
        bm = _out_3
        tn_p = chebfun(ap, dom, 'coeffs', 'trig')
        td_p = chebfun(bp, dom, 'coeffs', 'trig')
        tn_m = chebfun(am, dom, 'coeffs', 'trig')
        td_m = chebfun(bm, dom, 'coeffs', 'trig')
        L = ml.ml_mrdivide(ml.ml_sub(ml.max(ml.ml_horzcat(ml.length(am), ml.length(ap), ml.length(bm), ml.length(bp))), 1), 2)
        am = ml.ml_vertcat(ml.zeros(ml.ml_sub(L, ml.ml_mrdivide(ml.ml_sub(ml.length(am), 1), 2)), 1), am, ml.zeros(ml.ml_sub(L, ml.ml_mrdivide(ml.ml_sub(ml.length(am), 1), 2)), 1))
        bm = ml.ml_vertcat(ml.zeros(ml.ml_sub(L, ml.ml_mrdivide(ml.ml_sub(ml.length(bm), 1), 2)), 1), bm, ml.zeros(ml.ml_sub(L, ml.ml_mrdivide(ml.ml_sub(ml.length(bm), 1), 2)), 1))
        ap = ml.ml_vertcat(ml.zeros(ml.ml_sub(L, ml.ml_mrdivide(ml.ml_sub(ml.length(ap), 1), 2)), 1), ap, ml.zeros(ml.ml_sub(L, ml.ml_mrdivide(ml.ml_sub(ml.length(ap), 1), 2)), 1))
        bp = ml.ml_vertcat(ml.zeros(ml.ml_sub(L, ml.ml_mrdivide(ml.ml_sub(ml.length(bp), 1), 2)), 1), bp, ml.zeros(ml.ml_sub(L, ml.ml_mrdivide(ml.ml_sub(ml.length(bp), 1), 2)), 1))
        if ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(ml.ml_horzcat(ml.length(am), ml.length(ap), ml.length(bm), ml.length(bp)), ml.ml_add(ml.ml_mtimes(2, L), 1))))):
            ml.error('all vectors of coefficients should be of same length')
        pk = ml.ml_add(ml.conv(ap, bm), ml.conv(am, bp))
        qk = ml.conv(bm, bp)
        pk = chop_coeffs(pk, tol)
        qk = chop_coeffs(qk, tol)
        p = chebfun(pk, dom, 'coeffs', 'trig')
        q = chebfun(qk, dom, 'coeffs', 'trig')
        p = ml.ml_dispatch('simplify', p)
        q = ml.ml_dispatch('simplify', q)
        r_h = (lambda p=p, q=q: (lambda t: ml.ml_rdivide(ml.feval(p, t), ml.feval(q, t))))()
        if ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(coeffs, ml.conj(ml.flipud(coeffs))), ml.inf), tol)):
            if ml.ml_bool(ml.ml_gt(ml.norm(ml.imag(ml.ml_rdivide(p, q))), tol)):
                ml.warning('CHEBFUN:CHEBFUN:trigpade:imag', 'imaginary part not negligible.')
            else:
                p = ml.real(p)
                q = ml.real(q)
                r_h = (lambda p=p, q=q: (lambda t: ml.ml_rdivide(ml.feval(p, t), ml.feval(q, t))))()
        return ml.ml_return_n(_nargout, p, q, r_h, tn_p, td_p, tn_m, td_m)

def laurent_pade(c: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (c, m, n, tol) if _a is not _UNSET])
        ap = ml.ml_empty()
        bp = ml.ml_empty()
        am = ml.ml_empty()
        bm = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 4)):
            tol = ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.norm(c, ml.inf))
        c = ml.ml_get(c, ml.ML_COLON)
        N = ml.ml_mrdivide(ml.ml_sub(ml.length(c), 1), 2)
        if ml.ml_bool(ml.ml_eq(n, 0)):
            bp = 1
            bm = 1
            ap = ml.ml_get(c, ml.ml_colon(ml.ml_add(N, 1), ml.ml_add(ml.ml_add(N, 1), m)))
            am = ml.ml_get(c, ml.ml_colon(ml.ml_add(N, 1), ml.ml_sub(ml.ml_add(N, 1), m), ml.ml_neg(1)))
            ap = ml.ml_set_cow(ap, ml.ml_mrdivide(ml.ml_get(ap, 1), 2), 1)
            am = ml.ml_set_cow(am, ml.ml_mrdivide(ml.ml_get(am, 1), 2), 1)
            ap = ml.ml_vertcat(ml.zeros(ml.ml_sub(ml.length(ap), 1), 1), ap)
            am = ml.ml_vertcat(ml.zeros(ml.ml_sub(ml.length(am), 1), 1), am)
            return ml.ml_return_n(_nargout, ap, bp, am, bm)
        _out_0, _out_1 = ml.ml_call_nargout(2, laurent_approx, c, m, n, N, tol)
        ap = _out_0
        bp = _out_1
        c_rev = ml.flipud(c)
        if ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(c, ml.conj(c_rev)), ml.inf), ml.ml_mtimes(10, tol))):
            am = ml.conj(ap)
            bm = ml.conj(bp)
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, laurent_approx, c_rev, m, n, N, tol)
            am = _out_0
            bm = _out_1
        ap = ml.ml_vertcat(ml.zeros(ml.ml_sub(ml.length(ap), 1), 1), ap)
        bp = ml.ml_vertcat(ml.zeros(ml.ml_sub(ml.length(bp), 1), 1), bp)
        am = ml.ml_vertcat(ml.zeros(ml.ml_sub(ml.length(am), 1), 1), am)
        am = ml.flipud(am)
        bm = ml.ml_vertcat(ml.zeros(ml.ml_sub(ml.length(bm), 1), 1), bm)
        bm = ml.flipud(bm)
        return ml.ml_return_n(_nargout, ap, bp, am, bm)

def laurent_approx(c: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, N: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        a = ml.ml_empty()
        b = ml.ml_empty()
        col = ml.ml_empty()
        col = ml.ml_get(c, ml.ml_colon(ml.ml_add(ml.ml_add(m, 1), ml.ml_add(N, 1)), ml.ml_add(ml.ml_add(m, n), ml.ml_add(N, 1))))
        row = ml.ml_get(c, ml.ml_colon(ml.ml_add(ml.ml_add(m, 1), ml.ml_add(N, 1)), ml.ml_add(ml.ml_sub(ml.ml_add(m, 1), n), ml.ml_add(N, 1)), ml.ml_neg(1)))
        C = ml.toeplitz(col, row)
        b = ml.null(C)
        if ml.ml_bool(ml.ml_gt(ml.size(b, 2), 1)):
            b = ml.ml_get(b, ml.ML_COLON, 1)
        if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_get(b, 1)), tol)):
            ml.error('CHEBFUN:TRIGPADE:laurent_approx', 'denominator zero at the origin detected')
        else:
            b = ml.ml_mrdivide(b, ml.ml_get(b, 1))
        M = ml.max(ml.ml_horzcat(m, n))
        col = ml.ml_get(c, ml.ml_colon(ml.ml_add(0, ml.ml_add(N, 1)), ml.ml_add(M, ml.ml_add(N, 1))))
        col = ml.ml_set_cow(col, ml.ml_mrdivide(ml.ml_get(col, 1), 2), 1)
        C = ml.toeplitz(col, col)
        C = ml.tril(C)
        bb = ml.ml_vertcat(b, ml.zeros(ml.ml_sub(ml.ml_add(M, 1), ml.length(b)), 1))
        a = ml.ml_mtimes(C, bb)
        return ml.ml_return_n(_nargout, a, b)

def chop_coeffs(c: Any = _UNSET, tol: Any = _UNSET) -> Any:
    a = ml.ml_empty()
    mid = ml.ml_mrdivide(ml.ml_add(ml.length(c), 1), 2)
    nm = ml.ml_sub(mid, ml.find(ml.ml_gt(ml.abs(c), tol), 1, 'first'))
    np = ml.ml_sub(ml.find(ml.ml_gt(ml.abs(c), tol), 1, 'last'), mid)
    nn = ml.max(ml.ml_horzcat(nm, np))
    a = ml.ml_get(c, ml.ml_colon(ml.ml_sub(mid, nn), ml.ml_add(mid, nn)))
    return a
