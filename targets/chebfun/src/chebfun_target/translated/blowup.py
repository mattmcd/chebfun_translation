"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/blowup.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def blowup(on_off: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (on_off,) if _a is not _UNSET])
        varargout = ml.ml_cell()
        default = 1
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 0)) and ml.ml_bool(ml.ischar(on_off)))):
            check = ml.strcmpi(on_off, ml.ml_cell(('on', 'off', '0', '1', '2')))
            if ml.ml_bool(ml.ml_get(check, 1)):
                on_off = default
            elif ml.ml_bool(ml.ml_get(check, 2)):
                on_off = 0
            elif ml.ml_bool(ml.any(ml.ml_get(check, ml.ml_colon(3, ml.ml_end(check, 0, 1))))):
                on_off = ml.eval(on_off)
            else:
                ml.error('CHEBFUN:blowup:charIn', 'Unknown string input to BLOWUP().')
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargout, 0)) and ml.ml_bool(ml.ml_eq(_nargin, 0)))):
            blowupState = getBlowupState()
        elif ml.ml_bool(ml.ml_eq(_nargin, 0)):
            _switch_val = getBlowupState()
            if ml.ml_switch_match(_switch_val, 0):
                ml.disp('BLOWUP = 0: Bounded functions only')
            elif ml.ml_switch_match(_switch_val, 1):
                ml.disp('BLOWUP = 1: Poles are permitted (integer order)')
            elif ml.ml_switch_match(_switch_val, 2):
                ml.disp(ml.ml_horzcat('BLOWUP = 2: ', 'Blowup of integer or non-integer orders permitted (experimental)'))
        else:
            ml.warning('CHEBFUN:blowup:deprecated', ml.ml_horzcat('The BLOWUP() method is deprecated.\\n', 'Please see CHEBFUNPREF documentation for further details.'))
            ml.warning('off', 'CHEBFUN:blowup:deprecated')
            if ml.ml_bool(ml.ml_gt(_nargout, 0)):
                blowupState = getBlowupState()
            if ml.ml_bool(ml.ml_eq(on_off, 0)):
                chebfunpref.setDefaults('blowup', ml.false)
            elif ml.ml_bool(ml.ml_eq(on_off, 1)):
                chebfunpref.setDefaults('blowup', ml.true)
                chebfunpref.setDefaults(ml.ml_cell(('blowupPrefs', 'defaultSingType')), 'pole')
            elif ml.ml_bool(ml.ml_eq(on_off, 2)):
                chebfunpref.setDefaults('blowup', ml.true)
                chebfunpref.setDefaults(ml.ml_cell(('blowupPrefs', 'defaultSingType')), 'sing')
            else:
                ml.error('CHEBFUN:blowup:unknownOption', 'Unknown blowup option: only ON, OFF, 0, 1, 2 are valid options.')
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            varargout = ml.ml_cell_set(varargout, blowupState, 1)
        return ml.ml_unpack_varargout(varargout, _nargout)

def getBlowupState() -> Any:
    state = ml.ml_empty()
    state = ml.ml_getfield(chebfunpref(), 'blowup')
    if ml.ml_bool(state):
        type = ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'blowupPrefs'), 'defaultSingType')
        if ml.ml_bool(ml.any(ml.strcmpi(type, 'sing'))):
            state = 2
    return state
