"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/splitting.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def splitting(on_off: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (on_off,) if _a is not _UNSET])
        varargout = ml.ml_cell()
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargout, 0)) and ml.ml_bool(ml.ml_eq(_nargin, 0)))):
            splitState = ml.ml_getfield(chebfunpref(), 'splitting')
        elif ml.ml_bool(ml.ml_eq(_nargin, 0)):
            _switch_val = ml.ml_getfield(chebfunpref(), 'splitting')
            if ml.ml_switch_match(_switch_val, 1):
                ml.disp('SPLITTING is currently ON.')
            elif ml.ml_switch_match(_switch_val, 0):
                ml.disp('SPLITTING is currently OFF.')
        else:
            ml.warning('CHEBFUN:splitting:deprecated', ml.ml_horzcat("The syntax 'splitting on' is deprecated.\\n", 'Please see CHEBFUNPREF documentation for further details.'))
            ml.warning('off', 'CHEBFUN:splitting:deprecated')
            if ml.ml_bool(ml.ml_gt(_nargout, 0)):
                splitState = ml.ml_getfield(chebfunpref(), 'splitting')
            if ml.ml_bool(ml.strcmpi(on_off, 'on')):
                chebfunpref.setDefaults('splitting', ml.true)
            elif ml.ml_bool(ml.strcmpi(on_off, 'off')):
                chebfunpref.setDefaults('splitting', ml.false)
            else:
                ml.error('CHEBFUN:splitting:UnknownOption', 'Unknown splitting option: only ON and OFF are valid options.')
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            onOffStr = ml.ml_cell(('off', 'on'))
            varargout = ml.ml_cell_set(varargout, ml.ml_cell_get(onOffStr, ml.ml_add(splitState, 1)), 1)
        return ml.ml_unpack_varargout(varargout, _nargout)
