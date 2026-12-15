"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech2/chebpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.chebtech2.angles import angles as _angles
from chebfun_target.translated.chebtech2.barywts import barywts as _barywts
from chebfun_target.translated.chebtech2.quadwts import quadwts as _quadwts

_UNSET: Any = object()

def chebpts(n: Any = _UNSET) -> Any:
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
        if ml.ml_bool(ml.ml_gt(ml.nargout(), 1)):
            w = _quadwts(n)
        if ml.ml_bool(ml.ml_gt(ml.nargout(), 2)):
            v = _barywts(n)
        if ml.ml_bool(ml.ml_gt(ml.nargout(), 3)):
            t = _angles(n)
    return ml.ml_return(x, w, v, t)
