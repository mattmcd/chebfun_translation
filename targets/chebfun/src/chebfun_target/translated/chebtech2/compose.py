"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech2/compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def compose(f: Any = _UNSET, op: Any = _UNSET, g: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, op, g, data, pref) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    if ml.ml_bool(ml.ml_lt(_nargin, 5)):
        pref = f.techPref()
    else:
        pref = f.techPref(pref)
    if ml.ml_bool(ml.ml_lt(_nargin, 4)):
        data = ml.struct()
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(g)))):
        nfuns = 1
        g = ml.ml_empty()
    else:
        nfuns = 2
    if ml.ml_bool(ml.ml_not(ml.ischar(ml.ml_getfield(pref, 'refinementFunction')))):
        refFunc = ml.ml_getfield(pref, 'refinementFunction')
    elif ml.ml_bool(ml.strcmp(ml.ml_getfield(pref, 'refinementFunction'), 'resampling')):
        if ml.ml_bool(ml.ml_eq(nfuns, 1)):
            refFunc = (lambda f=f: (lambda op, values, pref: composeResample1(op, values, pref, f)))()
        else:
            refFunc = (lambda f=f, g=g: (lambda op, values, pref: composeResample2(op, values, pref, f, g)))()
    else:
        if ml.ml_bool(ml.ml_eq(nfuns, 1)):
            refFunc = (lambda f=f: (lambda op, values, pref: composeNested1(op, values, pref, f)))()
        else:
            refFunc = (lambda f=f, g=g: (lambda op, values, pref: composeNested2(op, values, pref, f, g)))()
    pref = ml.ml_setfield(pref, 'refinementFunction', refFunc)
    f = chebtech.compose(f, op, g, data, pref)
    return f

def composeResample1(op: Any = _UNSET, values: Any = _UNSET, pref: Any = _UNSET, f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        giveUp = ml.ml_empty()
        if ml.ml_bool(ml.isempty(values)):
            n = ml.ml_add(ml.ml_mpower(2, ml.ceil(ml.log2(ml.ml_sub(ml.ml_getfield(pref, 'minSamples'), 1)))), 1)
        else:
            pow = ml.log2(ml.ml_sub(ml.size(values, 1), 1))
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(pow, ml.floor(pow))) and ml.ml_bool(ml.ml_gt(pow, 5)))):
                n = ml.ml_add(ml.round(ml.ml_mpower(2, ml.ml_add(ml.floor(pow), 0.5))), 1)
                n = ml.ml_add(ml.ml_sub(n, ml.mod(n, 2)), 1)
            else:
                n = ml.ml_add(ml.ml_mpower(2, ml.ml_add(ml.floor(pow), 1)), 1)
        if ml.ml_bool(ml.ml_gt(n, ml.ml_getfield(pref, 'maxLength'))):
            if ml.ml_bool(ml.isempty(values)):
                n = ml.ml_getfield(pref, 'maxLength')
                giveUp = ml.false
            else:
                giveUp = ml.true
                return ml.ml_return_n(_nargout, values, giveUp)
        else:
            giveUp = ml.false
        f = ml.ml_dispatch('prolong', f, n)
        v1 = f.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
        if ml.ml_bool(ml.ml_getfield(pref, 'extrapolate')):
            valuesTemp = ml.feval(op, ml.ml_get(v1, ml.ml_colon(2, ml.ml_sub(n, 1)), ml.ML_COLON))
            nans = ml.ml_nan(1, ml.size(valuesTemp, 2))
            values = ml.ml_vertcat(nans, valuesTemp, nans)
        else:
            values = ml.feval(op, v1)
        return ml.ml_return_n(_nargout, values, giveUp)

