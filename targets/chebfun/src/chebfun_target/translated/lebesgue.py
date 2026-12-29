"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/lebesgue.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
baryWeights = LazySymbol('chebfun_target.translated.baryWeights', 'baryWeights')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
trigBaryWeights = LazySymbol('chebfun_target.translated.trigBaryWeights', 'trigBaryWeights')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def lebesgue(x: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        L = ml.ml_empty()
        Lconst = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, parseInputs, x, *(varargin[0] if varargin else ()))
        d = _out_0
        doTrig = _out_1
        if ml.ml_bool(doTrig):
            L = trigLebesgue(x, d)
        else:
            L = polyLebesgue(x, d)
        if ml.ml_bool(ml.ml_eq(_nargout, 2)):
            Lconst = ml.norm(L, ml.inf)
        return ml.ml_return_n(_nargout, L, Lconst)

def parseInputs(x: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (x,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        d = ml.ml_empty()
        doTrig = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            d = ml.ml_horzcat(ml.ml_neg(1), 1)
            doTrig = ml.false
        elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
            if ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 1))):
                d = ml.ml_cell_get(varargin, 1)
                doTrig = ml.false
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'trig')):
                d = ml.ml_horzcat(ml.ml_neg(1), 1)
                doTrig = ml.true
            else:
                ml.error('CHEBFUN:lebesgue:parseInputs:badArg1', 'Invalid argument.')
        elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
            if ml.ml_bool((ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 1))) and ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 2))))):
                d = ml.ml_horzcat(ml.ml_cell_get(varargin, 1), ml.ml_cell_get(varargin, 2))
                doTrig = ml.false
            elif ml.ml_bool((ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 1))) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 2), 'trig')))):
                d = ml.ml_cell_get(varargin, 1)
                doTrig = ml.true
            else:
                ml.error('CHEBFUN:lebesgue:parseInputs:badArg2', 'Invalid argument.')
        elif ml.ml_bool(ml.ml_eq(_nargin, 4)):
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 1))) and ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 2))))) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 3), 'trig')))):
                d = ml.ml_horzcat(ml.ml_cell_get(varargin, 1), ml.ml_cell_get(varargin, 2))
                doTrig = ml.true
            else:
                ml.error('CHEBFUN:lebesgue:parseInputs:badArg3', 'Invalid argument.')
        else:
            ml.error('CHEBFUN:lebesgue:parseInputs:tooManyArgs', 'Too many input arguments.')
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isequal(ml.size(d), ml.ml_horzcat(1, 2)))) or ml.ml_bool(ml.ml_ge(ml.ml_get(d, 1), ml.ml_get(d, 2))))):
            ml.error('CHEBFUN:lebesgue:parseInputs:badDom', ml.ml_horzcat('Domain input must be either two numbers or a row vector with ', 'two elements, listed in ascending order.'))
        if ml.ml_bool((ml.ml_bool(ml.any(ml.ml_lt(x, ml.ml_sub(ml.ml_get(d, 1), ml.ml_mtimes(10, ml.ml_eps(ml.ml_get(d, 1))))))) or ml.ml_bool(ml.any(ml.ml_gt(x, ml.ml_add(ml.ml_get(d, 2), ml.ml_mtimes(10, ml.ml_eps(ml.ml_get(d, 2))))))))):
            ml.error('CHEBFUN:lebesgue:parseInputs:pointsOutsideDomain', ml.sprintf(ml.ml_horzcat('Interpolation points must be inside domain ', '([%.6f %.6f]).'), ml.ml_get(d, 1), ml.ml_get(d, 2)))
        return ml.ml_return_n(_nargout, d, doTrig)

def polyLebesgue(x: Any = _UNSET, d: Any = _UNSET) -> Any:
    L = ml.ml_empty()
    pref = ml.ml_empty()
    w = baryWeights(x)
    pref = chebfunpref()
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'sampleTest', ml.false)
    pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
    if ml.ml_bool(ml.isa(pref.tech(), 'chebtech')):
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'fixedLength', ml.length(x))
        pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
    dom = ml.ml_transpose(ml.unique(ml.ml_vertcat(ml.ml_get(x, ml.ML_COLON), ml.ml_transpose(d))))
    L = chebfun((lambda w=w, x=x: (lambda t: polyLebesgueFun(t, ml.ml_get(x, ml.ML_COLON), w)))(), dom, pref)
    if ml.ml_bool(ml.isa(pref.tech(), 'chebtech')):
        L = ml.ml_dispatch('simplify', L)
    return L

def polyLebesgueFun(t: Any = _UNSET, x: Any = _UNSET, w: Any = _UNSET) -> Any:
    L = ml.ml_empty()
    L = ml.ones(ml.size(t))
    mem = ml.ismember(t, x)
    for i in ml.ml_iter(ml.ml_colon(1, ml.numel(t))):
        if ml.ml_bool(ml.ml_not(ml.ml_get(mem, i))):
            xx = ml.ml_rdivide(w, ml.ml_sub(ml.ml_get(t, i), x))
            L = ml.ml_set_cow(L, ml.ml_mrdivide(ml.sum(ml.abs(xx)), ml.abs(ml.sum(xx))), i)
    return L

def trigLebesgue(x: Any = _UNSET, d: Any = _UNSET) -> Any:
    L = ml.ml_empty()
    xm = ml.ml_empty()
    map = (lambda d=d: (lambda t: ml.ml_mtimes(ml.ml_mrdivide(ml.pi, ml.ml_sub(ml.ml_get(d, 2), ml.ml_get(d, 1))), ml.ml_sub(ml.ml_sub(ml.ml_mtimes(2, t), ml.ml_get(d, 1)), ml.ml_get(d, 2)))))()
    xm = ml.ml_get(map, x)
    if ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_horzcat(ml.ml_get(xm, 1), ml.ml_get(xm, ml.ml_end(xm, 0, 1))), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)), ml.Inf), ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.eps))):
        xm = ml.ml_set_cow(xm, ml.ml_empty(), ml.ml_end(xm, 0, 1))
    if ml.ml_bool(ml.ml_eq(ml.mod(ml.length(xm), 2), 0)):
        ml.error('CHEBFUN:lebesgue:trigLebesgue:evenLengthGrid', ml.ml_horzcat('LEBESGUE for trigonometric interpolation requires an ', 'odd-length grid.\\n(If you supplied an odd-length grid, ', 'perhaps it has a periodic endpoint?)'))
    w = trigBaryWeights(xm)
    dom = ml.ml_transpose(ml.unique(ml.ml_vertcat(ml.ml_get(x, ml.ML_COLON), ml.ml_transpose(d))))
    L = chebfun((lambda map=map, w=w, xm=xm: (lambda t: trigLebesgueFun(ml.ml_get(map, t), ml.ml_get(xm, ml.ML_COLON), w)))(), dom)
    return L

def trigLebesgueFun(t: Any = _UNSET, x: Any = _UNSET, w: Any = _UNSET) -> Any:
    L = ml.ml_empty()
    L = ml.ones(ml.size(t))
    mem = ml.ismember(t, x)
    for i in ml.ml_iter(ml.ml_colon(1, ml.numel(t))):
        if ml.ml_bool(ml.ml_not(ml.ml_get(mem, i))):
            xx = ml.ml_rdivide(w, ml.sin(ml.ml_mrdivide(ml.ml_sub(ml.ml_get(t, i), x), 2)))
            L = ml.ml_set_cow(L, ml.ml_mrdivide(ml.sum(ml.abs(xx)), ml.abs(ml.sum(xx))), i)
    return L
