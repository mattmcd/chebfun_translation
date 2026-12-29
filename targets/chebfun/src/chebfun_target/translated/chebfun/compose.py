"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def compose(f: Any = _UNSET, op: Any = _UNSET, g: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, op, g, pref) if _a is not _UNSET])
    h = ml.ml_empty()
    opIsBinary = ml.false
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 4)) and ml.ml_bool(ml.ml_not(ml.isempty(g))))):
        opIsBinary = ml.true
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 4)) or ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 4)) and ml.ml_bool(ml.isempty(pref)))))):
        pref = chebfunpref()
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        if ml.ml_bool((ml.ml_bool(ml.isstruct(g)) or ml.ml_bool(ml.isa(g, 'chebfunpref')))):
            pref = chebfunpref(g)
            g = ml.ml_empty()
        else:
            opIsBinary = ml.true
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        g = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool(ml.isa(op, 'chebfun')):
        g = op
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.ml_dispatch('numColumns', f), 1)) and ml.ml_bool(ml.ml_gt(ml.ml_dispatch('numColumns', g), 1)))):
            ml.error('CHEBFUN:CHEBFUN:compose:trans', 'Cannot compose two array-valued CHEBFUN objects.')
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(f), 1)) and ml.ml_bool(ml.ml_eq(ml.numel(op), 1)))):
            f = composeTwoChebfuns(f, op, pref)
        else:
            f = ml.ml_dispatch('cheb2cell', f)
            g = ml.ml_dispatch('cheb2cell', g)
            if ml.ml_bool(ml.ml_gt(ml.numel(f), 1)):
                for k in ml.ml_iter(ml.ml_colon(ml.numel(f), 1, ml.ml_neg(1))):
                    h = ml.ml_set_cow(h, composeTwoChebfuns(ml.ml_cell_get(f, k), ml.ml_cell_get(g, 1), pref), k)
            else:
                for k in ml.ml_iter(ml.ml_colon(ml.numel(g), 1, ml.ml_neg(1))):
                    h = ml.ml_set_cow(h, composeTwoChebfuns(ml.ml_cell_get(f, 1), ml.ml_cell_get(g, k), pref), k)
            f = h
    elif ml.ml_bool(ml.isa(op, 'chebfun2')):
        if ml.ml_bool(ml.ml_eq(ml.size(f, 2), 1)):
            f = ml.compose(ml.ml_horzcat(ml.real(f), ml.imag(f)), op)
        elif ml.ml_bool(ml.ml_eq(ml.size(f, 2), 2)):
            x = ml.ml_dispatch('extractColumns', f, 1)
            y = ml.ml_dispatch('extractColumns', f, 2)
            if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isreal(x))) or ml.ml_bool(ml.ml_not(ml.isreal(y))))):
                ml.error('CHEBFUN:CHEBFUN:compose:complex2', 'CHEBFUN2(f) is defined for a chebfun f with one complex or two real columns.')
            if ml.ml_bool((ml.ml_bool(ml.ml_dispatch('isPeriodicTech', x)) and ml.ml_bool(ml.ml_dispatch('isPeriodicTech', y)))):
                f = chebfun((lambda op=op, x=x, y=y: (lambda t: ml.ml_get(op, ml.feval(x, t), ml.feval(y, t))))(), ml.ml_getfield(x, 'domain'), 'trig')
            else:
                f = chebfun((lambda op=op, x=x, y=y: (lambda t: ml.ml_get(op, ml.feval(x, t), ml.feval(y, t))))(), ml.ml_getfield(x, 'domain'))
        else:
            ml.error('CHEBFUN:CHEBFUN:compose:Cheb2ofCheb', 'CHEBFUN2(f) is defined for a chebfun f with one complex or two real columns.')
    elif ml.ml_bool(ml.isa(op, 'chebfun2v')):
        if ml.ml_bool(ml.ml_eq(ml.size(f, 2), 1)):
            f = ml.compose(ml.ml_horzcat(ml.real(f), ml.imag(f)), op)
        elif ml.ml_bool(ml.ml_eq(ml.size(f, 2), 2)):
            F = ml.compose(f, ml.ml_get(op, 1))
            for jj in ml.ml_iter(ml.ml_colon(2, ml.ml_getfield(op, 'nComponents'))):
                F = ml.ml_horzcat(F, ml.compose(f, ml.ml_get(op, jj)))
            f = F
        else:
            ml.error('CHEBFUN:CHEBFUN:compose:Cheb2VofCheb', 'CHEBFUN2V(f) is defined for a chebfun f with one complex or two real columns.')
    elif ml.ml_bool(ml.isa(op, 'chebfun3')):
        if ml.ml_bool(ml.ml_eq(ml.size(f, 2), 3)):
            x = ml.ml_dispatch('extractColumns', f, 1)
            y = ml.ml_dispatch('extractColumns', f, 2)
            z = ml.ml_dispatch('extractColumns', f, 3)
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isreal(x))) or ml.ml_bool(ml.ml_not(ml.isreal(y))))) or ml.ml_bool(ml.ml_not(ml.isreal(z))))):
                ml.error('CHEBFUN:CHEBFUN:compose:complex3', 'CHEBFUN3(F) is defined for a chebfun F with three real columns.')
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_dispatch('isPeriodicTech', x)) and ml.ml_bool(ml.ml_dispatch('isPeriodicTech', y)))) and ml.ml_bool(ml.ml_dispatch('isPeriodicTech', z)))):
                f = chebfun((lambda op=op, x=x, y=y, z=z: (lambda t: ml.ml_get(op, ml.feval(x, t), ml.feval(y, t), ml.feval(z, t))))(), ml.ml_getfield(x, 'domain'), 'trig')
            else:
                f = chebfun((lambda op=op, x=x, y=y, z=z: (lambda t: ml.ml_get(op, ml.feval(x, t), ml.feval(y, t), ml.feval(z, t))))(), ml.ml_getfield(x, 'domain'))
        else:
            ml.error('CHEBFUN:CHEBFUN:compose:Cheb3ofCheb', 'CHEBFUN3(F) is defined for a chebfun F with three columns.')
    elif ml.ml_bool(ml.isa(op, 'chebfun3v')):
        if ml.ml_bool(ml.ml_eq(ml.size(f, 2), 3)):
            F = ml.compose(f, ml.ml_get(op, 1))
            for jj in ml.ml_iter(ml.ml_colon(2, ml.ml_getfield(op, 'nComponents'))):
                F = ml.ml_horzcat(F, ml.compose(f, ml.ml_get(op, jj)))
            f = F
        else:
            ml.error('CHEBFUN:CHEBFUN:compose:Cheb3VofCheb', 'CHEBFUN3V(F) is defined for a chebfun F with three columns.')
    elif ml.ml_bool(opIsBinary):
        ml.ml_dispatch('dimCheck', f, g)
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(f), 1)) and ml.ml_bool(ml.ml_eq(ml.numel(g), 1)))):
            f = columnCompose(f, op, g, pref, opIsBinary)
        else:
            f = ml.ml_dispatch('cheb2cell', f)
            g = ml.ml_dispatch('cheb2cell', g)
            for k in ml.ml_iter(ml.ml_colon(ml.numel(f), 1, ml.ml_neg(1))):
                h = ml.ml_set_cow(h, columnCompose(ml.ml_cell_get(f, k), op, ml.ml_cell_get(g, k), pref, opIsBinary), k)
            f = h
    else:
        if ml.ml_bool(ml.ml_eq(ml.numel(f), 1)):
            f = columnCompose(f, op, g, pref, opIsBinary)
        else:
            f = ml.ml_dispatch('cheb2cell', f)
            for k in ml.ml_iter(ml.ml_colon(ml.numel(f), 1, ml.ml_neg(1))):
                h = ml.ml_set_cow(h, columnCompose(ml.ml_cell_get(f, k), op, g, pref, opIsBinary), k)
            f = h
    return f

