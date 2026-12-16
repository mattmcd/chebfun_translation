"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/bndfun/test_mrdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mrdivide(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    seedRNG(6178)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom), ml.rand(100, 1)), ml.ml_get(dom, 1))
    alpha = ml.ml_add(ml.ml_neg(0.194758928283640), 0.075474485412665j)
    f_op = (lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x)))
    f = bndfun(f_op, ml.struct('domain', dom), pref)
    pass_ = ml.ml_set(pass_, ml.isnan(ml.ml_mrdivide(f, 0)), 1)
    g = ml.ml_mrdivide(f, alpha)
    g_exact = (lambda alpha=alpha, f_op=f_op: (lambda x: ml.ml_rdivide(ml.ml_get(f_op, x), alpha)))()
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))), 2)
    I = ml.eye(2)
    g = ml.ml_mrdivide(f, I)
    err = ml.ml_sub(ml.ml_mtimes(g, I), f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.max(ml.abs(ml.feval(err, x)))), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))), 3)
    A = ml.ml_horzcat(1, 1)
    g = ml.ml_mrdivide(f, A)
    g_exact = (lambda x: ml.ml_mrdivide(ml.ml_add(ml.sin(x), ml.cos(x)), 2))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))), 4)
    f = bndfun((lambda x: ml.sin(x)), ml.struct('domain', dom), pref)
    g = ml.ml_mrdivide(alpha, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('innerProduct', f, g), alpha)), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(g, 'vscale')), ml.eps)), 5)
    f = bndfun((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))), ml.struct('domain', dom), pref)
    g = ml.ml_mrdivide(ml.ml_horzcat(1, 1), f)
    g_exact = (lambda x: ml.ml_mtimes(ml.ml_mrdivide(2, 9), ml.ml_add(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.get(g, 'vscale'), ml.eps)))), 6)
    try:
        g = ml.ml_mrdivide(f, ml.ml_horzcat(1, 2, 3))
        pass_ = ml.ml_set(pass_, ml.false, 7)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:BNDFUN:mrdivide:size'), 7)
    try:
        f = bndfun((lambda x: ml.sin(x)), ml.struct('domain', dom), pref)
        g = bndfun((lambda x: ml.cos(x)), ml.struct('domain', dom), pref)
        h = ml.ml_mrdivide(f, g)
        pass_ = ml.ml_set(pass_, ml.false, 8)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:BNDFUN:mrdivide:bndfunDivBndfun'), 8)
    try:
        f = bndfun((lambda x: ml.sin(x)), ml.struct('domain', dom), pref)
        g = ml.ml_mrdivide(f, ml.true)
        pass_ = ml.ml_set(pass_, ml.false, 9)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:BNDFUN:mrdivide:badArg'), 9)
    return pass_
