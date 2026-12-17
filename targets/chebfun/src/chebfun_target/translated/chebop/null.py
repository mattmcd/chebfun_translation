"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/null.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def null(N: Any = _UNSET, prefs: Any = _UNSET, nullity: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (N, prefs, nullity) if _a is not _UNSET])
    v = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        nullity = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        prefs = cheboppref()
    elif ml.ml_bool(ml.ml_not(ml.isa(prefs, 'cheboppref'))):
        nullity = prefs
        prefs = cheboppref()
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, linop, N)
    L = _out_0
    ignored = _out_1
    fail = _out_2
    if ml.ml_bool(fail):
        ml.error('CHEBFUN:CHEBOP:null:nonlinear', ml.ml_horzcat('The operator appears to be nonlinear.\\n', 'NULL() supports only linear CHEBOP instances.'))
    prefs = ml.ml_dispatch('determineDiscretization', N, L, prefs)
    v = ml.null(L, prefs, nullity)
    if ml.ml_bool((ml.ml_bool(ml.isa(v, 'chebmatrix')) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(v, 1), 1))))):
        v = chebfun(v)
    return v
