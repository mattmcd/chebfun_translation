"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_compose_unary.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
quasimatrix = LazySymbol('chebfun_target.translated.quasimatrix', 'quasimatrix')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_compose_unary(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    pref_split = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    pref_split = pref
    pref_split = ml.ml_setfield(pref_split, 'splitting', 1)
    f = chebfun()
    g = ml.compose(f, ml.sin, ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, ml.isempty(g), 1)
    pass_ = ml.ml_set(pass_, test_one_compose_unary((lambda x: ml.cos(ml.ml_sub(x, 0.1))), ml.ml_horzcat(ml.ml_neg(1), 1), ml.exp, pref), 2)
    pass_ = ml.ml_set(pass_, test_one_compose_unary((lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(ml.ml_sub(x, 0.1), 2)))), ml.ml_horzcat(ml.ml_neg(5), 5), (lambda x: ml.sin(ml.ml_mtimes(20, x))), pref), 3)
    pass_ = ml.ml_set(pass_, test_one_compose_unary((lambda x: ml.ml_add(ml.abs(ml.ml_add(x, 0.2)), ml.abs(ml.ml_sub(x, 0.3)))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.2), 0.3, 1), (lambda x: ml.cos(ml.ml_power(x, 2))), pref), 4)
    warnstate = ml.warning('off')
    test_one_compose_unary((lambda x: ml.sin(ml.ml_mtimes(10, ml.ml_sub(x, 0.1)))), ml.ml_horzcat(ml.ml_neg(1), 1), ml.abs, pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.lastwarn)
    warnmsg = _out_0
    warnid = _out_1
    pass_ = ml.ml_set(pass_, ml.strcmp(warnid, 'CHEBFUN:CHEBFUN:compose:resolve'), 5)
    ml.warning(warnstate)
    pass_ = ml.ml_set(pass_, test_one_compose_unary((lambda x: ml.sin(ml.ml_mtimes(10, ml.ml_sub(x, 0.1)))), ml.ml_horzcat(ml.ml_neg(1), 1), ml.abs, pref_split), 6)
    pass_ = ml.ml_set(pass_, test_one_compose_unary((lambda x: ml.ml_sub(ml.abs(ml.sin(ml.ml_mtimes(3, ml.ml_sub(x, 0.1)))), 0.5)), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.95), 0.1, 1), ml.abs, pref_split), 7)
    pass_ = ml.ml_set(pass_, test_one_compose_unary((lambda x: ml.ml_horzcat(ml.cos(ml.ml_mtimes(2, ml.ml_add(x, 0.2))), ml.sin(ml.ml_mtimes(2, ml.ml_sub(x, 0.1))))), ml.ml_horzcat(ml.ml_neg(1), 1), ml.exp, pref), 8)
    pass_ = ml.ml_set(pass_, test_one_compose_unary_quasi((lambda x: ml.ml_horzcat(ml.cos(ml.ml_mtimes(2, ml.ml_add(x, 0.2))), ml.sin(ml.ml_mtimes(2, ml.ml_sub(x, 0.1))))), ml.ml_horzcat(ml.ml_neg(1), 1), ml.exp, pref), 9)
    dom = ml.ml_horzcat(0, 1)
    seedRNG(6178)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(dom), ml.rand(100, 1)), ml.ml_get(dom, 1))
    f = chebfun((lambda x: ml.sqrt(x)), dom, 'blowup', 2)
    g = ml.sin(f)
    gVals = ml.feval(g, x)
    opg = (lambda x: ml.sin(ml.sqrt(x)))
    gExact = ml.ml_get(opg, x)
    err = ml.ml_sub(gVals, gExact)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.ml_dispatch('vscale', g)), ml.eps))) and ml.ml_bool(ml.isequal(ml.ml_get(opg, domain(f)), ml.feval(g, domain(f))))), 10)
    dom = ml.ml_horzcat(0, ml.Inf)
    domCheck = ml.ml_horzcat(0, 1e2)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    opf = (lambda x: ml.exp(ml.ml_neg(x)))
    opg = (lambda x: ml.sin(ml.exp(ml.ml_neg(x))))
    f = chebfun(opf, dom)
    g = ml.compose(f, ml.sin)
    gVals = ml.feval(g, x)
    gExact = ml.ml_get(opg, x)
    err = ml.ml_sub(gVals, gExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.get(g, 'vscale'))), 11)
    vals = ml.ml_vertcat(3.141592652798157, 3.141592652796547, 3.141592652772516, 3.141592652667793, 3.141592652373061, 3.141592651675060, 3.141592650102323, 3.141592646526151, 3.141592638146115, 3.141592617916730, 3.141592568136906, 3.141592445124339, 3.141592145023115, 3.141591435222665, 3.141589837802166, 3.141586481864910, 3.141580027749437, 3.141568894324190, 3.141552052732393, 3.141530333262496, 3.141507475435311, 3.141489646225016, 3.141482861866948)
    u = chebfun(vals, 'tech', chebtech2)
    v = ml.sin(u)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_dispatch('ishappy', v)) and ml.ml_bool(ml.ml_lt(ml.length(v), 1e3))), 12)
    return pass_

def test_one_compose_unary(f_exact: Any = _UNSET, dom: Any = _UNSET, op: Any = _UNSET, pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    seedRNG(7681)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    f = chebfun(f_exact, dom, pref)
    g = ml.compose(f, op, ml.ml_empty(), pref)
    g_exact = (lambda f_exact=f_exact, op=op: (lambda x: ml.ml_get(op, ml.ml_get(f_exact, x))))()
    x = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(ml.ml_get(dom, ml.ml_end(dom, 0, 1)), ml.ml_get(dom, 1)), 2), xr), ml.ml_get(dom, 1)), ml.ml_mrdivide(ml.ml_sub(ml.ml_get(dom, ml.ml_end(dom, 0, 1)), ml.ml_get(dom, 1)), 2))
    err = ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf)
    pass_ = (ml.ml_bool(ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', g)), ml.eps))) and ml.ml_bool(ml.isequal(ml.ml_get(g_exact, domain(f)), ml.feval(g, domain(f)))))
    return pass_

def test_one_compose_unary_quasi(f_exact: Any = _UNSET, dom: Any = _UNSET, op: Any = _UNSET, pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    seedRNG(7681)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    f = quasimatrix(f_exact, dom, pref)
    g = ml.compose(f, op, ml.ml_empty(), pref)
    g_exact = (lambda f_exact=f_exact, op=op: (lambda x: ml.ml_get(op, ml.ml_get(f_exact, x))))()
    x = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(ml.ml_get(dom, ml.ml_end(dom, 0, 1)), ml.ml_get(dom, 1)), 2), xr), ml.ml_get(dom, 1)), ml.ml_mrdivide(ml.ml_sub(ml.ml_get(dom, ml.ml_end(dom, 0, 1)), ml.ml_get(dom, 1)), 2))
    err = ml.norm(ml.ml_sub(ml.feval(g, x), ml.ml_get(g_exact, x)), ml.inf)
    pass_ = (ml.ml_bool(ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(20, ml.ml_dispatch('vscale', g)), ml.eps))) and ml.ml_bool(ml.isequal(ml.ml_get(g_exact, domain(f)), ml.feval(g, domain(f)))))
    return pass_
