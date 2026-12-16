"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/happinessCheck.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def happinessCheck(f: Any = _UNSET, op: Any = _UNSET, values: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, op, values, data, pref) if _a is not _UNSET])
        if data is not _UNSET:
            data = ml.ml_copy(data)
        ishappy = ml.ml_empty()
        cutoff = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            op = ml.ml_empty()
            pref = f.techPref()
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.isstruct(op)))):
            pref = op
            op = ml.ml_empty()
        elif ml.ml_bool(ml.ml_lt(_nargin, 5)):
            pref = f.techPref()
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            values = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 4)):
            data = ml.struct()
        data = trigtech.parseDataInputs(data)
        data = ml.ml_setfield(data, 'vscale', ml.max(ml.ml_getfield(data, 'vscale'), ml.ml_dispatch('vscale', f)))
        if ml.ml_bool(ml.strcmpi(ml.ml_getfield(pref, 'happinessCheck'), 'standard')):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'standardCheck', f, values, data, pref)
            ishappy = _out_0
            cutoff = _out_1
        elif ml.ml_bool(ml.strcmpi(ml.ml_getfield(pref, 'happinessCheck'), 'classic')):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'classicCheck', f, values, data, pref)
            ishappy = _out_0
            cutoff = _out_1
        elif ml.ml_bool(ml.strcmpi(ml.ml_getfield(pref, 'happinessCheck'), 'plateau')):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'plateauCheck', f, values, data, pref)
            ishappy = _out_0
            cutoff = _out_1
        elif ml.ml_bool(ml.strcmpi(ml.ml_getfield(pref, 'happinessCheck'), 'strict')):
            ml.error('CHEBFUN:TRIGTECH:happinessCheck:strictCheck', 'Strict check not implemented for TRIGTECH.  Please use classic check.')
        elif ml.ml_bool(ml.strcmpi(ml.ml_getfield(pref, 'happinessCheck'), 'loose')):
            ml.error('CHEBFUN:TRIGTECH:happinessCheck:looseCheck', 'Loose check not implemented for TRIGTECH.  Please use classic check.')
        else:
            checker = ml.ml_getfield(pref, 'happinessCheck')
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_get, checker, f, values, data, pref)
            ishappy = _out_0
            cutoff = _out_1
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ishappy) and ml.ml_bool(ml.ml_not(ml.isempty(op))))) and ml.ml_bool(ml.ml_not(ml.isnumeric(op))))) and ml.ml_bool(ml.ml_getfield(pref, 'sampleTest')))):
            ishappy = ml.ml_dispatch('sampleTest', op, f, pref)
            if ml.ml_bool(ml.ml_not(ishappy)):
                cutoff = ml.size(ml.ml_getfield(f, 'values'), 1)
        return ml.ml_return_n(_nargout, ishappy, cutoff)
