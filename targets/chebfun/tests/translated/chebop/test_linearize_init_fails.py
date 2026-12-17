"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_linearize_init_fails.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_linearize_init_fails(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    N = chebop(0, 1)
    N = ml.ml_setfield(N, 'op', (lambda u: ml.ml_sub(ml.diff(u), ml.sqrt(u))))
    N = ml.ml_setfield(N, 'lbc', 1)
    u = ml.ml_mldivide(N, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(N, u), 1)), 1e-10), 1)
    N = chebop(0, 1)
    N = ml.ml_setfield(N, 'op', (lambda u: ml.ml_sub(ml.diff(u), ml.sqrt(u))))
    N = ml.ml_setfield(N, 'bc', (lambda u: ml.ml_sub(ml.ml_get(u, 0), 1)))
    try:
        u = ml.ml_mldivide(N, 1)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBOP:linearize:invalidInitialGuess'), 2)
    N = chebop(0, 1)
    N = ml.ml_setfield(N, 'op', (lambda u: ml.ml_sub(ml.diff(u), ml.sqrt(u))))
    N = ml.ml_setfield(N, 'lbc', 1)
    try:
        u = ml.ml_dispatch('solvebvp', N, 1)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBOP:linearize:invalidInitialGuess'), 3)
    N = chebop(0, 1)
    N = ml.ml_setfield(N, 'op', (lambda u: ml.ml_sub(ml.diff(u, 2), ml.sqrt(u))))
    N = ml.ml_setfield(N, 'bc', 1)
    try:
        u = ml.ml_mldivide(N, 1)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBOP:linearize:invalidInitialGuess'), 4)
    N = chebop(0, 1)
    N = ml.ml_setfield(N, 'op', (lambda u: ml.ml_sub(ml.diff(u, 2), ml.ml_rdivide(1, u))))
    N = ml.ml_setfield(N, 'bc', 1)
    try:
        u = ml.ml_mldivide(N, 1)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBOP:linearize:invalidInitialGuess'), 5)
    N = chebop(0, 1)
    N = ml.ml_setfield(N, 'op', (lambda x, u, v: ml.ml_vertcat(ml.ml_sub(ml.diff(u, 2), ml.sqrt(v)), ml.ml_add(ml.diff(v, 2), ml.ml_rdivide(1, u)))))
    N = ml.ml_setfield(N, 'lbc', (lambda u, v: ml.ml_vertcat(ml.ml_sub(u, 1), ml.ml_sub(ml.diff(u), 0.1), ml.ml_sub(v, 2), ml.ml_add(ml.diff(v), 0.2))))
    uv = ml.ml_mldivide(N, ml.ml_vertcat(1, 2))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(N, uv), ml.ml_vertcat(1, 2))), 1e-8), 6)
    N = chebop(0, 1)
    N = ml.ml_setfield(N, 'op', (lambda x, u, v: ml.ml_vertcat(ml.ml_sub(ml.diff(u, 2), ml.sqrt(v)), ml.ml_add(ml.diff(v, 2), ml.ml_rdivide(1, u)))))
    N = ml.ml_setfield(N, 'bc', (lambda x, u, v: ml.ml_vertcat(ml.ml_sub(ml.ml_get(u, 0), 1), ml.ml_add(ml.ml_get(u, 1), 1), ml.ml_sub(ml.ml_get(v, 0), 2), ml.ml_sub(ml.ml_get(v, 0), 3))))
    try:
        uv = ml.ml_mldivide(N, 1)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBOP:linearize:invalidInitialGuess'), 7)
    return pass_
