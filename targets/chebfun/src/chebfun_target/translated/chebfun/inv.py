"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/inv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def inv(f: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    g = ml.ml_empty()
    if ml.ml_bool(ml.ml_gt(ml.ml_dispatch('numColumns', f), 1)):
        ml.error('CHEBFUN:CHEBFUN:inv:noquasi', 'INV does not support array-valued CHEBFUN objects or quasimatrices.')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, parseInputs, f, *(varargin[0] if varargin else ()))
    tol = _out_0
    opts = _out_1
    pref = _out_2
    if ml.ml_bool(ml.ml_getfield(opts, 'monoCheck')):
        fp = ml.diff(f)
        doMonoCheck(f, fp, tol, ml.ml_getfield(pref, 'splitting'))
    else:
        fp = ml.ml_empty()
    gEnds = ml.ml_transpose(ml.minandmax(f))
    fBreaks = ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_colon(2, ml.ml_sub(ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1), 1)))
    gBreaksL = ml.feval(f, fBreaks, 'left')
    gBreaksR = ml.feval(f, fBreaks, 'right')
    gBreaks = chebfun.tolUnion(gBreaksL, gBreaksR)
    gDomain = chebfun.tolUnion(gEnds, gBreaks)
    if ml.ml_bool(ml.ml_eq(ml.ml_getfield(opts, 'algorithm'), 1)):
        g = chebfun((lambda f=f, tol=tol: (lambda x: fInverseRoots(f, x, tol)))(), gDomain, pref, 'noVectorCheck')
    elif ml.ml_bool(ml.ml_eq(ml.ml_getfield(opts, 'algorithm'), 2)):
        g = chebfun((lambda f=f, fp=fp, tol=tol: (lambda x: fInverseNewton(f, fp, x, tol)))(), gDomain, pref, 'noVectorCheck')
    elif ml.ml_bool(ml.ml_eq(ml.ml_getfield(opts, 'algorithm'), 3)):
        g = chebfun((lambda f=f: (lambda x: fInverseBisection(f, x)))(), gDomain, pref, 'noVectorCheck')
    elif ml.ml_bool(ml.ml_eq(ml.ml_getfield(opts, 'algorithm'), 4)):
        g = chebfun((lambda f=f: (lambda x: fInverseRegulaFalsi(f, x)))(), gDomain, pref, 'noVectorCheck')
    elif ml.ml_bool(ml.ml_eq(ml.ml_getfield(opts, 'algorithm'), 5)):
        g = chebfun((lambda f=f: (lambda x: fInverseIllinois(f, x)))(), gDomain, pref, 'noVectorCheck')
    elif ml.ml_bool(ml.ml_eq(ml.ml_getfield(opts, 'algorithm'), 6)):
        g = chebfun((lambda f=f: (lambda x: fInverseBrent(f, x)))(), gDomain, pref, 'noVectorCheck')
    else:
        ml.error('CHEBFUN:CHEBFUN:inv:algorithm', 'Invalid algorithm selected.')
    if ml.ml_bool(ml.ml_getfield(opts, 'rangeCheck')):
        g = adjustRange(g, ml.ml_getfield(f, 'domain'))
    return g

