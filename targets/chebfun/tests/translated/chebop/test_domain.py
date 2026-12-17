"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_domain.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_domain(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    dom = ml.ml_horzcat(0, 2)
    try:
        chebop((lambda u: ml.ml_add(ml.diff(u, 2), u)), ml.ml_ctranspose(dom))
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBOP:CHEBOP:domain'), 1)
    N = chebop((lambda u: ml.ml_add(ml.diff(u, 2), u)))
    try:
        N = ml.ml_setfield(N, 'domain', ml.ml_ctranspose(dom))
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBOP:SET:domain'), 2)
    N = chebop((lambda u: ml.ml_add(ml.diff(u, 2), u)), dom)
    N = ml.ml_setfield(N, 'bc', 0)
    u1 = ml.ml_mldivide(N, 1)
    N = chebop((lambda u: ml.ml_add(ml.diff(u, 2), u)))
    N = ml.ml_setfield(N, 'domain', dom)
    N = ml.ml_setfield(N, 'bc', 0)
    u2 = ml.ml_mldivide(N, 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(u1, u2)), 0), 3)
    return pass_
