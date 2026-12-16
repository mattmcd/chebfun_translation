"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/minandmax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def minandmax(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        vals = ml.ml_empty()
        pos = ml.ml_empty()
        g = chebtech1((lambda f=f: (lambda x: f.feval(x)))())
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, g)
        vals = _out_0
        pos = _out_1
        return ml.ml_return_n(_nargout, vals, pos)
