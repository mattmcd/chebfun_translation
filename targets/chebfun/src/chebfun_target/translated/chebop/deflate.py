"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/deflate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def deflate(N: Any = _UNSET, r: Any = _UNSET, p: Any = _UNSET, alp: Any = _UNSET, type: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (N, r, p, alp, type) if _a is not _UNSET])
    if N is not _UNSET:
        N = ml.ml_copy(N)
    if ml.ml_bool(ml.ml_lt(_nargin, 5)):
        type = 'L2'
    if ml.ml_bool(ml.isa(r, 'chebfun')):
        r = chebmatrix(r)
    ml.assert_(ml.ml_le(ml.nargin(ml.ml_getfield(N, 'op')), 2), 'CHEBFUN:CHEBOP:deflate:nargin', 'Currently, CHEBOP deflation only supports scalar problems.')
    if ml.ml_bool(ml.ml_eq(ml.nargin(ml.ml_getfield(N, 'op')), 1)):
        N = ml.ml_setfield(N, 'op', (lambda N=N, alp=alp, p=p, r=r, type=type: (lambda x, u: ml.ml_dispatch('deflationFun', ml.ml_get(ml.ml_getfield(N, 'op', False), u), u, r, p, alp, type)))())
    else:
        N = ml.ml_setfield(N, 'op', (lambda N=N, alp=alp, p=p, r=r, type=type: (lambda x, u: ml.ml_dispatch('deflationFun', ml.ml_get(ml.ml_getfield(N, 'op', False), x, u), u, r, p, alp, type)))())
    return N
