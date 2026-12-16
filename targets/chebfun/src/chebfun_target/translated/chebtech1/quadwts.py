"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech1/quadwts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def quadwts(n: Any = _UNSET) -> Any:
    w = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(n, 0)):
        w = ml.ml_empty()
    elif ml.ml_bool(ml.ml_eq(n, 1)):
        w = 2
    else:
        m = ml.ml_rdivide(2, ml.ml_horzcat(1, ml.ml_sub(1, ml.ml_power(ml.ml_colon(2, ml.ml_sub(n, 1), 2), 2))))
        if ml.ml_bool(ml.mod(n, 2)):
            c = ml.ml_horzcat(m, ml.ml_neg(ml.ml_get(m, ml.ml_colon(ml.ml_mrdivide(ml.ml_add(n, 1), 2), 2, ml.ml_neg(1)))))
        else:
            c = ml.ml_horzcat(m, 0, ml.ml_neg(ml.ml_get(m, ml.ml_colon(ml.ml_mrdivide(n, 2), 2, ml.ml_neg(1)))))
        v = ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(1j, ml.ml_colon(0, ml.ml_sub(n, 1))), ml.pi), n))
        c = ml.ml_times(c, v)
        w = ml.real(ml.ifft(c))
    return w
