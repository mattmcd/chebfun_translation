"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_chebvar.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebvar(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    # command: chebvar x
    f = ml.sin(x)
    g = chebfun(ml.sin, pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g), ml.inf), ml.eps), 1)
    # command: chebvar x [0 10]
    f = ml.ml_add(ml.sin(ml.ml_power(x, 2)), ml.ml_power(ml.sin(x), 2))
    g = chebfun((lambda x: ml.ml_add(ml.sin(ml.ml_power(x, 2)), ml.ml_power(ml.sin(x), 2))), ml.ml_horzcat(0, 10), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g), ml.inf), ml.ml_mtimes(1e4, ml.eps)), 2)
    # command: chebvar x y z [0 1]
    f = ml.sin(x)
    g = ml.cos(y)
    h = chebfun((lambda x: ml.ml_add(ml.sin(x), ml.cos(x))), ml.ml_horzcat(0, 1), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_add(f, g), h), ml.inf), ml.ml_mtimes(10, ml.eps)), 3)
    return pass_
