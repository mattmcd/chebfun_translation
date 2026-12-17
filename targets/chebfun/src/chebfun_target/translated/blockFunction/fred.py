"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@blockFunction/fred.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
blockFunction = LazySymbol('chebfun_target.translated.blockFunction._class', 'blockFunction')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fred(kernel: Any = _UNSET, A: Any = _UNSET, oneVar: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (kernel, A, oneVar) if _a is not _UNSET])
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        oneVar = ml.false
    if ml.ml_bool(oneVar):
        k = (lambda kernel=kernel: (lambda x, y: ml.ml_get(kernel, x)))()
    else:
        k = kernel
    f = blockFunction((lambda A=A, k=k: (lambda z: applyFred(z, ml.ml_getfield(A, 'domain'), k)))())
    return f

def applyFred(u: Any = _UNSET, d: Any = _UNSET, kernel: Any = _UNSET) -> Any:
    Fu = ml.ml_empty()
    nrmu = ml.norm(u)
    int = (lambda d=d, kernel=kernel, u=u: (lambda x: ml.sum(chebfun((lambda kernel=kernel, u=u, x=x: (lambda y: ml.ml_times(ml.feval(u, y), ml.ml_get(kernel, x, y))))(), d))))()
    Fu = chebfun(int, d, 'sampleTest', ml.false, 'resampling', 'off', 'vectorize', 'vscale', nrmu)
    return Fu
