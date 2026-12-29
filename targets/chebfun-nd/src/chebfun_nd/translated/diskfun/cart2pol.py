"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/cart2pol.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cart2pol(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
    c = _out_0
    d = _out_1
    r = _out_2
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        c = ml.ml_dispatch('restrict', c, ml.ml_horzcat(0, 1))
    f = ml.ml_mtimes(ml.ml_mtimes(c, d), ml.ml_transpose(r))
    return f