def parseInputs(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        tol = ml.ml_empty()
        opts = ml.ml_empty()
        pref = ml.ml_empty()
        tol = ml.eps
        opts = ml.ml_setfield(opts, 'monoCheck', ml.false)
        opts = ml.ml_setfield(opts, 'rangeCheck', ml.false)
        opts = ml.ml_setfield(opts, 'algorithm', 6)
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 1)) and ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'chebfunpref')))):
            pref = ml.ml_cell_get(varargin, 1)
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
        else:
            pref = chebfunpref()
        while ml.ml_bool(ml.ml_gt(ml.numel(varargin), 1)):
            if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'splitting')):
                pref = ml.ml_setfield(pref, 'splitting', checkOnOff(ml.ml_cell_get(varargin, 2)))
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'eps')):
                tol = ml.ml_cell_get(varargin, 2)
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'monocheck')):
                opts = ml.ml_setfield(opts, 'monoCheck', checkOnOff(ml.ml_cell_get(varargin, 2)))
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'rangecheck')):
                opts = ml.ml_setfield(opts, 'rangeCheck', checkOnOff(ml.ml_cell_get(varargin, 2)))
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'algorithm')):
                if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 2), 'roots')):
                    opts = ml.ml_setfield(opts, 'algorithm', 1)
                elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 2), 'newton')):
                    opts = ml.ml_setfield(opts, 'algorithm', 2)
                elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 2), 'bisection')):
                    opts = ml.ml_setfield(opts, 'algorithm', 3)
                elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 2), 'regulafalsi')):
                    opts = ml.ml_setfield(opts, 'algorithm', 4)
                elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 2), 'illinois')):
                    opts = ml.ml_setfield(opts, 'algorithm', 5)
                elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 2), 'brent')):
                    opts = ml.ml_setfield(opts, 'algorithm', 6)
                else:
                    ml.error('CHEBFUN:CHEBFUN:inv:badAlgo', "Unrecognized value for 'algorithm' input.")
            else:
                ml.error('CHEBFUN:CHEBFUN:inv:inputs', ml.ml_horzcat(ml.ml_cell_get(varargin, 1), ' is an unrecognised input to INV().'))
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_colon(1, 2))
        if ml.ml_bool(ml.ml_eq(ml.ml_getfield(opts, 'algorithm'), 2)):
            _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'refinementFunction', 'resampling')
            pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'chebfuneps', tol)
        pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'minSamples', ml.length(f))
        pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'sampleTest', 0)
        pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
        return ml.ml_return_n(_nargout, tol, opts, pref)

def checkOnOff(value: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.ischar(value)):
        if ml.ml_bool(ml.strcmpi(value, 'on')):
            value = ml.true
        elif ml.ml_bool(ml.strcmpi(value, 'off')):
            value = ml.false
    else:
        value = ml.logical(value)
    return value

def doMonoCheck(f: Any = _UNSET, fp: Any = _UNSET, tol: Any = _UNSET, splitYesNo: Any = _UNSET) -> Any:
    endtest = ml.ml_empty()
    tPoints = ml.roots(fp)
    if ml.ml_bool(ml.ml_not(ml.isempty(tPoints))):
        endtest = ml.zeros(ml.length(tPoints), 1)
        for k in ml.ml_iter(ml.ml_colon(1, ml.length(tPoints))):
            endtest = ml.ml_set_cow(endtest, ml.min(ml.abs(ml.ml_sub(ml.ml_get(tPoints, k), ml.ml_getfield(f, 'domain')))), k)
        if ml.ml_bool(ml.any(ml.ml_gt(endtest, ml.ml_mtimes(ml.ml_mtimes(100, ml.abs(ml.feval(f, tPoints))), tol)))):
            ml.error('CHEBFUN:CHEBFUN:inv:doMonoCheck:notMonotonic', 'F must be monotonic on its domain.')
        elif ml.ml_bool(ml.ml_not(splitYesNo)):
            ml.warning('CHEBFUN:CHEBFUN:inv:doMonoCheck:singularEndpoints', ml.ml_horzcat('F is monotonic, but its inverse has singular endpoints. ', 'Enabling breakpoint detection is advised.'))
    return None

def adjustRange(g: Any = _UNSET, fDomain: Any = _UNSET) -> Any:
    x = chebfun((lambda x: x), ml.ml_getfield(g, 'domain'))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, g)
    gRange = _out_0
    gx = _out_1
    g = ml.ml_add(ml.ml_add(g, ml.ml_mrdivide(ml.ml_mtimes(ml.ml_sub(ml.ml_get(gx, 2), x), ml.ml_sub(ml.ml_get(fDomain, 1), ml.ml_get(gRange, 1))), ml.diff(gx))), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_sub(x, ml.ml_get(gx, 1)), ml.ml_sub(ml.ml_get(fDomain, ml.ml_end(fDomain, 0, 1)), ml.ml_get(gRange, 2))), ml.diff(gx)))
    return g

