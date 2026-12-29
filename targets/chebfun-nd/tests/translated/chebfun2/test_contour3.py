"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_contour3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_contour3(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    x = ml.ml_colon(ml.ml_neg(1), 1, 0.1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x)
    xx = _out_0
    yy = _out_1
    pass_ = 1
    try:
        ml.ml_dispatch('contour3', f)
        ml.ml_dispatch('contour3', f, 5)
        ml.ml_dispatch('contour3', f, ml.ml_horzcat(0.8, 0.8))
        ml.ml_dispatch('contour3', f, 'numpts', 100)
        ml.ml_dispatch('contour3', f, 'pivots', 'r.-')
        ml.ml_dispatch('contour3', xx, yy, f)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = 0
    # command: close all
    return pass_
