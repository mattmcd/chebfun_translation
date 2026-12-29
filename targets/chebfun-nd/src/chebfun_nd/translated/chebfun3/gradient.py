"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/gradient.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def gradient(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        F = chebfun3v(ml.ml_dispatch('diffx', f), ml.ml_dispatch('diffy', f), ml.ml_dispatch('diffz', f))
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((F,))
        else:
            varargout = ml.ml_getfield(F, 'components')
        return ml.ml_unpack_varargout(varargout, _nargout)
