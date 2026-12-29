"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/size.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def size(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
        varargout = ml.ml_cell()
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 1)) and ml.ml_bool(ml.ml_le(_nargout, 1)))):
            varargout = ml.ml_cell((ml.ml_horzcat(ml.Inf, ml.Inf, ml.Inf),))
        elif ml.ml_bool((ml.ml_bool(ml.ml_le(_nargin, 1)) and ml.ml_bool(ml.ml_eq(_nargout, 3)))):
            varargout = ml.ml_cell((ml.Inf, ml.Inf, ml.Inf))
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(dim, 1)) or ml.ml_bool(ml.ml_eq(dim, 2)))) or ml.ml_bool(ml.ml_eq(dim, 3)))))):
            varargout = ml.ml_cell((ml.Inf,))
        else:
            ml.error('CHEBFUN:CHEBFUN3:size:outputs', 'Too many output arguments.')
        return ml.ml_unpack_varargout(varargout, _nargout)
