"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/iscolat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def iscolat(f: Any = _UNSET) -> Any:
    b = ml.ml_empty()
    if ml.ml_bool(ml.isa(f, 'spherefun')):
        domain = ml.ml_getfield(f, 'domain')
        domain = ml.ml_get(domain, ml.ml_colon(3, 4))
    elif ml.ml_bool((ml.ml_bool(ml.isnumeric(f)) and ml.ml_bool(ml.ml_eq(ml.numel(f), 2)))):
        domain = f
    else:
        ml.error('SPHEREFUN:iscolat:unknown', ml.ml_horzcat('Input argument of type %s unknown. ', 'Input should be a spherefun or a vector with 2 elements, of which the ', 'entries are the domain for latitude'), ml.class_(f))
    colat = ml.ml_horzcat(0, ml.pi)
    b = ml.all(ml.ml_eq(ml.ml_sub(domain, colat), 0))
    return b
