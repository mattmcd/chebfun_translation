"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigspec/diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diff(disc: Any = _UNSET, m: Any = _UNSET) -> Any:
    D = ml.ml_empty()
    dom = ml.ml_getfield(disc, 'domain')
    N = ml.ml_getfield(disc, 'dimension')
    if ml.ml_bool(ml.ml_eq(m, 0)):
        D = ml.speye(ml.sum(N))
    else:
        rescaleFactor = ml.ml_sub(ml.ml_get(dom, 2), ml.ml_get(dom, 1))
        D = ml.ml_mtimes(trigspec.diffmat(N, m), ml.ml_mpower(ml.ml_mrdivide(ml.ml_mtimes(2, ml.pi), rescaleFactor), m))
    return D
