"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/trigpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')
_root_trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def trigpts(n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        if ml.ml_bool(ml.ml_le(n, 0)):
            x = ml.ml_empty()
            w = ml.ml_empty()
            return ml.ml_return_n(_nargout, x, w)
        x = ml.ml_transpose(ml.linspace(ml.ml_neg(1), 1, ml.ml_add(n, 1)))
        x = ml.ml_set_cow(x, ml.ml_empty(), ml.ml_end(x, 0, 1))
        if ml.ml_bool(ml.ml_gt(_nargout, 1)):
            w = trigtech.quadwts(n)
        return ml.ml_return_n(_nargout, x, w)
