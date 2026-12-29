"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/measure.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def measure(f: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, a, b) if _a is not _UNSET])
    measure = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        d = a
        a = ml.ml_get(d, 1)
        b = ml.ml_get(d, 2)
    else:
        d = ml.ml_horzcat(a, b)
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isvector(d))) or ml.ml_bool(ml.ml_gt(ml.length(d), 2)))):
        ml.error('CHEBFUN:CHEBFUN:measure:badInput', 'Invalid second input argument.')
    if ml.ml_bool(ml.ml_not(ml.isreal(f))):
        ml.error('CHEBFUN:CHEBFUN:measure:complex', 'Complex valued functions can not be measured in Chebfun.')
    if ml.ml_bool(ml.ml_not(iscont(f))):
        ml.warning('CHEBFUN:CHEBFUN:measure:discontinuous', 'The function is not continuous, results may be inaccurate.')
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(a, b)) or ml.ml_bool(ml.ml_eq(a, ml.inf)))) or ml.ml_bool(ml.ml_eq(b, ml.ml_neg(ml.inf))))):
        ml.error('CHEBFUN:CHEBFUN:measure:badInterval', 'a should not be greater than b.')
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(a, ml.ml_neg(ml.inf))) and ml.ml_bool(ml.ml_eq(b, ml.inf)))):
        measure = ml.ml_sub(ml.ml_get(ml.ml_getfield(f, 'ends', False), ml.ml_end(ml.ml_getfield(f, 'ends', False), 0, 1)), ml.ml_get(ml.ml_getfield(f, 'ends', False), 1))
        return measure
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(a, ml.ml_neg(ml.inf))) or ml.ml_bool(ml.ml_lt(a, ml.min(f))))):
        ra = ml.ml_empty()
    else:
        ra = ml.roots(ml.ml_sub(f, a))
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(b, ml.inf)) or ml.ml_bool(ml.ml_gt(b, ml.max(f))))):
        rb = ml.ml_empty()
    else:
        rb = ml.roots(ml.ml_sub(f, b))
    _out_0, _out_1 = ml.ml_call_nargout(2, sortAndMerge, ra, rb)
    r = _out_0
    t = _out_1
    fp = ml.diff(f)
    measure = 0
    for i in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.length(r), 1))):
        if ml.ml_bool(ml.ml_eq(ml.ml_get(t, i), 'a')):
            if ml.ml_bool(ml.ml_eq(ml.ml_get(t, ml.ml_add(i, 1)), 'b')):
                measure = ml.ml_sub(ml.ml_add(measure, ml.ml_get(r, ml.ml_add(i, 1))), ml.ml_get(r, i))
            else:
                if ml.ml_bool((ml.ml_bool(ml.ml_ge(ml.feval(fp, ml.ml_get(r, i)), 0)) and ml.ml_bool(ml.ml_le(ml.feval(fp, ml.ml_get(r, ml.ml_add(i, 1))), 0)))):
                    measure = ml.ml_sub(ml.ml_add(measure, ml.ml_get(r, ml.ml_add(i, 1))), ml.ml_get(r, i))
        else:
            if ml.ml_bool(ml.ml_eq(ml.ml_get(t, ml.ml_add(i, 1)), 'a')):
                measure = ml.ml_sub(ml.ml_add(measure, ml.ml_get(r, ml.ml_add(i, 1))), ml.ml_get(r, i))
            else:
                if ml.ml_bool((ml.ml_bool(ml.ml_le(ml.feval(fp, ml.ml_get(r, i)), 0)) and ml.ml_bool(ml.ml_ge(ml.feval(fp, ml.ml_get(r, ml.ml_add(i, 1))), 0)))):
                    measure = ml.ml_sub(ml.ml_add(measure, ml.ml_get(r, ml.ml_add(i, 1))), ml.ml_get(r, i))
    ends = ml.ml_horzcat(ml.ml_get(ml.ml_getfield(f, 'domain', False), 1), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)))
    fLeft = ml.feval(f, ml.ml_get(ends, 1))
    fRight = ml.feval(f, ml.ml_get(ends, ml.ml_end(ends, 0, 1)))
    if ml.ml_bool(ml.ml_not(ml.isempty(r))):
        if ml.ml_bool((ml.ml_bool(ml.ml_ge(fLeft, a)) and ml.ml_bool(ml.ml_le(fLeft, b)))):
            if ml.ml_bool(ml.ml_eq(ml.ml_get(t, 1), 'a')):
                if ml.ml_bool(ml.ml_le(ml.feval(fp, ml.ml_get(r, 1)), 0)):
                    measure = ml.ml_sub(ml.ml_add(measure, ml.ml_get(r, 1)), ml.ml_get(ends, 1))
            else:
                if ml.ml_bool(ml.ml_ge(ml.feval(fp, ml.ml_get(r, 1)), 0)):
                    measure = ml.ml_sub(ml.ml_add(measure, ml.ml_get(r, 1)), ml.ml_get(ends, 1))
        if ml.ml_bool((ml.ml_bool(ml.ml_ge(fRight, a)) and ml.ml_bool(ml.ml_le(fRight, b)))):
            if ml.ml_bool(ml.ml_eq(ml.ml_get(t, ml.ml_end(t, 0, 1)), 'a')):
                if ml.ml_bool(ml.ml_ge(ml.feval(fp, ml.ml_get(r, ml.ml_end(r, 0, 1))), 0)):
                    measure = ml.ml_sub(ml.ml_add(measure, ml.ml_get(ends, ml.ml_end(ends, 0, 1))), ml.ml_get(r, ml.ml_end(r, 0, 1)))
            else:
                if ml.ml_bool(ml.ml_le(ml.feval(fp, ml.ml_get(r, ml.ml_end(r, 0, 1))), 0)):
                    measure = ml.ml_sub(ml.ml_add(measure, ml.ml_get(ends, ml.ml_end(ends, 0, 1))), ml.ml_get(r, ml.ml_end(r, 0, 1)))
    else:
        if ml.ml_bool((ml.ml_bool(ml.ml_ge(fLeft, a)) and ml.ml_bool(ml.ml_le(fLeft, b)))):
            if ml.ml_bool((ml.ml_bool(ml.ml_ge(fRight, a)) and ml.ml_bool(ml.ml_le(fRight, b)))):
                measure = ml.ml_sub(ml.ml_get(ends, ml.ml_end(ends, 0, 1)), ml.ml_get(ends, 1))
            else:
                ml.error('CHEBFUN:CHEBFUN:measure:noRoot', 'Root not detected')
    return measure

