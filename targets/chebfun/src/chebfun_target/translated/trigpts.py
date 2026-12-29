"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/trigpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def trigpts(n: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (n, dom) if _a is not _UNSET])
        x = ml.ml_empty()
        w = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 1)) or ml.ml_bool(ml.ml_le(n, 0)))):
            x = ml.ml_empty()
            w = ml.ml_empty()
            return ml.ml_return_n(_nargout, x, w)
        x = ml.ml_transpose(ml.linspace(ml.ml_neg(ml.pi), ml.pi, ml.ml_add(n, 1)))
        x = ml.ml_rdivide(x, ml.pi)
        x = ml.ml_mrdivide(ml.ml_sub(x, ml.ml_get(x, ml.ml_colon(ml.ml_end(x, 0, 1), 1, ml.ml_neg(1)))), 2)
        x = ml.ml_set_cow(x, ml.ml_empty(), ml.ml_end(x, 0, 1))
        if ml.ml_bool(ml.ml_gt(_nargout, 1)):
            w = trigtech.quadwts(n)
        if ml.ml_bool(ml.ml_gt(_nargin, 1)):
            x = ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2))), x), 2), ml.mean(ml.ml_get(dom, ml.ml_colon(1, 2))))
            if ml.ml_bool(ml.ml_gt(_nargout, 1)):
                w = ml.ml_mrdivide(ml.ml_mtimes(w, ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2)))), 2)
        return ml.ml_return_n(_nargout, x, w)
