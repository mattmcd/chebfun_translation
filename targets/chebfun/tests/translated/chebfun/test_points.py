"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_points.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_points(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    n = 10
    tol = ml.ml_mtimes(10, ml.eps)
    r = ml.rand(n, 1)
    dom = ml.ml_horzcat(0, 1)
    for k in ml.ml_iter(ml.ml_colon(1, 2)):
        f = chebfun(r, dom, 'chebkind', k)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(f, 'points'), chebpts(n, dom, k))), tol), k)
    return pass_