def sortAndMerge(ra: Any = _UNSET, rb: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        r = ml.ml_empty()
        t = ml.ml_empty()
        m = 1
        n = 1
        i = 1
        lenA = ml.length(ra)
        lenB = ml.length(rb)
        r = ml.zeros(ml.ml_add(lenA, lenB), 1)
        t = ml.zeros(ml.ml_add(lenA, lenB), 1)
        while ml.ml_bool((ml.ml_bool(ml.ml_le(m, lenA)) or ml.ml_bool(ml.ml_le(n, lenB)))):
            if ml.ml_bool(ml.ml_gt(m, lenA)):
                while ml.ml_bool(ml.ml_le(n, lenB)):
                    r = ml.ml_set_cow(r, ml.ml_get(rb, n), i)
                    t = ml.ml_set_cow(t, 'b', i)
                    n = ml.ml_add(n, 1)
                    i = ml.ml_add(i, 1)
                break
            if ml.ml_bool(ml.ml_gt(n, lenB)):
                while ml.ml_bool(ml.ml_le(m, lenA)):
                    r = ml.ml_set_cow(r, ml.ml_get(ra, m), i)
                    t = ml.ml_set_cow(t, 'a', i)
                    m = ml.ml_add(m, 1)
                    i = ml.ml_add(i, 1)
                break
            if ml.ml_bool(ml.ml_lt(ml.ml_get(ra, m), ml.ml_get(rb, n))):
                r = ml.ml_set_cow(r, ml.ml_get(ra, m), i)
                t = ml.ml_set_cow(t, 'a', i)
                i = ml.ml_add(i, 1)
                m = ml.ml_add(m, 1)
            else:
                r = ml.ml_set_cow(r, ml.ml_get(rb, n), i)
                t = ml.ml_set_cow(t, 'b', i)
                i = ml.ml_add(i, 1)
                n = ml.ml_add(n, 1)
        if ml.ml_bool(ml.ml_ne(ml.length(r), ml.ml_add(lenA, lenB))):
            ml.error('CHEBFUN:CHEBFUN:measure:sortAndMerge:duplicateRoots', 'Roots likely to have duplication.')
        return ml.ml_return_n(_nargout, r, t)

def iscont(F: Any = _UNSET) -> Any:
    isc = ml.ml_empty()
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
        isc = contCheck(ml.ml_get(F, k))
        if ml.ml_bool(ml.ml_not(isc)):
            return isc
    return isc

def contCheck(f: Any = _UNSET) -> Any:
    isc = ml.ml_empty()
    isc = ml.true
    pref = chebfunpref()
    deltaTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    out = ml.get(f, 'deltas')
    if ml.ml_bool(ml.ml_not(ml.isempty(out))):
        deltas = ml.ml_get(out, ml.ml_colon(2, ml.ml_end(out, 0, 2)), ml.ML_COLON)
        if ml.ml_bool(ml.any(ml.any(ml.ml_gt(ml.abs(ml.ml_get(deltas, ml.ML_COLON)), deltaTol)))):
            isc = ml.false
            return isc
    if ml.ml_bool(ml.ml_not(ml.isfinite(f))):
        isc = ml.false
        return isc
    if ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(f, 'funs')), 1)):
        isc = ml.true
        return isc
    dom = ml.ml_getfield(f, 'domain')
    valTol = ml.ml_mtimes(100, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))
    for i in ml.ml_iter(ml.ml_colon(2, ml.ml_sub(ml.length(dom), 1))):
        fLeft = ml.feval(f, ml.ml_get(dom, i), 'left')
        fRight = ml.feval(f, ml.ml_get(dom, i), 'right')
        fMiddle = ml.ml_get(ml.ml_getfield(f, 'pointValues', False), i, 1)
        if ml.ml_bool(ml.any(ml.ml_gt(ml.abs(ml.ml_horzcat(ml.ml_sub(fLeft, fRight), ml.ml_sub(fLeft, fMiddle), ml.ml_sub(fRight, fMiddle))), valTol))):
            isc = ml.false
            return isc
    return isc
