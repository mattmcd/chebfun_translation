"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/bndfun/test_restrict.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_restrict(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    f = bndfun()
    f = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(0.5), 0.5))
    pass_ = ml.ml_set(pass_, ml.isempty(f), 1)
    f = bndfun((lambda x: ml.sin(x)), ml.struct('domain', dom), pref)
    g = ml.ml_dispatch('restrict', f, dom)
    pass_ = ml.ml_set(pass_, ml.isequal(f, g), 2)
    try:
        g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_sub(ml.ml_get(dom, 1), 1), ml.ml_add(ml.ml_get(dom, 2), 1)))
        pass_ = ml.ml_set(pass_, 0, 3)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:BNDFUN:restrict:badInterval'), 3)
    try:
        g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(ml.Inf), 1))
        pass_ = ml.ml_set(pass_, 0, 4)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:BNDFUN:restrict:badInterval'), 4)
    try:
        g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.25), 0.3, 0.1, 1))
        pass_ = ml.ml_set(pass_, 0, 5)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:BNDFUN:restrict:badInterval'), 5)
    g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(2, 3))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(g, 'domain'), ml.ml_horzcat(2, 3))), 6)
    pass_ = ml.ml_set(pass_, test_spotcheck_restrict((lambda x: ml.ml_sub(ml.exp(x), 1)), dom, ml.ml_horzcat(ml.ml_neg(2), 4), ml.ml_empty(), pref), 7)
    pass_ = ml.ml_set(pass_, test_spotcheck_restrict((lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2)))), dom, ml.ml_horzcat(ml.ml_neg(0.7), 0.9), ml.ml_empty(), pref), 8)
    pass_ = ml.ml_set(pass_, test_spotcheck_restrict((lambda x: ml.cos(ml.ml_mtimes(1e3, x))), dom, ml.ml_horzcat(0.1, 0.5), ml.ml_empty(), pref), 9)
    pass_ = ml.ml_set(pass_, test_spotcheck_restrict((lambda t: ml.sinh(ml.ml_mtimes(t, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), 6))))), dom, ml.ml_horzcat(ml.ml_neg(0.4), 1), ml.ml_empty(), pref), 10)
    f = bndfun((lambda x: ml.ml_add(ml.sin(x), ml.sin(ml.ml_power(x, 2)))), ml.struct('domain', dom), pref)
    g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(1.7), 2.3, 6.8))
    h1 = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(1.7), 2.3))
    h2 = ml.ml_dispatch('restrict', f, ml.ml_horzcat(2.3, 6.8))
    x = ml.ml_transpose(ml.linspace(ml.ml_neg(1), 1, 100))
    err1 = ml.norm(ml.feval(ml.ml_sub(ml.ml_cell_get(g, 1), h1), x), ml.inf)
    err2 = ml.norm(ml.feval(ml.ml_sub(ml.ml_cell_get(g, 2), h2), ml.ml_add(x, 4)), ml.inf)
    tol = ml.ml_mtimes(1e3, ml.eps)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(err1, tol)) and ml.ml_bool(ml.ml_lt(err2, tol))), 11)
    g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(2, 3, 5))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_and(ml.ml_eq(ml.ml_getfield(ml.ml_cell_get(g, 1), 'domain'), ml.ml_horzcat(2, 3)), ml.ml_eq(ml.ml_getfield(ml.ml_cell_get(g, 2), 'domain'), ml.ml_horzcat(3, 5)))), 12)
    pass_ = ml.ml_set(pass_, test_spotcheck_restrict((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), dom, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.7)), ml.ml_empty(), pref), 13)
    f = bndfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), ml.struct('domain', dom), pref)
    g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(0.6), 0.1, 1))
    h1 = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(0.6), 0.1))
    h2 = ml.ml_dispatch('restrict', f, ml.ml_horzcat(0.1, 1))
    x = ml.ml_transpose(ml.linspace(ml.ml_neg(0.5), 0, 100))
    err1 = ml.norm(ml.feval(ml.ml_sub(ml.ml_cell_get(g, 1), h1), x), ml.inf)
    err2 = ml.norm(ml.feval(ml.ml_sub(ml.ml_cell_get(g, 2), h2), ml.ml_add(x, 0.7)), ml.inf)
    tol = ml.ml_mtimes(10, ml.eps)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(err1, tol)) and ml.ml_bool(ml.ml_lt(err2, tol))), 14)
    pow = ml.ml_neg(0.5)
    op = (lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow), ml.sin(x))))()
    pref = ml.ml_setfield(pref, 'blowup', ml.true)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(pow, 0))
    pass_ = ml.ml_set(pass_, test_spotcheck_restrict(op, dom, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.7)), data, pref), 15)
    return pass_

def test_spotcheck_restrict(fun_op: Any = _UNSET, dom: Any = _UNSET, subint: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    if data is not _UNSET:
        data = ml.ml_copy(data)
    result = ml.ml_empty()
    data = ml.ml_setfield(data, 'domain', dom)
    f = bndfun(fun_op, data, pref)
    g = ml.ml_dispatch('restrict', f, subint)
    a = ml.ml_get(subint, 1)
    b = ml.ml_get(subint, 2)
    x = ml.ml_transpose(ml.linspace(a, b, 100))
    y_exact = ml.ml_get(fun_op, x)
    y_approx = ml.feval(g, x)
    result = ml.ml_lt(ml.norm(ml.ml_sub(y_exact, y_approx), ml.Inf), ml.ml_mtimes(8e4, ml.max(ml.ml_mtimes(ml.get(f, 'vscale'), ml.eps))))
    return result
