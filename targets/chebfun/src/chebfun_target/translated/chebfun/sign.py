"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/sign.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sign(F: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (F, pref) if _a is not _UNSET])
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if ml.ml_bool(ml.isempty(F)):
        return F
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        pref = chebfunpref()
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
        F = ml.ml_set_cow(F, signColumn(ml.ml_get(F, k), pref), k)
    return F

def signColumn(f: Any = _UNSET, pref: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    g = ml.ml_dispatch('addBreaksAtRoots', f, pref)
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(g, 'funs')))):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(g, 'funs'), ml.sign(ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), k), pref), k)
        g = ml.ml_setfield(g, 'funs', _nested_tmp)
    g = ml.ml_setfield(g, 'pointValues', ml.sign(ml.ml_getfield(g, 'pointValues')))
    g = ml.ml_dispatch('merge', g, pref)
    return g
