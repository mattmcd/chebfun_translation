"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def compose(f: Any = _UNSET, op: Any = _UNSET, g: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, op, g, data, pref) if _a is not _UNSET])
    if ml.ml_bool(ml.ml_lt(_nargin, 5)):
        pref = chebfunpref()
    else:
        pref = chebfunpref(pref)
    if ml.ml_bool(ml.ml_lt(_nargin, 4)):
        data = ml.struct()
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(g)))):
        nfuns = 1
    else:
        nfuns = 2
    if ml.ml_bool(ml.ml_eq(nfuns, 2)):
        if ml.ml_bool(ml.ml_ne(ml.size(f, 2), ml.size(g, 2))):
            ml.error('CHEBFUN:SINGFUN:compose:dim', 'Matrix dimensions must agree.')
    elif ml.ml_bool((ml.ml_bool(ml.isa(op, 'smoothfun')) or ml.ml_bool(ml.isa(op, 'singfun')))):
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.size(op, 2), 1)) and ml.ml_bool(ml.ml_gt(ml.size(f, 2), 1)))):
            ml.error('CHEBFUN:SINGFUN:compose:arrval', 'Cannot compose two array-valued ONEFUN objects.')
    if ml.ml_bool(ml.ml_eq(nfuns, 1)):
        op = (lambda f=f, op=op: (lambda x: ml.feval(op, ml.feval(f, x))))()
    else:
        op = (lambda f=f, g=g, op=op: (lambda x: ml.feval(op, ml.feval(f, x), ml.feval(g, x))))()
    f = singfun(op, data, pref)
    f = ml.ml_dispatch('simplify', f)
    f = ml.ml_dispatch('singFun2SmoothFun', f)
    return f
