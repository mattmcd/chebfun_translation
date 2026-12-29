"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/coeffs2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs2(f: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, m, n) if _a is not _UNSET])
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell()
            return ml.ml_unpack_varargout(varargout, _nargout)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        C = _out_0
        D = _out_1
        R = _out_2
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            U = ml.ml_getfield(C, 'coeffs')
            R = ml.ml_getfield(R, 'coeffs')
        else:
            if ml.ml_bool(ml.ml_eq(_nargin, 2)):
                n = m
            U = chebtech2.alias(ml.ml_getfield(C, 'coeffs'), n)
            R = trigtech.alias(ml.ml_getfield(R, 'coeffs'), m)
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((ml.ml_mtimes(ml.ml_mtimes(U, D), ml.ml_transpose(R)),))
        elif ml.ml_bool(ml.ml_le(_nargout, 3)):
            varargout = ml.ml_cell((U, D, R))
        else:
            ml.error('DISKFUN:COEFFS:NARGOUT', 'Too many output arguments')
        return ml.ml_unpack_varargout(varargout, _nargout)
