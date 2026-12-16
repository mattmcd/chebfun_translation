"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def compose(f: Any = _UNSET, op: Any = _UNSET, g: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, op, g, data, pref) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        if ml.ml_bool(ml.isa(op, 'bndfun')):
            g = op
            fMapped = ml.ml_get(ml.ml_getfield(ml.ml_getfield(g, 'mapping'), 'Inv', False), ml.ml_getfield(f, 'onefun'))
            f = ml.ml_setfield(f, 'onefun', ml.compose(fMapped, ml.ml_getfield(g, 'onefun')))
        else:
            f = ml.ml_setfield(f, 'onefun', ml.compose(ml.ml_getfield(f, 'onefun'), op))
    elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
        f = ml.ml_setfield(f, 'onefun', ml.compose(ml.ml_getfield(f, 'onefun'), op, ml.ml_getfield(g, 'onefun')))
    else:
        if ml.ml_bool(ml.ml_lt(_nargin, 5)):
            pref = chebfunpref()
        else:
            pref = chebfunpref(pref)
        if ml.ml_bool(ml.isempty(g)):
            f = ml.ml_setfield(f, 'onefun', ml.compose(ml.ml_getfield(f, 'onefun'), op, g, data, pref))
        else:
            f = ml.ml_setfield(f, 'onefun', ml.compose(ml.ml_getfield(f, 'onefun'), op, ml.ml_getfield(g, 'onefun'), data, pref))
    return f
