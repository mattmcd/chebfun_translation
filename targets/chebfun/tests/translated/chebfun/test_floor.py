"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_floor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_floor(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.floor(chebfun())), 1)
    f = chebfun((lambda x: ml.sin(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1), pref)
    g = ml.floor(f)
    g_exact = (lambda x: ml.ml_sub(ml.ml_mrdivide(ml.sign(x), 2), ml.ml_mrdivide(1, 2)))
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 2)
    f = chebfun((lambda x: ml.exp(x)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1), pref)
    g = ml.floor(f)
    g_exact = (lambda x: ml.floor(ml.exp(x)))
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 3)
    f2 = ml.ml_mtimes(1j, f)
    g = ml.floor(f2)
    g_exact = (lambda x: ml.floor(ml.ml_mtimes(1j, ml.exp(x))))
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 4)
    f3 = ml.ml_add(f, ml.ml_mtimes(1j, f))
    g = ml.floor(f3)
    g_exact = (lambda x: ml.floor(ml.ml_add(ml.exp(x), ml.ml_mtimes(1j, ml.exp(x)))))
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 5)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1), pref)
    g = ml.floor(f)
    g_exact = (lambda x: ml.floor(ml.ml_horzcat(ml.sin(x), ml.exp(x))))
    err = ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x))
    pass_ = ml.ml_set(pass_, ml.ml_le(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 6)
    dom = ml.ml_horzcat(1, ml.Inf)
    domCheck = ml.ml_horzcat(1, 1e2)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_rdivide(1, ml.ml_power(x, 3)))
    f = chebfun(op, dom)
    g = ml.floor(f)
    opExact = (lambda op=op: (lambda x: ml.floor(ml.ml_get(op, x))))()
    fVals = ml.feval(g, x)
    fExact = ml.ml_get(opExact, x)
    err = ml.norm(ml.ml_sub(fVals, fExact), ml.inf)
    tol = ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', f))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 7)
    return pass_
