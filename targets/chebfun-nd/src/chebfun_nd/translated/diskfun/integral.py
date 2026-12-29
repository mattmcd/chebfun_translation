"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/integral.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def integral(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    I = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        I = 0
        return I
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        I = ml.integral2(f)
    else:
        if ml.ml_bool(ml.ischar(ml.ml_cell_get(varargin, 1))):
            if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'unitcircle')):
                c = chebfun(ml.ml_anon((lambda t: ml.exp(ml.ml_mtimes(1j, t))), '@(t)exp(1i*t)'), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
            else:
                ml.error('CHEBFUN:DISKFUN:INTEGRAL:unrecognizedType', 'Unrecognized line integral type.  Did you mean "unitcircle"')
        else:
            c = ml.ml_cell_get(varargin, 1)
        if ml.ml_bool(ml.ml_not(ml.isa(c, 'chebfun'))):
            I = ml.integral2(f, *(varargin[0] if varargin else ()))
        else:
            c = ml.ml_add(c, ml.ml_mtimes(ml.realmin, 1j))
            I = ml.sum(ml.ml_times(ml.feval(f, c), ml.abs(ml.diff(c))))
    return I
