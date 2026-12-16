"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_compose_binary.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
quasimatrix = LazySymbol('chebfun_target.translated.quasimatrix', 'quasimatrix')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_compose_binary(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    pref_split = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    pref_split = pref
    pref_split = ml.ml_setfield(pref_split, 'splitting', 1)
    pass_ = ml.ml_set(pass_, test_one_compose_binary((lambda x: ml.cos(ml.ml_mtimes(2, ml.ml_add(x, 0.2)))), ml.ml_horzcat(ml.ml_neg(1), 1), (lambda x: ml.sin(ml.ml_sub(x, 0.1))), ml.ml_horzcat(ml.ml_neg(1), 1), (lambda x, y: ml.ml_times(x, y)), pref), 1)
    pass_ = ml.ml_set(pass_, test_one_compose_binary((lambda x: ml.cos(ml.ml_mtimes(2, ml.ml_add(x, 0.2)))), ml.ml_horzcat(ml.ml_neg(2), 7), (lambda x: ml.sin(ml.ml_sub(x, 0.1))), ml.ml_horzcat(ml.ml_neg(2), 7), (lambda x, y: ml.ml_sub(ml.ml_power(x, 2), ml.ml_power(y, 2))), pref), 2)
    pass_ = ml.ml_set(pass_, test_one_compose_binary((lambda x: ml.cos(ml.ml_mtimes(2, ml.ml_add(x, 0.2)))), ml.ml_horzcat(ml.ml_neg(1), 1), (lambda x: ml.abs(ml.ml_sub(x, 0.1))), ml.ml_horzcat(ml.ml_neg(1), 0.1, 1), (lambda x, y: ml.sin(ml.ml_times(x, y))), pref), 3)
    pass_ = ml.ml_set(pass_, test_one_compose_binary((lambda x: ml.cos(ml.ml_mtimes(2, ml.ml_add(x, 0.2)))), ml.ml_horzcat(ml.ml_neg(1), 1), (lambda x: ml.sin(ml.ml_sub(x, 0.1))), ml.ml_horzcat(ml.ml_neg(1), 1), (lambda x, y: ml.abs(ml.ml_times(x, y))), pref_split), 4)
    pass_ = ml.ml_set(pass_, test_one_compose_binary((lambda x: ml.cos(ml.ml_mtimes(2, ml.ml_add(x, 0.2)))), ml.ml_horzcat(ml.ml_neg(1), 1), (lambda x: ml.abs(ml.ml_sub(x, 0.1))), ml.ml_horzcat(ml.ml_neg(1), 0.1, 1), (lambda x, y: ml.cos(ml.ml_sub(ml.abs(ml.ml_times(x, y)), 0.1))), pref_split), 5)
    pass_ = ml.ml_set(pass_, test_one_compose_binary((lambda x: ml.ml_horzcat(ml.cos(ml.ml_mtimes(2, ml.ml_add(x, 0.2))), ml.sin(ml.ml_mtimes(2, ml.ml_sub(x, 0.1))))), ml.ml_horzcat(ml.ml_neg(1), 1), (lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(ml.ml_sub(x, 0.1), 2)))))), ml.ml_horzcat(ml.ml_neg(1), 1), (lambda x, y: ml.ml_add(x, ml.ml_mtimes(2, y))), pref), 6)
    pass_ = ml.ml_set(pass_, test_one_compose_binary_quasi((lambda x: ml.ml_horzcat(ml.cos(ml.ml_mtimes(2, ml.ml_add(x, 0.2))), ml.sin(ml.ml_mtimes(2, ml.ml_sub(x, 0.1))))), ml.ml_horzcat(ml.ml_neg(1), 1), (lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(ml.ml_sub(x, 0.1), 2)))))), ml.ml_horzcat(ml.ml_neg(1), 1), (lambda x, y: ml.ml_add(x, ml.ml_mtimes(2, y))), pref), ml.ml_colon(7, 9))
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    seedRNG(6178)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom), ml.rand(100, 1)), ml.ml_get(dom, 1))
    f = chebfun((lambda dom=dom: (lambda x: ml.ml_rdivide(ml.sin(ml.ml_mtimes(20, x)), ml.ml_sub(x, ml.ml_get(dom, 1)))))(), dom, 'exps', ml.ml_horzcat(ml.ml_neg(1), 0))
    g = chebfun((lambda dom=dom: (lambda x: ml.ml_rdivide(ml.ml_power(x, 2), ml.ml_sub(x, ml.ml_get(dom, 1)))))(), dom, 'exps', ml.ml_horzcat(ml.ml_neg(1), 0))
    h = ml.compose(f, ml.ml_add, g)
    hVals = ml.feval(h, x)
    oph = (lambda dom=dom: (lambda x: ml.ml_rdivide(ml.ml_add(ml.sin(ml.ml_mtimes(20, x)), ml.ml_power(x, 2)), ml.ml_sub(x, ml.ml_get(dom, 1)))))()
    hExact = ml.ml_get(oph, x)
    err = ml.ml_sub(hVals, hExact)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e6, ml.ml_dispatch('vscale', h)), ml.eps))) and ml.ml_bool(ml.isequal(ml.ml_get(oph, ml.ml_get(dom, 2)), ml.feval(h, ml.ml_get(dom, 2))))), 10)
    dom = ml.ml_horzcat(0, ml.Inf)
    domCheck = ml.ml_horzcat(0, 1e2)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    opf = (lambda x: ml.exp(ml.ml_neg(x)))
    opg = (lambda x: ml.ml_times(x, ml.exp(ml.ml_neg(x))))
    oph = (lambda x: ml.ml_times(ml.ml_add(x, 1), ml.exp(ml.ml_neg(x))))
    f = chebfun(opf, dom)
    g = chebfun(opg, dom)
    h = ml.compose(f, ml.ml_add, g)
    hVals = ml.feval(h, x)
    hExact = ml.ml_get(oph, x)
    err = ml.ml_sub(hVals, hExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.get(h, 'vscale'))), 11)
    return pass_

