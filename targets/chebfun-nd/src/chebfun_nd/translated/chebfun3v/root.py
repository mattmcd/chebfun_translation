"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/root.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def root(F: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(F)):
            varargout = ml.ml_cell((ml.ml_empty(),))
            return ml.ml_unpack_varargout(varargout, _nargout)
        f = ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1)
        g = ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2)
        h = ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 3)
        r = ml.ml_dispatch('root', f, g, h)
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell_set(varargout, r, 1)
        else:
            varargout = ml.ml_cell((ml.ml_get(r, 1), ml.ml_get(r, 2), ml.ml_get(r, 3)))
        return ml.ml_unpack_varargout(varargout, _nargout)