def columnCompose(f: Any = _UNSET, op: Any = _UNSET, g: Any = _UNSET, pref: Any = _UNSET, opIsBinary: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    if ml.ml_bool(opIsBinary):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'overlap', f, g)
        f = _out_0
        g = _out_1
        pointValues = ml.feval(op, ml.ml_getfield(f, 'pointValues'), ml.ml_getfield(g, 'pointValues'))
        newPointValues = ml.ml_get(pointValues, 1, ml.ML_COLON)
    else:
        pointValues = ml.feval(op, ml.ml_getfield(f, 'pointValues'))
        newPointValues = ml.ml_get(pointValues, 1, ml.ML_COLON)
    numInts = ml.ml_sub(ml.numel(ml.ml_getfield(f, 'domain')), 1)
    newFuns = ml.ml_cell()
    newDom = ml.ml_get(ml.ml_getfield(f, 'domain', False), 1)
    if ml.ml_bool(ml.ml_getfield(pref, 'splitting')):
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'maxLength', ml.ml_getfield(ml.ml_getfield(pref, 'splitPrefs'), 'splitLength'))
        pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
    if ml.ml_bool(ml.ml_gt(numInts, 1)):
        pref = ml.ml_setfield(pref, 'extrapolate', 1)
    pref = ml.ml_setfield(pref, 'tech', ml.get(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 'tech'))
    for k in ml.ml_iter(ml.ml_colon(1, numInts)):
        if ml.ml_bool(ml.isempty(g)):
            newFun = ml.compose(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), op, ml.ml_empty(), ml.ml_empty(), pref)
        else:
            newFun = ml.compose(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), op, ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), k), ml.ml_empty(), pref)
        isHappy = ml.get(newFun, 'ishappy')
        if ml.ml_bool((ml.ml_bool(isHappy) or ml.ml_bool(ml.ml_not(ml.ml_getfield(pref, 'splitting'))))):
            if ml.ml_bool(ml.ml_not(isHappy)):
                try:
                    str_ = ml.ml_horzcat('with function ', ml.func2str(op))
                except Exception as _raw_exc:
                    ME = ml.ml_wrap_exception(_raw_exc)
                    str_ = ''
                ml.warning('CHEBFUN:CHEBFUN:compose:resolve', ml.ml_horzcat('Composition ', str_, ' not resolved using ', ml.int2str(ml.length(newFun)), " points. Have you tried 'splitting on'?"))
            newFuns = ml.ml_horzcat(newFuns, ml.ml_cell((newFun,)))
            newDom = ml.ml_horzcat(newDom, ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_add(k, 1)))
            if ml.ml_bool(ml.isempty(g)):
                newPointValues = ml.ml_vertcat(newPointValues, ml.ml_get(pointValues, ml.ml_add(k, 1), ml.ML_COLON))
            else:
                newPointValues = ml.ml_vertcat(newPointValues, ml.ml_get(pointValues, ml.ml_add(k, 1), ml.ML_COLON))
        elif ml.ml_bool(ml.ml_getfield(pref, 'splitting')):
            domk = ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_colon(k, ml.ml_add(k, 1)))
            if ml.ml_bool(opIsBinary):
                newChebfun = chebfun((lambda f=f, g=g, op=op: (lambda x: ml.feval(op, ml.feval(f, x), ml.feval(g, x))))(), domk, pref)
            else:
                newChebfun = chebfun((lambda f=f, op=op: (lambda x: ml.feval(op, ml.feval(f, x))))(), domk, pref)
            if ml.ml_bool(ml.ml_not(ml.get(newChebfun, 'ishappy'))):
                try:
                    str_ = ml.ml_horzcat('with function ', ml.func2str(op))
                except Exception as _raw_exc:
                    ME = ml.ml_wrap_exception(_raw_exc)
                    str_ = ''
                ml.warning('CHEBFUN:CHEBFUN:compose:resolve', ml.ml_horzcat('Composition ', str_, ' not resolved using ', ml.int2str(ml.length(newChebfun)), ', points.'))
            newFuns = ml.ml_horzcat(newFuns, ml.ml_getfield(newChebfun, 'funs'))
            newDom = ml.ml_horzcat(newDom, ml.ml_get(ml.ml_getfield(newChebfun, 'domain', False), ml.ml_colon(2, ml.ml_end(ml.ml_getfield(newChebfun, 'domain', False), 0, 1))))
            newPointValues = ml.ml_vertcat(newPointValues, ml.ml_get(ml.ml_getfield(newChebfun, 'pointValues', False), ml.ml_colon(2, ml.ml_sub(ml.ml_end(ml.ml_getfield(newChebfun, 'pointValues', False), 0, 2), 1)), ml.ML_COLON), ml.ml_get(pointValues, ml.ml_add(k, 1), ml.ML_COLON))
    f = ml.ml_setfield(f, 'funs', newFuns)
    f = ml.ml_setfield(f, 'domain', newDom)
    f = ml.ml_setfield(f, 'pointValues', newPointValues)
    return f