def fInverseRoots(f: Any = _UNSET, x: Any = _UNSET, tol: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    y = ml.zeros(ml.length(x), 1)
    for j in ml.ml_iter(ml.ml_colon(1, ml.length(x))):
        temp = ml.roots(ml.ml_sub(f, ml.ml_get(x, j)))
        if ml.ml_bool(ml.ml_ne(ml.length(temp), 1)):
            fvals = ml.feval(f, ml.ml_getfield(f, 'domain'))
            err = ml.abs(ml.ml_sub(fvals, ml.ml_get(x, j)))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, err)
            ignored = _out_0
            k = _out_1
            if ml.ml_bool(ml.ml_gt(ml.ml_get(err, k), ml.ml_mtimes(ml.ml_mtimes(100, tol), ml.abs(ml.ml_get(fvals, k))))):
                ml.error('CHEBFUN:CHEBFUN:inv:notmonotonic2', 'f must be monotonic.')
            temp = ml.ml_get(temp, k)
        y = ml.ml_set_cow(y, temp, j, 1)
    return y

def fInverseNewton(f: Any = _UNSET, fp: Any = _UNSET, x: Any = _UNSET, tol: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    tol = ml.ml_mrdivide(tol, 5)
    y = ml.zeros(ml.length(x), 1)
    if ml.ml_bool(ml.isempty(fp)):
        fp = ml.diff(f)
    if ml.ml_bool(ml.ml_ge(ml.length(x), ml.length(f))):
        t = ml.ml_get(ml.ml_getfield(f, 'domain', False), 1)
        for j in ml.ml_iter(ml.ml_colon(1, ml.length(x))):
            ft = ml.ml_sub(ml.feval(f, t), ml.ml_get(x, j))
            counter = 0
            while ml.ml_bool(ml.ml_gt(ml.abs(ft), tol)):
                fpt = ml.feval(fp, t)
                t = ml.ml_sub(t, ml.ml_rdivide(ft, fpt))
                ft = ml.ml_sub(ml.feval(f, t), ml.ml_get(x, j))
                counter = ml.ml_add(counter, 1)
                if ml.ml_bool(ml.ml_gt(counter, 10)):
                    break
            y = ml.ml_set_cow(y, t, j, 1)
    else:
        y = fInverseRoots(f, x, tol)
    return y

def fInverseBisection(f: Any = _UNSET, x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    a = ml.ml_get(ml.ml_getfield(f, 'domain', False), 1)
    b = ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))
    c = ml.ml_mrdivide(ml.ml_add(a, b), 2)
    sgn = ml.sign(ml.diff(ml.feval(f, ml.ml_horzcat(a, b))))
    while ml.ml_bool(ml.ml_ge(ml.norm(ml.ml_sub(b, a), ml.inf), ml.eps)):
        vals = ml.ml_mtimes(sgn, ml.ml_sub(ml.feval(f, c), x))
        I1 = ml.ml_le(vals, ml.ml_neg(ml.eps))
        I2 = ml.ml_ge(vals, ml.eps)
        I3 = ml.ml_and(ml.ml_not(I1), ml.ml_not(I2))
        a = ml.ml_add(ml.ml_add(ml.ml_times(I1, c), ml.ml_times(I2, a)), ml.ml_times(I3, c))
        b = ml.ml_add(ml.ml_add(ml.ml_times(I1, b), ml.ml_times(I2, c)), ml.ml_times(I3, c))
        c = ml.ml_mrdivide(ml.ml_add(a, b), 2)
    y = c
    return y

def fInverseRegulaFalsi(f: Any = _UNSET, x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    step = ml.ml_empty()
    a = ml.ml_get(ml.ml_getfield(f, 'domain', False), 1)
    b = ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))
    fa = ml.ml_sub(ml.feval(f, a), x)
    fb = ml.ml_sub(ml.feval(f, b), x)
    c = ml.ml_sub(b, ml.ml_rdivide(ml.ml_times(fb, ml.ml_sub(b, a)), ml.ml_sub(fb, fa)))
    cOld = ml.inf
    while ml.ml_bool(ml.ml_ge(ml.norm(ml.ml_sub(c, cOld), ml.inf), ml.eps)):
        cOld = c
        fc = ml.ml_sub(ml.feval(f, c), x)
        I1 = ml.ml_lt(fc, 0)
        I2 = ml.ml_gt(fc, 0)
        I3 = ml.ml_and(ml.ml_not(I1), ml.ml_not(I2))
        a = ml.ml_add(ml.ml_add(ml.ml_times(I1, c), ml.ml_times(I2, a)), ml.ml_times(I3, c))
        b = ml.ml_add(ml.ml_add(ml.ml_times(I1, b), ml.ml_times(I2, c)), ml.ml_times(I3, c))
        fa = ml.ml_add(ml.ml_add(ml.ml_times(I1, fc), ml.ml_times(I2, fa)), ml.ml_times(I3, fc))
        fb = ml.ml_add(ml.ml_add(ml.ml_times(I1, fb), ml.ml_times(I2, fc)), ml.ml_times(I3, fc))
        step = ml.ml_rdivide(ml.ml_times(ml.ml_neg(fb), ml.ml_sub(b, a)), ml.ml_sub(fb, fa))
        step = ml.ml_set_cow(step, 0, ml.isnan(step))
        c = ml.ml_add(b, step)
    y = c
    return y

