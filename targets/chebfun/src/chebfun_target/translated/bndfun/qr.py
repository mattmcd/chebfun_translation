"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/qr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def qr(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if f is not _UNSET:
            f = ml.ml_copy(f)
        Q = ml.ml_empty()
        R = ml.ml_empty()
        E = ml.ml_empty()
        if ml.ml_bool(ml.isempty(f)):
            Q = ml.ml_empty()
            R = ml.ml_empty()
            E = ml.ml_empty()
            return ml.ml_return_n(_nargout, Q, R, E)
        Q = f
        rescaleFactor = ml.ml_mtimes(0.5, ml.diff(ml.ml_getfield(f, 'domain')))
        if ml.ml_bool(ml.ml_eq(_nargout, 3)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.qr, ml.ml_getfield(f, 'onefun'), *(varargin[0] if varargin else ()))
            Q = ml.ml_setfield(Q, 'onefun', _out_0)
            R = _out_1
            E = _out_2
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_getfield(f, 'onefun'), *(varargin[0] if varargin else ()))
            Q = ml.ml_setfield(Q, 'onefun', _out_0)
            R = _out_1
        Q = ml.ml_mrdivide(Q, ml.sqrt(rescaleFactor))
        R = ml.ml_mtimes(R, ml.sqrt(rescaleFactor))
        return ml.ml_return_n(_nargout, Q, R, E)
