"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/zeroDeltaFun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def zeroDeltaFun(domain: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (domain,) if _a is not _UNSET])
    s = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
        domain = ml.ml_getfield(pref, 'domain')
    f = fun.constructor(0, ml.struct('domain', domain))
    s = deltafun(f, ml.ml_empty(), ml.ml_empty())
    return s