def fInverseIllinois(f: Any = _UNSET, x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    fa = ml.ml_empty()
    fb = ml.ml_empty()
    side = ml.ml_empty()
    step = ml.ml_empty()
    a = ml.ml_get(ml.ml_getfield(f, 'domain', False), 1)
    b = ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))
    fa = ml.ml_sub(ml.feval(f, a), x)
    fb = ml.ml_sub(ml.feval(f, b), x)
    c = ml.ml_sub(b, ml.ml_rdivide(ml.ml_times(fb, ml.ml_sub(b, a)), ml.ml_sub(fb, fa)))
    cOld = ml.inf
    side = ml.zeros(ml.size(x))
    while ml.ml_bool(ml.ml_ge(ml.norm(ml.ml_sub(c, cOld), ml.inf), ml.eps)):
        cOld = c
        fc = ml.ml_sub(ml.feval(f, c), x)
        I1 = ml.ml_lt(fc, 0)
        I2 = ml.ml_gt(fc, 0)
        I3 = ml.ml_and(ml.ml_not(I1), ml.ml_not(I2))
        a = ml.ml_add(ml.ml_add(ml.ml_times(I1, c), ml.ml_times(I2, a)), ml.ml_times(I3, c))
        b = ml.ml_add(ml.ml_add(ml.ml_times(I1, b), ml.ml_times(I2, c)), ml.ml_times(I3, c))
        fa = ml.ml_add(ml.ml_add(ml.ml_times(I1, fc), ml.ml_times(I2, fa)), ml.ml_times(I3, fc))
        fb = ml.ml_add(ml.ml_add(ml.ml_times(I1, fb), ml.ml_times(I2, fc)), ml.ml_times(I3, fc))
        fb = ml.ml_set_cow(fb, ml.ml_mrdivide(ml.ml_get(fb, ml.ml_eq(ml.ml_get(side, I1), ml.ml_neg(1))), 2), ml.ml_eq(ml.ml_get(side, I1), ml.ml_neg(1)))
        side = ml.ml_set_cow(side, ml.ml_neg(1), I1)
        fa = ml.ml_set_cow(fa, ml.ml_mrdivide(ml.ml_get(fa, ml.ml_eq(ml.ml_get(side, I1), 1)), 2), ml.ml_eq(ml.ml_get(side, I1), 1))
        side = ml.ml_set_cow(side, 1, I2)
        step = ml.ml_rdivide(ml.ml_times(ml.ml_neg(fb), ml.ml_sub(b, a)), ml.ml_sub(fb, fa))
        step = ml.ml_set_cow(step, 0, ml.isnan(step))
        c = ml.ml_add(b, step)
    y = c
    return y

