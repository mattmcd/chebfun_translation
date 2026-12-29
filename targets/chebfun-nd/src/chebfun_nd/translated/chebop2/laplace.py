"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/laplace.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def laplace(dom: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (dom,) if _a is not _UNSET])
    N = ml.ml_empty()
    N = chebop2()
    if ml.ml_bool(ml.ml_gt(_nargin, 0)):
        N = ml.ml_setfield(N, 'domain', dom)
    else:
        N = ml.ml_setfield(N, 'domain', ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    N = ml.ml_setfield(N, 'op', ml.ml_anon((lambda u: ml.ml_dispatch('lap', u)), '@(u)lap(u)'))
    N = ml.ml_setfield(N, 'coeffs', ml.ml_vertcat(ml.ml_horzcat(0, 0, 1), ml.ml_horzcat(0, 0, 0), ml.ml_horzcat(1, 0, 0)))
    N = ml.ml_setfield(N, 'xorder', 2)
    N = ml.ml_setfield(N, 'yorder', 2)
    N = ml.ml_setfield(N, 'rhs', 0)
    return N
