"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/tand.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3t = LazySymbol('chebfun_nd.translated.chebfun3t._class', 'chebfun3t')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def tand(f: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.isempty(f)):
        return f
    op = (lambda f=f: ml.ml_anon((lambda x, y, z: ml.tand(ml.feval(f, x, y, z))), '@(x,y,z)tand(feval(f,x,y,z))'))()
    f = chebfun3t(op, ml.ml_getfield(f, 'domain'))
    return f
