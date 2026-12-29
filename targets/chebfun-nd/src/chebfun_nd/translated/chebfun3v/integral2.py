"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/integral2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def integral2(F: Any = _UNSET, S: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    if ml.ml_bool(ml.ml_ne(ml.ml_getfield(F, 'nComponents'), 3)):
        ml.error('CHEBFUN:CHEBFUN3V:integral2:dimChebfun3v', 'The chebfun3v object must have 3 components.')
    if ml.ml_bool(ml.isa(S, 'chebfun2v')):
        if ml.ml_bool(ml.ml_ne(ml.ml_getfield(S, 'nComponents'), 3)):
            ml.error('CHEBFUN:CHEBFUN3V:integral2:dimChebfun2v', 'The parametrisation must have 3 components.')
    else:
        ml.error('CHEBFUN:CHEBFUN3V:integral2:notaChebfun2v', 'The parametrisation must be a chebfun2v object.')
    F1 = ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1)
    F2 = ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2)
    F3 = ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 3)
    S1 = ml.ml_get(S, 1)
    S2 = ml.ml_get(S, 2)
    S3 = ml.ml_get(S, 3)
    FS1_handle = (lambda F1=F1, S1=S1, S2=S2, S3=S3: ml.ml_anon((lambda x, y: ml.feval(F1, ml.feval(S1, x, y), ml.feval(S2, x, y), ml.feval(S3, x, y))), '@(x,y)feval(F1,feval(S1,x,y),feval(S2,x,y),feval(S3,x,y))'))()
    FS2_handle = (lambda F2=F2, S1=S1, S2=S2, S3=S3: ml.ml_anon((lambda x, y: ml.feval(F2, ml.feval(S1, x, y), ml.feval(S2, x, y), ml.feval(S3, x, y))), '@(x,y)feval(F2,feval(S1,x,y),feval(S2,x,y),feval(S3,x,y))'))()
    FS3_handle = (lambda F3=F3, S1=S1, S2=S2, S3=S3: ml.ml_anon((lambda x, y: ml.feval(F3, ml.feval(S1, x, y), ml.feval(S2, x, y), ml.feval(S3, x, y))), '@(x,y)feval(F3,feval(S1,x,y),feval(S2,x,y),feval(S3,x,y))'))()
    FS = chebfun2v(FS1_handle, FS2_handle, FS3_handle, ml.ml_getfield(S1, 'domain'))
    dS = ml.ml_dispatch('normal', S)
    v = ml.ml_dispatch('sum2', ml.dot(FS, dS))
    return v
