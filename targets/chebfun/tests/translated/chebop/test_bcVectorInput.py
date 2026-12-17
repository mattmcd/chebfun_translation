"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_bcVectorInput.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_bcVectorInput(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    N = chebop((lambda x, u: ml.ml_add(ml.diff(u, 2), ml.ml_power(u, 2))), ml.ml_horzcat(0.5, 2))
    N = ml.ml_setfield(N, 'lbc', ml.ml_vertcat(0.1, ml.ml_neg(1)))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.abs(ml.ml_sub(ml.ml_get(u, 0.5), 0.1)), ml.abs(ml.ml_add(ml.feval(ml.diff(u), 0.5), 1))), 5e-10), 1)
    N = ml.ml_setfield(N, 'lbc', 0.2)
    N = ml.ml_setfield(N, 'rbc', ml.ml_neg(0.2))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.abs(ml.ml_sub(ml.ml_get(u, 0.5), 0.2)), ml.abs(ml.ml_add(ml.ml_get(u, 2), 0.2))), 1e-13), 2)
    N = chebop((lambda x, u: ml.ml_add(ml.diff(u, 4), ml.sin(u))), ml.ml_horzcat(0.6, 3))
    N = ml.ml_setfield(N, 'lbc', ml.ml_vertcat(0.1, 1, 3.2, ml.ml_neg(2)))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.ml_add(ml.ml_add(ml.abs(ml.ml_sub(ml.ml_get(u, 0.6), 0.1)), ml.abs(ml.ml_sub(ml.feval(ml.diff(u), 0.6), 1))), ml.abs(ml.ml_sub(ml.feval(ml.diff(u, 2), 0.6), 3.2))), ml.abs(ml.ml_add(ml.feval(ml.diff(u, 3), 0.6), 2))), 2e-7), 3)
    N = ml.ml_setfield(N, 'lbc', ml.ml_horzcat(0.1, 1))
    N = ml.ml_setfield(N, 'rbc', ml.ml_horzcat(ml.ml_neg(0.1), 1))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.ml_add(ml.ml_add(ml.abs(ml.ml_sub(ml.ml_get(u, 0.6), 0.1)), ml.abs(ml.ml_sub(ml.feval(ml.diff(u), 0.6), 1))), ml.abs(ml.ml_add(ml.ml_get(u, 3), 0.1))), ml.abs(ml.ml_sub(ml.feval(ml.diff(u), 3), 1))), 1e-11), 4)
    N = ml.ml_setfield(N, 'lbc', ml.ml_empty())
    N = ml.ml_setfield(N, 'rbc', ml.ml_empty())
    N = ml.ml_setfield(N, 'bc', ml.ml_horzcat(0.2, 0.8))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.ml_add(ml.ml_add(ml.abs(ml.ml_sub(ml.ml_get(u, 0.6), 0.2)), ml.abs(ml.ml_sub(ml.feval(ml.diff(u), 0.6), 0.8))), ml.abs(ml.ml_sub(ml.ml_get(u, 3), 0.2))), ml.abs(ml.ml_sub(ml.feval(ml.diff(u), 3), 0.8))), 1e-11), 5)
    N = chebop((lambda x, u, v: ml.ml_vertcat(ml.ml_add(ml.diff(u), v), ml.ml_sub(ml.diff(v), u))))
    N = ml.ml_setfield(N, 'lbc', ml.ml_vertcat(1, 2))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_mldivide, N, 0)
    u = _out_0
    v = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.abs(ml.ml_sub(ml.ml_get(u, ml.ml_neg(1)), 1)), ml.abs(ml.ml_sub(ml.ml_get(v, ml.ml_neg(1)), 2))), 1e-11), 6)
    N = chebop((lambda x, u, v, w, y: ml.ml_vertcat(ml.ml_add(ml.diff(u), v), ml.ml_sub(ml.diff(v), w), ml.ml_sub(ml.diff(w), y), ml.ml_sub(ml.diff(y), u))))
    N = ml.ml_setfield(N, 'rbc', ml.ml_vertcat(1, 2, 4, 3))
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_mldivide, N, 0)
    u = _out_0
    v = _out_1
    w = _out_2
    y = _out_3
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.ml_add(ml.ml_add(ml.abs(ml.ml_sub(ml.ml_get(u, 1), 1)), ml.abs(ml.ml_sub(ml.ml_get(v, 1), 2))), ml.abs(ml.ml_sub(ml.ml_get(w, 1), 4))), ml.abs(ml.ml_sub(ml.ml_get(y, 1), 3))), 1e-11), 7)
    N = chebop((lambda x, u, v, w, y: ml.ml_vertcat(ml.ml_add(ml.diff(u), v), ml.ml_sub(ml.diff(v), w), ml.ml_sub(ml.diff(w), y), ml.ml_sub(ml.diff(y), u))))
    N = ml.ml_setfield(N, 'rbc', ml.ml_vertcat(1, 2, 4, 3))
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_mldivide, N, 0)
    u = _out_0
    v = _out_1
    w = _out_2
    y = _out_3
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.ml_add(ml.ml_add(ml.abs(ml.ml_sub(ml.ml_get(u, 1), 1)), ml.abs(ml.ml_sub(ml.ml_get(v, 1), 2))), ml.abs(ml.ml_sub(ml.ml_get(w, 1), 4))), ml.abs(ml.ml_sub(ml.ml_get(y, 1), 3))), 1e-11), 8)
    N = chebop((lambda x, u, v: ml.ml_vertcat(ml.ml_add(ml.diff(u, 2), v), ml.ml_sub(ml.diff(v), u))))
    N = ml.ml_setfield(N, 'lbc', ml.ml_vertcat(1, 3, 2))
    try:
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_mldivide, N, 0)
        u = _out_0
        v = _out_1
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBOP:parseBC:numberOfConditions'), 9)
    return pass_