def test_one_compose_binary(f_exact: Any = _UNSET, fdom: Any = _UNSET, g_exact: Any = _UNSET, gdom: Any = _UNSET, op: Any = _UNSET, pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    seedRNG(7681)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    f = chebfun(f_exact, fdom, pref)
    g = chebfun(g_exact, gdom, pref)
    h = ml.compose(f, op, g, pref)
    h_exact = (lambda f_exact=f_exact, g_exact=g_exact, op=op: (lambda x: ml.ml_get(op, ml.ml_get(f_exact, x), ml.ml_get(g_exact, x))))()
    dom = ml.union(fdom, gdom)
    x = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(ml.ml_get(dom, ml.ml_end(dom, 0, 1)), ml.ml_get(dom, 1)), 2), xr), ml.ml_get(dom, 1)), ml.ml_mrdivide(ml.ml_sub(ml.ml_get(dom, ml.ml_end(dom, 0, 1)), ml.ml_get(dom, 1)), 2))
    err = ml.norm(ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x)), ml.inf)
    pass_ = (ml.ml_bool(ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(20, ml.ml_dispatch('vscale', h)), ml.eps))) and ml.ml_bool(ml.isequal(ml.ml_get(h_exact, dom), ml.feval(h, dom))))
    return pass_

def test_one_compose_binary_quasi(f_exact: Any = _UNSET, fdom: Any = _UNSET, g_exact: Any = _UNSET, gdom: Any = _UNSET, op: Any = _UNSET, pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    seedRNG(7681)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    f = chebfun(f_exact, fdom, pref)
    g = chebfun(g_exact, gdom, pref)
    fq = quasimatrix(f_exact, fdom, pref)
    gq = quasimatrix(g_exact, gdom, pref)
    h_exact = (lambda f_exact=f_exact, g_exact=g_exact, op=op: (lambda x: ml.ml_get(op, ml.ml_get(f_exact, x), ml.ml_get(g_exact, x))))()
    dom = ml.union(fdom, gdom)
    x = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(ml.ml_get(dom, ml.ml_end(dom, 0, 1)), ml.ml_get(dom, 1)), 2), xr), ml.ml_get(dom, 1)), ml.ml_mrdivide(ml.ml_sub(ml.ml_get(dom, ml.ml_end(dom, 0, 1)), ml.ml_get(dom, 1)), 2))
    h = ml.compose(f, op, gq, pref)
    err = ml.norm(ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x)), ml.inf)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(20, ml.ml_dispatch('vscale', h)), ml.eps))) and ml.ml_bool(ml.isequal(ml.ml_get(h_exact, dom), ml.feval(h, dom)))), 1)
    h = ml.compose(fq, op, g, pref)
    err = ml.norm(ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x)), ml.inf)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(20, ml.ml_dispatch('vscale', h)), ml.eps))) and ml.ml_bool(ml.isequal(ml.ml_get(h_exact, dom), ml.feval(h, dom)))), 2)
    h = ml.compose(fq, op, gq, pref)
    err = ml.norm(ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x)), ml.inf)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(20, ml.ml_dispatch('vscale', h)), ml.eps))) and ml.ml_bool(ml.isequal(ml.ml_get(h_exact, dom), ml.feval(h, dom)))), 3)
    return pass_
