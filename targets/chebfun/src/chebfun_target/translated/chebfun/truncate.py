"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/truncate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def truncate(f: Any = _UNSET, n: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    pref = ml.ml_empty()
    dom = ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)))
    if ml.ml_bool(ml.any(ml.ml_ne(dom, ml.ml_horzcat(ml.ml_neg(1), 1)))):
        f = ml.ml_dispatch('newDomain', f, ml.ml_horzcat(ml.ml_neg(1), 1))
    tech = ml.get(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 'tech')
    techStr = ml.func2str(tech)
    xxxxcoeffs = ml.eval(ml.ml_horzcat('@', ml.ml_get(techStr, ml.ml_colon(1, 4)), 'coeffs'))
    c = ml.ml_get(xxxxcoeffs, f, n)
    pref = chebfunpref()
    pref = ml.ml_setfield(pref, 'tech', tech)
    g = chebfun(c, 'coeffs', pref)
    if ml.ml_bool(ml.any(ml.ml_ne(dom, ml.ml_horzcat(ml.ml_neg(1), 1)))):
        g = ml.ml_dispatch('newDomain', g, dom)
    return g
