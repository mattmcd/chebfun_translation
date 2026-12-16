"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_fix.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_fix(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.fix(chebfun())), 1)
    f = chebfun((lambda x: ml.ml_mtimes(2, ml.sin(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1), pref)
    g = ml.fix(f)
    g_exact = (lambda x: ml.fix(ml.ml_mtimes(2, ml.sin(x))))
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 2)
    f = chebfun((lambda x: ml.exp(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1), pref)
    g = ml.fix(f)
    g_exact = (lambda x: ml.fix(ml.exp(x)))
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 3)
    f2 = ml.ml_mtimes(1j, f)
    g = ml.fix(f2)
    g_exact = (lambda x: ml.fix(ml.ml_mtimes(1j, ml.exp(x))))
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 4)
    f3 = ml.ml_add(f, ml.ml_mtimes(1j, f))
    g = ml.fix(f3)
    g_exact = (lambda x: ml.fix(ml.ml_add(ml.exp(x), ml.ml_mtimes(1j, ml.exp(x)))))
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 5)
    f = chebfun((lambda x: ml.ml_horzcat(ml.ml_mtimes(2, ml.sin(x)), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1), pref)
    g = ml.fix(f)
    g_exact = (lambda x: ml.fix(ml.ml_horzcat(ml.ml_mtimes(2, ml.sin(x)), ml.exp(x))))
    err = ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x))
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 6)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    domCheck = ml.ml_horzcat(ml.ml_neg(1e6), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_times(x, ml.exp(x)))
    f = chebfun(op, dom)
    fVals = ml.feval(f, x)
    opExact = (lambda op=op: (lambda x: ml.fix(ml.ml_get(op, x))))()
    fExact = ml.ml_get(opExact, x)
    err = ml.ml_sub(fVals, fExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', f))), 7)
    return pass_
