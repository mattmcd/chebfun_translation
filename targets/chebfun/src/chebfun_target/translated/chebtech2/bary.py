"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech2/bary.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.bary import bary as _bary_core
from chebfun_target.translated.chebtech2.barywts import barywts as _barywts
from chebfun_target.translated.chebtech2.chebpts import chebpts as _chebpts

_UNSET: Any = object()

def bary(x: Any = _UNSET, fvals: Any = _UNSET) -> Any:
    fx = ml.ml_empty()
    n = ml.size(fvals, 1)
    xk = _chebpts(n)
    vk = _barywts(n)
    fx = _bary_core(x, fvals, xk, vk)
    return fx
