"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/subsref.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def subsref(A: Any = _UNSET, sr: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        sr1 = ml.ml_get(sr, 1)
        _switch_val = ml.ml_getfield(sr1, 'type')
        if ml.ml_switch_match(_switch_val, '()'):
            varargout = ml.ml_cell_set(varargout, chebmatrix(ml.ml_dispatch('subsref', ml.ml_getfield(A, 'blocks'), sr1)), 1)
        elif ml.ml_switch_match(_switch_val, '{}'):
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_dispatch, 'subsref', ml.ml_getfield(A, 'blocks'), sr1), _cell_idx)
        else:
            varargout = ml.ml_cell_set(varargout, ml.ml_getfield(A, str(ml.ml_getfield(ml.ml_get(sr, 1), 'subs'))), 1)
        if ml.ml_bool(ml.ml_gt(ml.length(sr), 1)):
            varargout = ml.cellfun((lambda sr=sr: (lambda v: ml.ml_dispatch('subsref', v, ml.ml_get(sr, ml.ml_colon(2, ml.ml_end(sr, 0, 1))))))(), varargout, 'uniformOut', ml.false)
        return ml.ml_unpack_varargout(varargout, _nargout)
