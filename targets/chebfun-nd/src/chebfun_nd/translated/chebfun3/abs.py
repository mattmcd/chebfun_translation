"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/abs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from ._private.singleSignTest import singleSignTest as _priv_singleSignTest

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def abs(f: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool(ml.isreal(f)):
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, _priv_singleSignTest, f)
        ss = _out_0
        ispos = _out_2
        if ml.ml_bool(ss):
            if ml.ml_bool(ispos):
                return f
            else:
                f = ml.ml_neg(f)
                return f
        elif ml.ml_bool(ml.ml_not(ss)):
            ml.error('CHEBFUN:CHEBFUN3:abs:notSmooth', 'Sign change detected. Unable to represent the result.')
    else:
        f = ml.compose(f, ml.abs)
    return f
