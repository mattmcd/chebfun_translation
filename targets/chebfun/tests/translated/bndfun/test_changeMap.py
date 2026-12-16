"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/bndfun/test_changeMap.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_changeMap(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    dom1 = ml.ml_horzcat(ml.ml_neg(3), 1)
    dom2 = ml.ml_horzcat(ml.ml_neg(2), 7)
    a = ml.ml_get(dom1, 1)
    b = ml.ml_get(dom1, 2)
    c = ml.ml_get(dom2, 1)
    d = ml.ml_get(dom2, 2)
    seedRNG(6178)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom1), ml.rand(100, 1)), ml.ml_get(dom1, 1))
    y = ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(c, ml.ml_sub(b, x)), ml.ml_sub(b, a)), ml.ml_mrdivide(ml.ml_mtimes(d, ml.ml_sub(x, a)), ml.ml_sub(b, a)))
    f = bndfun((lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2)))), ml.struct('domain', dom1), pref)
    g = ml.ml_dispatch('changeMap', f, dom2)
    gv = ml.feval(g, y)
    fv = ml.feval(f, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(gv, fv), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)), 1)
    f = ml.ml_dispatch('changeMap', g, dom1)
    fv = ml.feval(f, x)
    gv = ml.feval(g, y)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(fv, gv), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)), 2)
    pref = ml.ml_setfield(pref, 'blowup', 1)
    op = (lambda a=a, b=b: (lambda x: ml.ml_rdivide(1, ml.ml_times(ml.ml_sub(x, a), ml.ml_sub(x, b)))))()
    f = bndfun(op, ml.struct('domain', dom1), pref)
    g = ml.ml_dispatch('changeMap', f, dom2)
    gv = ml.feval(g, y)
    fv = ml.feval(f, x)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.abs(ml.ml_sub(gv, fv)), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1e4, ml.abs(ml.ml_get(op, x))), ml.get(f, 'vscale')), ml.eps))), 3)
    f = ml.ml_dispatch('changeMap', g, dom1)
    fv = ml.feval(f, x)
    gv = ml.feval(g, y)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.abs(ml.ml_sub(fv, gv)), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1e4, ml.abs(ml.ml_get(op, x))), ml.get(f, 'vscale')), ml.eps))), 4)
    return pass_
