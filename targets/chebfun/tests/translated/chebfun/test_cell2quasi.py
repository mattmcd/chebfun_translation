"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_cell2quasi.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
quasimatrix = LazySymbol('chebfun_target.translated.quasimatrix', 'quasimatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cell2quasi(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    x35 = chebfun((lambda x: x), ml.ml_horzcat(3, 5), pref)
    Q = quasimatrix(ml.ml_cell((x35, 2)))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(ml.ml_get(Q, ml.ML_COLON, 2), 'domain'), ml.ml_horzcat(3, 5))), 1)
    return pass_
