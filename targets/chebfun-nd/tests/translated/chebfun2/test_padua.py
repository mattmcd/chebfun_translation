"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_padua.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
paduapts = LazySymbol('chebfun_nd.translated.paduapts', 'paduapts')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_padua(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    seedRNG(0)
    x = paduapts(2)
    pdpts = ml.ml_vertcat(ml.ml_horzcat(1, 0.5), ml.ml_horzcat(1, ml.ml_neg(1)), ml.ml_horzcat(0, 1), ml.ml_horzcat(0, ml.ml_neg(0.5)), ml.ml_horzcat(ml.ml_neg(1), 0.5), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(1)))
    err = ml.ml_set_cow(err, ml.norm(ml.ml_sub(x, pdpts)), 1)
    dom = ml.ml_horzcat(ml.ml_neg(2), 2, ml.ml_neg(2), 7)
    F = chebfun2(ml.rand(4), dom)
    x = paduapts(6, dom)
    f = ml.feval(F, ml.ml_get(x, ml.ML_COLON, 1), ml.ml_get(x, ml.ML_COLON, 2))
    G = chebfun2(f, dom, 'padua')
    err = ml.ml_set_cow(err, ml.norm(ml.ml_sub(F, G)), 2)
    dom = ml.ml_horzcat(ml.ml_neg(1.3), 1, ml.ml_neg(1), 1.5)
    FF = ml.ml_anon((lambda x, y: ml.sin(ml.ml_add(ml.ml_add(ml.ml_times(ml.ml_add(x, 0.3), ml.ml_sub(y, 0.2)), ml.ml_power(x, 2)), 0.4))), '@(x,y)sin((x+.3).*(y-.2)+x.^2+.4)')
    x = paduapts(150, dom)
    f = ml.feval(FF, ml.ml_get(x, ml.ML_COLON, 1), ml.ml_get(x, ml.ML_COLON, 2))
    G = chebfun2(f, dom, 'padua')
    err = ml.ml_set_cow(err, ml.norm(ml.ml_sub(ml.ml_get(FF, 0, 0), ml.ml_get(G, 0, 0))), 3)
    pass_ = ml.ml_lt(err, tol)
    return pass_