def composeResample2(op: Any = _UNSET, values: Any = _UNSET, pref: Any = _UNSET, f: Any = _UNSET, g: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        giveUp = ml.ml_empty()
        if ml.ml_bool(ml.isempty(values)):
            n = ml.ml_add(ml.ml_mpower(2, ml.ceil(ml.log2(ml.ml_sub(ml.ml_getfield(pref, 'minSamples'), 1)))), 1)
        else:
            pow = ml.log2(ml.ml_sub(ml.size(values, 1), 1))
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(pow, ml.floor(pow))) and ml.ml_bool(ml.ml_gt(pow, 5)))):
                n = ml.ml_add(ml.round(ml.ml_mpower(2, ml.ml_add(ml.floor(pow), 0.5))), 1)
                n = ml.ml_add(ml.ml_sub(n, ml.mod(n, 2)), 1)
            else:
                n = ml.ml_add(ml.ml_mpower(2, ml.ml_add(ml.floor(pow), 1)), 1)
        if ml.ml_bool(ml.ml_gt(n, ml.ml_getfield(pref, 'maxLength'))):
            if ml.ml_bool(ml.isempty(values)):
                n = ml.ml_getfield(pref, 'maxLength')
                giveUp = ml.false
            else:
                giveUp = ml.true
                return ml.ml_return_n(_nargout, values, giveUp)
        else:
            giveUp = ml.false
        f = ml.ml_dispatch('prolong', f, n)
        v1 = f.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
        g = ml.ml_dispatch('prolong', g, n)
        v2 = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        if ml.ml_bool(ml.ml_getfield(pref, 'extrapolate')):
            valuesTemp = ml.feval(op, ml.ml_get(v1, ml.ml_colon(2, ml.ml_sub(n, 1)), ml.ML_COLON), ml.ml_get(v2, ml.ml_colon(2, ml.ml_sub(n, 1)), ml.ML_COLON))
            nans = ml.ml_nan(1, ml.size(valuesTemp, 2))
            values = ml.ml_vertcat(nans, valuesTemp, nans)
        else:
            values = ml.feval(op, v1, v2)
        return ml.ml_return_n(_nargout, values, giveUp)

def composeNested1(op: Any = _UNSET, values: Any = _UNSET, pref: Any = _UNSET, f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if values is not _UNSET:
            values = ml.ml_copy(values)
        giveUp = ml.ml_empty()
        if ml.ml_bool(ml.isempty(values)):
            _out_0, _out_1 = ml.ml_call_nargout(2, composeResample1, op, values, pref, f)
            values = _out_0
            giveUp = _out_1
        else:
            n = ml.ml_sub(ml.ml_mtimes(2, ml.size(values, 1)), 1)
            if ml.ml_bool(ml.ml_gt(n, ml.ml_getfield(pref, 'maxLength'))):
                giveUp = ml.true
                return ml.ml_return_n(_nargout, values, giveUp)
            else:
                giveUp = ml.false
            f = ml.ml_dispatch('prolong', f, n)
            fvalues = f.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
            v1 = ml.ml_get(fvalues, ml.ml_colon(2, ml.ml_sub(ml.ml_end(fvalues, 0, 2), 1), 2), ml.ML_COLON)
            values = ml.ml_set_cow(values, values, ml.ml_colon(1, n, 2), ml.ML_COLON)
            values = ml.ml_set_cow(values, ml.feval(op, v1), ml.ml_colon(2, ml.ml_sub(ml.ml_end(values, 0, 2), 1), 2), ml.ML_COLON)
        return ml.ml_return_n(_nargout, values, giveUp)

def composeNested2(op: Any = _UNSET, values: Any = _UNSET, pref: Any = _UNSET, f: Any = _UNSET, g: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if values is not _UNSET:
            values = ml.ml_copy(values)
        giveUp = ml.ml_empty()
        if ml.ml_bool(ml.isempty(values)):
            _out_0, _out_1 = ml.ml_call_nargout(2, composeResample2, op, values, pref, f, g)
            values = _out_0
            giveUp = _out_1
        else:
            n = ml.ml_sub(ml.ml_mtimes(2, ml.size(values, 1)), 1)
            if ml.ml_bool(ml.ml_gt(n, ml.ml_getfield(pref, 'maxLength'))):
                giveUp = ml.true
                return ml.ml_return_n(_nargout, values, giveUp)
            else:
                giveUp = ml.false
            f = ml.ml_dispatch('prolong', f, n)
            fvalues = f.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
            v1 = ml.ml_get(fvalues, ml.ml_colon(2, ml.ml_sub(ml.ml_end(fvalues, 0, 2), 1), 2), ml.ML_COLON)
            g = ml.ml_dispatch('prolong', g, n)
            gvalues = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
            v2 = ml.ml_get(gvalues, ml.ml_colon(2, ml.ml_sub(ml.ml_end(gvalues, 0, 2), 1), 2), ml.ML_COLON)
            values = ml.ml_set_cow(values, values, ml.ml_colon(1, n, 2), ml.ML_COLON)
            values = ml.ml_set_cow(values, ml.feval(op, v1, v2), ml.ml_colon(2, ml.ml_sub(ml.ml_end(values, 0, 2), 1), 2), ml.ML_COLON)
        return ml.ml_return_n(_nargout, values, giveUp)
