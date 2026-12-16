"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_removeDeltas.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_removeDeltas(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    x = chebfun((lambda x: x), ml.ml_horzcat(0, 1), pref)
    f = ml.ml_add(ml.ml_dispatch('dirac', ml.ml_sub(x, 0.2)), ml.diff(ml.ml_dispatch('dirac', ml.ml_sub(x, 1)), 2))
    thenorm = ml.norm(ml.ml_dispatch('removeDeltas', f), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(thenorm, ml.Inf), 1)
    f = ml.ml_dispatch('dirac', x)
    val = ml.feval(ml.ml_dispatch('removeDeltas', f), 0)
    pass_ = ml.ml_set(pass_, ml.ml_eq(val, 0), 2)
    f = ml.sin(x)
    g = ml.ml_dispatch('removeDeltas', f)
    pass_ = ml.ml_set(pass_, ml.isequal(f, g), 3)
    return pass_
