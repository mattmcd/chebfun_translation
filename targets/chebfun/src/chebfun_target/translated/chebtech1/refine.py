"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech1/refine.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def refine(op: Any = _UNSET, values: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (op, values, pref) if _a is not _UNSET])
        giveUp = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            pref = chebtech.techPref()
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            values = ml.ml_empty()
        refFunc = ml.ml_getfield(pref, 'refinementFunction')
        if ml.ml_bool(ml.strcmpi(refFunc, 'nested')):
            _out_0, _out_1 = ml.ml_call_nargout(2, refineNested, op, values, pref)
            values = _out_0
            giveUp = _out_1
        elif ml.ml_bool(ml.strcmpi(refFunc, 'resampling')):
            _out_0, _out_1 = ml.ml_call_nargout(2, refineResampling, op, values, pref)
            values = _out_0
            giveUp = _out_1
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_get, refFunc, op, values, pref)
            values = _out_0
            giveUp = _out_1
        values = ml.double(values)
        return ml.ml_return_n(_nargout, values, giveUp)

def refineResampling(op: Any = _UNSET, values: Any = _UNSET, pref: Any = _UNSET) -> Any:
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
        x = chebtech1.chebpts(n)
        values = ml.feval(op, x)
        return ml.ml_return_n(_nargout, values, giveUp)

def refineNested(op: Any = _UNSET, values: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if values is not _UNSET:
            values = ml.ml_copy(values)
        giveUp = ml.ml_empty()
        if ml.ml_bool(ml.isempty(values)):
            _out_0, _out_1 = ml.ml_call_nargout(2, refineResampling, op, values, pref)
            values = _out_0
            giveUp = _out_1
        else:
            n = ml.size(values, 1)
            if ml.ml_bool((ml.ml_bool(ml.ml_lt(n, ml.ml_getfield(pref, 'maxLength'))) and ml.ml_bool(ml.ml_gt(ml.ml_mtimes(3, n), ml.ml_getfield(pref, 'maxLength'))))):
                n = ml.ml_getfield(pref, 'maxLength')
                x = chebtech1.chebpts(n)
                values = ml.feval(op, x)
                giveUp = ml.false
            elif ml.ml_bool(ml.ml_lt(n, ml.ml_getfield(pref, 'maxLength'))):
                n = ml.ml_mtimes(3, n)
                x = chebtech1.chebpts(n)
                x1 = ml.ml_get(x, ml.ml_colon(1, ml.ml_sub(ml.ml_end(x, 0, 1), 2), 3))
                x3 = ml.ml_get(x, ml.ml_colon(3, ml.ml_end(x, 0, 1), 3))
                oldValues = values
                values = ml.ml_set_cow(values, ml.feval(op, x1), ml.ml_colon(1, n, 3), ml.ML_COLON)
                values = ml.ml_set_cow(values, ml.feval(op, x3), ml.ml_colon(3, n, 3), ml.ML_COLON)
                values = ml.ml_set_cow(values, oldValues, ml.ml_colon(2, n, 3), ml.ML_COLON)
                giveUp = ml.false
            else:
                giveUp = ml.true
                return ml.ml_return_n(_nargout, values, giveUp)
        return ml.ml_return_n(_nargout, values, giveUp)
