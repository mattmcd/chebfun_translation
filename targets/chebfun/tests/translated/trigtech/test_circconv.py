"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_circconv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_circconv(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand()), 1)
    f = testclass.make()
    g = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))), ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isempty(ml.ml_dispatch('circconv', f, g))) and ml.ml_bool(ml.isempty(ml.ml_dispatch('circconv', g, f)))), 1)
    f_op = (lambda x: ml.tanh(ml.ml_mtimes(5, ml.cos(ml.ml_mtimes(ml.pi, x)))))
    g_op = (lambda x: ml.ones(ml.size(x)))
    f = testclass.make(f_op, ml.ml_empty(), pref)
    g = testclass.make(g_op, ml.ml_empty(), pref)
    hfg = ml.ml_dispatch('circconv', f, g)
    hgf = ml.ml_dispatch('circconv', g, f)
    approx_fg = ml.feval(hfg, x)
    approx_gf = ml.feval(hgf, x)
    expected = 0
    err = ml.abs(ml.ml_sub(approx_fg, expected))
    tol = ml.ml_mtimes(1e2, ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    f_op = (lambda x: ml.tanh(ml.cos(ml.ml_mtimes(ml.pi, x))))
    a = x
    fa_op = (lambda a=a: (lambda x: ml.tanh(ml.cos(ml.ml_mtimes(ml.pi, ml.ml_sub(x, a))))))()
    f = testclass.make(f_op, ml.ml_empty(), pref)
    g = ml.ml_dispatch('circconv', f, f)
    approx = ml.feval(g, 0)
    expected = ml.sum(ml.ml_times(f, f))
    err = ml.abs(ml.ml_sub(approx, expected))
    tol = ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', g))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    approx = ml.feval(g, x)
    h = testclass.make(fa_op, ml.ml_empty(), pref)
    expected = ml.sum(ml.ml_times(f, h))
    err = ml.abs(ml.ml_sub(approx, expected))
    tol = ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', g))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 4)
    return pass_
