"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/chebvals2chebvals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebvals2chebvals(vin: Any = _UNSET, kind1: Any = _UNSET, kind2: Any = _UNSET) -> Any:
    vout = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(kind1, kind2)):
        vout = vin
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(kind1, 1)) and ml.ml_bool(ml.ml_eq(kind2, 2)))):
        c = chebtech1.vals2coeffs(vin)
        vout = chebtech2.coeffs2vals(c)
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(kind1, 2)) and ml.ml_bool(ml.ml_eq(kind2, 1)))):
        c = chebtech2.vals2coeffs(vin)
        vout = chebtech1.coeffs2vals(c)
    else:
        ml.error('CHEBFUN:chebvals2chebcoeffs:kind', 'Invalid chebkind.')
    return vout