def fInverseBrent(f: Any = _UNSET, x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    a = ml.ml_empty()
    b = ml.ml_empty()
    fa = ml.ml_empty()
    fb = ml.ml_empty()
    s = ml.ml_empty()
    a = ml.ml_get(ml.ml_getfield(f, 'domain', False), 1)
    b = ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))
    fa = ml.ml_sub(ml.feval(f, a), x)
    fb = ml.ml_sub(ml.feval(f, b), x)
    fs = ml.inf
    z = ml.zeros(ml.size(x))
    a = ml.ml_add(a, z)
    b = ml.ml_add(b, z)
    idx = ml.ml_lt(ml.abs(fa), ml.abs(fb))
    tmp = ml.ml_get(a, idx)
    a = ml.ml_set_cow(a, ml.ml_get(b, idx), idx)
    b = ml.ml_set_cow(b, tmp, idx)
    tmp = ml.ml_get(fa, idx)
    fa = ml.ml_set_cow(fa, ml.ml_get(fb, idx), idx)
    fb = ml.ml_set_cow(fb, tmp, idx)
    c = a
    fc = fa
    mFlag = ml.ml_true(ml.size(x))
    delta = ml.eps
    s = a
    d = c
    while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.norm(fs, ml.inf), ml.eps)) and ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_sub(b, a), ml.inf), ml.ml_mtimes(ml.eps, ml.norm(ml.ml_vertcat(ml.ml_get(b, ml.ML_COLON), ml.ml_get(a, ml.ML_COLON)), ml.inf)))))):
        s_iq = ml.ml_add(ml.ml_add(ml.ml_rdivide(ml.ml_times(ml.ml_times(a, fb), fc), ml.ml_times(ml.ml_sub(fa, fb), ml.ml_sub(fa, fc))), ml.ml_rdivide(ml.ml_times(ml.ml_times(b, fa), fc), ml.ml_times(ml.ml_sub(fb, fa), ml.ml_sub(fb, fc)))), ml.ml_rdivide(ml.ml_times(ml.ml_times(c, fa), fb), ml.ml_times(ml.ml_sub(fc, fa), ml.ml_sub(fc, fb))))
        s_sc = ml.ml_sub(b, ml.ml_rdivide(ml.ml_times(fb, ml.ml_sub(b, a)), ml.ml_sub(fb, fa)))
        s_bi = ml.ml_mrdivide(ml.ml_add(a, b), 2)
        idx = ml.ml_and(ml.ml_ne(fa, fc), ml.ml_ne(fb, fc))
        s = ml.ml_set_cow(s, ml.ml_get(s_iq, idx), idx)
        s = ml.ml_set_cow(s, ml.ml_get(s_sc, ml.ml_not(idx)), ml.ml_not(idx))
        idx = ml.ml_or(ml.ml_or(ml.ml_or(ml.ml_or(ml.ml_or(ml.ml_or(ml.ml_and(ml.ml_lt(ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(3, a), b), 4), b), ml.ml_or(ml.ml_lt(s, ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(3, a), b), 4)), ml.ml_gt(s, b))), ml.ml_and(ml.ml_le(b, ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(3, a), b), 4)), ml.ml_or(ml.ml_lt(s, b), ml.ml_gt(s, ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(3, a), b), 4))))), ml.ml_and(mFlag, ml.ml_ge(ml.abs(ml.ml_sub(s, b)), ml.ml_mrdivide(ml.abs(ml.ml_sub(b, c)), 2)))), ml.ml_and(ml.ml_not(mFlag), ml.ml_ge(ml.abs(ml.ml_sub(s, b)), ml.ml_mrdivide(ml.abs(ml.ml_sub(c, d)), 2)))), ml.ml_and(mFlag, ml.ml_lt(ml.abs(ml.ml_sub(b, c)), delta))), ml.ml_and(ml.ml_not(mFlag), ml.ml_lt(ml.abs(ml.ml_sub(c, d)), delta))), ml.ml_lt(ml.abs(ml.ml_sub(b, a)), delta))
        s = ml.ml_set_cow(s, ml.ml_get(s_bi, idx), idx)
        mFlag = idx
        fs = ml.ml_sub(ml.feval(f, s), x)
        d = c
        c = b
        fc = fb
        idx = ml.ml_le(ml.ml_times(fa, fs), 0)
        b = ml.ml_set_cow(b, ml.ml_get(s, idx), idx)
        fb = ml.ml_set_cow(fb, ml.ml_get(fs, idx), idx)
        a = ml.ml_set_cow(a, ml.ml_get(s, ml.ml_not(idx)), ml.ml_not(idx))
        fa = ml.ml_set_cow(fa, ml.ml_get(fs, ml.ml_not(idx)), ml.ml_not(idx))
        idx = ml.ml_lt(ml.abs(fa), ml.abs(fb))
        tmp = ml.ml_get(a, idx)
        a = ml.ml_set_cow(a, ml.ml_get(b, idx), idx)
        b = ml.ml_set_cow(b, tmp, idx)
        tmp = ml.ml_get(fa, idx)
        fa = ml.ml_set_cow(fa, ml.ml_get(fb, idx), idx)
        fb = ml.ml_set_cow(fb, tmp, idx)
    y = s
    return y
