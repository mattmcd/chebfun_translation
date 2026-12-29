"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/chebpolyplot2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebpolyplot2(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        ml.warning('CHEBFUN:CHEBFUN2:chebpolyplot2:deprecated', 'CHEBPOLYPLOT2 is deprecated. Please use PLOTCOEFFS2 instead.')
        ml.warning('off', 'CHEBFUN:CHEBFUN2:chebpolyplot2:deprecated')
        _cell_idx = ml.ml_colon(1, _nargout)
        varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(ml.ml_nargout_count(_cell_idx), ml.ml_dispatch, 'plotcoeffs2', *(varargin[0] if varargin else ())), _cell_idx)
        return ml.ml_unpack_varargout(varargout, _nargout)
