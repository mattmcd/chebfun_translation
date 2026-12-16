"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_extractColumns.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_extractColumns(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), pref)
    g = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), pref)
    h = ml.ml_dispatch('extractColumns', f, ml.ml_colon(1, 2))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.size(h, 2), 2)) and ml.ml_bool(ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(g, h)), ml.eps)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(g, 'pointValues'), ml.ml_getfield(h, 'pointValues')), ml.inf), ml.eps))), 1)
    h = ml.ml_get(f, ml.ML_COLON, ml.ml_colon(1, 2))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.size(h, 2), 2)) and ml.ml_bool(ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(g, h)), ml.eps)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(g, 'pointValues'), ml.ml_getfield(h, 'pointValues')), ml.inf), ml.eps))), 2)
    g = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.sin(x), ml.exp(x), ml.cos(x))), pref)
    h = ml.ml_dispatch('extractColumns', f, ml.ml_horzcat(1, 1, 3, 2))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.size(h, 2), 4)) and ml.ml_bool(ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(g, h)), ml.ml_mtimes(1e1, ml.eps))))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(g, 'pointValues'), ml.ml_getfield(h, 'pointValues')), ml.inf), ml.ml_mtimes(1e1, ml.eps)))), 3)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    domCheck = ml.ml_horzcat(ml.ml_neg(1e6), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)))
    opg = (lambda x: ml.ml_horzcat(ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x), ml.exp(x)))
    f = chebfun(op, dom)
    g = ml.ml_dispatch('extractColumns', f, ml.ml_horzcat(2, 3, 3, 1))
    gVals = ml.feval(g, x)
    gExact = ml.ml_get(opg, x)
    err = ml.ml_sub(gVals, gExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', f))), 4)
    return pass_
