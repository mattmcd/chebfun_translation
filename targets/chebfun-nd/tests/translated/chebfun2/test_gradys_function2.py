"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_gradys_function2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_gradys_function2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    g = ml.ml_anon((lambda x, y: ml.exp(ml.ml_rdivide(ml.ml_neg(ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.2), 2), ml.ml_power(ml.ml_sub(y, 0.33), 2))), ml.max(ml.ml_sub(1, ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.2), 2), ml.ml_power(ml.ml_sub(y, 0.33), 2))), 0)))), '@(x,y)exp(-((x-0.2).^2+(y-0.33).^2)./max(1-((x-0.2).^2+(y-0.33).^2),0))')
    f = chebfun2(g, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, ml.ml_neg(ml.pi), ml.pi))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.linspace(ml.ml_neg(ml.pi), ml.pi, 101))
    xx = _out_0
    yy = _out_1
    err = ml.ml_sub(ml.ml_get(g, xx, yy), ml.ml_get(f, xx, yy))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(2e3, tol)), 1)
    return pass_