def composeTwoChebfuns(f: Any = _UNSET, g: Any = _UNSET, pref: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        h = chebfun()
        return h
    if ml.ml_bool(ml.xor(ml.ml_getfield(f, 'isTransposed'), ml.ml_getfield(g, 'isTransposed'))):
        ml.error('CHEBFUN:CHEBFUN:compose:composeTwoChebfuns:trans', 'Cannot compose a row CHEBFUN with a column CHEBFUN.')
    isTransposed = ml.ml_getfield(f, 'isTransposed')
    if ml.ml_bool(isTransposed):
        f = ml.ml_transpose(f)
        g = ml.ml_transpose(g)
    if ml.ml_bool(ml.ml_not(ml.isreal(f))):
        ml.warning('CHEBFUN:CHEBFUN:compose:composeTwoChebfuns:complex', ml.ml_horzcat('F should be real valued to construct G(F).\\n', 'Results may be inaccurate if G is not a polynomial.'))
        ml.warning('off', 'CHEBFUN:CHEBFUN:compose:composeTwoChebfuns:complex')
    else:
        tol = ml.ml_mtimes(ml.ml_mtimes(1000, ml.eps), ml.max(ml.ml_dispatch('vscale', f), ml.ml_dispatch('vscale', g)))
        hsf = ml.ml_dispatch('hscale', f)
        mmF = ml.minandmax(f)
        minF = ml.min(ml.ml_get(mmF, ml.ML_COLON))
        maxF = ml.max(ml.ml_get(mmF, ml.ML_COLON))
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.ml_get(ml.ml_getfield(g, 'domain', False), 1), ml.ml_add(minF, ml.ml_mtimes(tol, hsf)))) or ml.ml_bool(ml.ml_lt(ml.ml_get(ml.ml_getfield(g, 'domain', False), ml.ml_end(ml.ml_getfield(g, 'domain', False), 0, 1)), ml.ml_sub(maxF, ml.ml_mtimes(tol, hsf)))))):
            ml.error('CHEBFUN:CHEBFUN:compose:domain', 'Range of F, [%g, %g], must be in the domain of G, [%g, %g].', minF, maxF, ml.ml_get(ml.ml_getfield(g, 'domain', False), 1), ml.ml_get(ml.ml_getfield(g, 'domain', False), ml.ml_end(ml.ml_getfield(g, 'domain', False), 0, 1)))
    if ml.ml_bool((ml.ml_bool(ml.ml_dispatch('isdelta', f)) or ml.ml_bool(ml.ml_dispatch('isdelta', g)))):
        ml.warning('CHEBFUN:CHEBFUN:compose:composeTwoChebfuns:deltas', 'Composition ignores delta functions. Results may not make any sense.')
    if ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_getfield(g, 'domain')), 2)):
        newDom = ml.ml_getfield(f, 'domain')
        gDom = ml.ml_get(ml.ml_getfield(g, 'domain', False), ml.ml_colon(2, ml.ml_sub(ml.ml_end(ml.ml_getfield(g, 'domain', False), 0, 1), 1)))
        for k in ml.ml_iter(ml.ml_colon(1, ml.length(gDom))):
            r = ml.roots(ml.ml_sub(f, ml.ml_get(gDom, k)))
            newDom = ml.ml_horzcat(newDom, ml.ml_transpose(ml.ml_get(r, ml.ML_COLON)))
        newDom = chebfun.tolUnique(ml.sort(newDom))
        f = ml.ml_dispatch('restrict', f, newDom)
    h = ml.compose(f, (lambda g=g: (lambda f: ml.feval(g, f)))(), pref)
    h = ml.ml_setfield(h, 'pointValues', ml.feval(g, ml.feval(f, ml.ml_transpose(ml.ml_getfield(h, 'domain')))))
    if ml.ml_bool(isTransposed):
        h = ml.ml_transpose(h)
    return h
