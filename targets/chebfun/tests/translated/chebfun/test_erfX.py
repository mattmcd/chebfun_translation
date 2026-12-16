"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_erfX.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_erfX(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    F = ml.ml_cell((ml.erf, ml.erfinv, ml.erfc, (lambda *_a: ml.ml_dispatch('erfcx', *_a)), (lambda x: ml.erfcinv(ml.ml_add(x, 1)))))
    pass_ = ml.ml_false(5, 2)
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
        f = chebfun(ml.sin, pref)
        g = ml.feval(ml.ml_cell_get(F, k), f)
        h = chebfun((lambda F=F, k=k: (lambda x: ml.feval(ml.ml_cell_get(F, k), ml.sin(x))))(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_lt(normest(ml.ml_sub(g, h)), ml.ml_mtimes(10, ml.eps)), k, 1)
        f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.exp(ml.ml_sub(x, 1.1)), ml.ml_mrdivide(x, 2))), pref)
        g = ml.feval(ml.ml_cell_get(F, k), f)
        h = chebfun((lambda F=F, k=k: (lambda x: ml.ml_horzcat(ml.feval(ml.ml_cell_get(F, k), ml.sin(x)), ml.feval(ml.ml_cell_get(F, k), ml.exp(ml.ml_sub(x, 1.1))), ml.feval(ml.ml_cell_get(F, k), ml.ml_mrdivide(x, 2)))))(), pref)
        pass_ = ml.ml_set(pass_, ml.ml_lt(normest(ml.ml_sub(g, h)), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', h))), k, 2)
    return pass_

def normest(f: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dom) if _a is not _UNSET])
    out = ml.ml_empty()
    seedRNG(6178)
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    else:
        x = ml.ml_sub(ml.ml_mtimes(ml.sum(dom), ml.rand(10, 1)), ml.ml_get(dom, 1))
    out = ml.norm(ml.feval(f, x), ml.inf)
    return out
