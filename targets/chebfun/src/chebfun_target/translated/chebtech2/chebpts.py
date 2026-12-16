"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech2/chebpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
_root_chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebpts(n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        t = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(n, 0)):
            x = ml.ml_empty()
            w = ml.ml_empty()
            v = ml.ml_empty()
            t = ml.ml_empty()
        elif ml.ml_bool(ml.ml_eq(n, 1)):
            x = 0
            w = 2
            v = 1
            t = ml.ml_mrdivide(ml.pi, 2)
        else:
            m = ml.ml_sub(n, 1)
            x = ml.ml_transpose(ml.sin(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, ml.ml_colon(ml.ml_neg(m), m, 2)), ml.ml_mtimes(2, m))))
            if ml.ml_bool(ml.ml_gt(_nargout, 1)):
                w = chebtech2.quadwts(n)
            if ml.ml_bool(ml.ml_gt(_nargout, 2)):
                v = chebtech2.barywts(n)
            if ml.ml_bool(ml.ml_gt(_nargout, 3)):
                t = chebtech2.angles(n)
        return ml.ml_return_n(_nargout, x, w, v, t)
