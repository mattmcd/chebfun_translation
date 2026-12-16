"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/bndfun/test_compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_compose(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    x = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), 1000)
    f = bndfun((lambda x: x), ml.struct('domain', dom))
    g = ml.compose(f, ml.sin, ml.ml_empty(), ml.ml_empty(), pref)
    h = (lambda x: ml.sin(x))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(h, x), ml.feval(g, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.max(ml.get(g, 'vscale'))), ml.eps)), 1)
    f = bndfun((lambda x: ml.ml_horzcat(x, x)), ml.struct('domain', dom))
    g = ml.compose(f, ml.sin, ml.ml_empty(), ml.ml_empty(), pref)
    h = (lambda x: ml.ml_horzcat(ml.sin(x), ml.sin(x)))
    err = ml.ml_sub(ml.feval(g, x), ml.ml_get(h, x))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))), 2)
    f = bndfun((lambda x: ml.ml_horzcat(x, ml.ml_power(x, 2))), ml.struct('domain', dom))
    g = ml.compose(f, ml.sin, ml.ml_empty(), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sin(ml.ml_horzcat(x, ml.ml_power(x, 2))), ml.feval(g, x)), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))), 3)
    f = bndfun((lambda x: ml.ml_horzcat(x, x, ml.ml_power(x, 2))), ml.struct('domain', dom))
    g = ml.compose(f, ml.sin, ml.ml_empty(), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sin(ml.ml_horzcat(x, x, ml.ml_power(x, 2))), ml.feval(g, x)), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))), 4)
    f1 = bndfun((lambda x: ml.sin(x)), ml.struct('domain', dom))
    f2 = bndfun((lambda x: ml.cos(x)), ml.struct('domain', dom))
    g = ml.compose(f1, ml.ml_add, f2, ml.ml_empty(), pref)
    h = (lambda x: ml.ml_add(ml.sin(x), ml.cos(x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(h, x), ml.feval(g, x)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))), 5)
    f1 = bndfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), ml.struct('domain', dom))
    f2 = bndfun((lambda x: ml.ml_horzcat(ml.cos(x), ml.exp(x))), ml.struct('domain', dom))
    g = ml.compose(f1, ml.ml_times, f2, ml.ml_empty(), pref)
    h = bndfun((lambda x: ml.ml_horzcat(ml.ml_times(ml.sin(x), ml.cos(x)), ml.ml_times(ml.cos(x), ml.exp(x)))), ml.struct('domain', dom))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, x), ml.feval(g, x))), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))), 6)
    f = bndfun((lambda x: ml.ml_power(x, 2)), ml.struct('domain', dom))
    g = bndfun((lambda x: ml.sin(x)), ml.struct('domain', ml.ml_horzcat(0, ml.ml_mpower(ml.ml_get(dom, 2), 2))))
    h = ml.compose(f, g)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, x), ml.sin(ml.ml_power(x, 2))), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.get(h, 'vscale'), ml.eps)))), 7)
    f = bndfun((lambda x: ml.ml_power(x, 2)), ml.struct('domain', dom))
    g = bndfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), ml.struct('domain', ml.ml_horzcat(0, ml.ml_mpower(ml.ml_get(dom, 2), 2))))
    h = ml.compose(f, g)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, x), ml.ml_horzcat(ml.sin(ml.ml_power(x, 2)), ml.cos(ml.ml_power(x, 2)))), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.get(h, 'vscale'), ml.eps)))), 8)
    f = bndfun((lambda x: ml.ml_horzcat(x, ml.ml_power(x, 2))), ml.struct('domain', dom))
    g = bndfun((lambda x: ml.sin(x)), ml.struct('domain', ml.ml_horzcat(ml.ml_get(dom, 1), ml.ml_mpower(ml.ml_get(dom, 2), 2))))
    h = ml.compose(f, g)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, x), ml.ml_horzcat(ml.sin(x), ml.sin(ml.ml_power(x, 2)))), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.get(h, 'vscale'), ml.eps)))), 9)
    return pass_
