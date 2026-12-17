"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/linop.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
_cls_linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def linop(N: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        L = ml.ml_empty()
        f = ml.ml_empty()
        FAIL = ml.ml_empty()
        linCheck = 1
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'linearize', N, ml.ml_getfield(N, 'init'), ml.ml_empty(), linCheck)
        L = _out_0
        f = _out_1
        isLinear = _out_2
        FAIL = ml.ml_not(ml.all(isLinear))
        if ml.ml_bool((ml.ml_bool(FAIL) and ml.ml_bool(ml.ml_lt(_nargout, 3)))):
            ml.error('CHEBFUN:CHEBOP:linop:nonlinear', 'This does not appear to be a linear operator.')
        L = ml.ml_setfield(L, 'constraint', ml.ml_neg(ml.ml_getfield(L, 'constraint')))
        return ml.ml_return_n(_nargout, L, f, FAIL)
