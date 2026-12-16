"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/extractBoundaryRoots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def extractBoundaryRoots(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if f is not _UNSET:
            f = ml.ml_copy(f)
        rootsLeft = ml.ml_empty()
        rootsRight = ml.ml_empty()
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'extractBoundaryRoots', ml.ml_getfield(f, 'smoothPart'), *(varargin[0] if varargin else ()))
        f = ml.ml_setfield(f, 'smoothPart', _out_0)
        rootsLeft = _out_1
        rootsRight = _out_2
        f = ml.ml_setfield(f, 'exponents', ml.ml_add(ml.ml_getfield(f, 'exponents'), ml.ml_horzcat(rootsLeft, rootsRight)))
        return ml.ml_return_n(_nargout, f, rootsLeft, rootsRight)
