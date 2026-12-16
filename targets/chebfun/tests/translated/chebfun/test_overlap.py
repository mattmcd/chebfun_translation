"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_overlap.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_overlap(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    check = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun()
    g = chebfun()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'overlap', f, g)
    f2 = _out_0
    g2 = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isempty(f2)) and ml.ml_bool(ml.isempty(g2))), 1)
    f = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 1), pref)
    g = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(2), 0, 0.5, 2), pref)
    try:
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'overlap', f, g)
        f2 = _out_0
        g2 = _out_1
        pass_ = ml.ml_set(pass_, ml.false, 2)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:overlap:domains'), 2)
    f = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    g = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(1), 0, 0.5, 1), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'overlap', f, g)
    f2 = _out_0
    g2 = _out_1
    xx = ml.linspace(ml.ml_neg(1), 1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isequal(ml.ml_getfield(f2, 'domain'), ml.ml_getfield(g2, 'domain'))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, xx), ml.feval(f2, xx)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', f)))))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, xx), ml.feval(g2, xx)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', g))))), 3)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'overlap', f, g)
    f2 = _out_0
    g2 = _out_1
    xx = ml.linspace(ml.ml_neg(1), 1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isequal(ml.ml_getfield(f2, 'domain'), ml.ml_getfield(g2, 'domain'))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, xx), ml.feval(f2, xx)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', f)))))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, xx), ml.feval(g2, xx)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', g))))), 4)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'overlap', g, f)
    g2 = _out_0
    f2 = _out_1
    xx = ml.linspace(ml.ml_neg(1), 1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isequal(ml.ml_getfield(f2, 'domain'), ml.ml_getfield(g2, 'domain'))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, xx), ml.feval(f2, xx)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', f)))))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, xx), ml.feval(g2, xx)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', g))))), 5)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    domCheck = ml.ml_horzcat(ml.ml_add(ml.ml_get(dom, 1), 0.1), ml.ml_sub(ml.ml_get(dom, 2), 0.1))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    pow1 = ml.ml_neg(0.3)
    pow2 = ml.ml_neg(0.5)
    op1 = (lambda dom=dom, pow1=pow1: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), pow1), ml.sin(ml.ml_mtimes(100, x)))))()
    op2 = (lambda dom=dom, pow2=pow2: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), pow2), ml.cos(ml.ml_mtimes(300, x)))))()
    f = chebfun(op1, dom, 'exps', ml.ml_horzcat(0, pow1), 'splitting', 'on')
    g = chebfun(op2, dom, 'exps', ml.ml_horzcat(0, pow2), 'splitting', 'on')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'overlap', f, g)
    fout = _out_0
    gout = _out_1
    vals_fout = ml.feval(fout, x)
    vals_gout = ml.feval(gout, x)
    vals_f = ml.feval(op1, x)
    vals_g = ml.feval(op2, x)
    check = ml.zeros(1, 4)
    check = ml.ml_set(check, ml.all(ml.ml_eq(ml.ml_getfield(fout, 'domain'), ml.ml_getfield(gout, 'domain'))), 1)
    check = ml.ml_set(check, ml.all(ml.ml_eq(ml.ml_getfield(fout, 'domain'), ml.unique(ml.ml_horzcat(ml.ml_getfield(f, 'domain'), ml.ml_getfield(g, 'domain'))))), 2)
    check = ml.ml_set(check, ml.ml_lt(ml.norm(ml.ml_sub(vals_fout, vals_f), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e4, ml.eps), ml.norm(vals_fout, ml.inf))), 3)
    check = ml.ml_set(check, ml.ml_lt(ml.norm(ml.ml_sub(vals_gout, vals_g), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.eps), ml.norm(vals_gout, ml.inf))), 4)
    pass_ = ml.ml_set(pass_, ml.all(check), 6)
    dom = ml.ml_horzcat(0, ml.Inf)
    domCheck = ml.ml_horzcat(0, 100)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    opf = (lambda x: ml.ml_add(0.75, ml.ml_rdivide(ml.sin(ml.ml_mtimes(10, x)), ml.exp(x))))
    f = chebfun(opf, dom, 'splitting', 'on')
    opg = (lambda dom=dom: (lambda x: ml.ml_rdivide(ml.ml_times(x, ml.ml_add(5, ml.exp(ml.ml_neg(ml.ml_power(x, 3))))), ml.ml_sub(x, ml.ml_get(dom, 1)))))()
    g = chebfun(opg, dom, 'exps', ml.ml_horzcat(ml.ml_neg(1), 0))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'overlap', f, g)
    fout = _out_0
    gout = _out_1
    vals_fout = ml.feval(fout, x)
    vals_gout = ml.feval(gout, x)
    vals_f = ml.feval(opf, x)
    vals_g = ml.feval(opg, x)
    check = ml.zeros(1, 4)
    check = ml.ml_set(check, ml.all(ml.ml_eq(ml.ml_getfield(fout, 'domain'), ml.ml_getfield(gout, 'domain'))), 1)
    check = ml.ml_set(check, ml.all(ml.ml_eq(ml.ml_getfield(fout, 'domain'), ml.unique(ml.ml_horzcat(ml.ml_getfield(f, 'domain'), ml.ml_getfield(g, 'domain'))))), 2)
    check = ml.ml_set(check, ml.ml_lt(ml.norm(ml.ml_sub(vals_fout, vals_f), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e6, ml.eps), ml.norm(vals_fout, ml.inf))), 3)
    check = ml.ml_set(check, ml.ml_lt(ml.norm(ml.ml_sub(vals_gout, vals_g), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.eps), ml.norm(vals_gout, ml.inf))), 4)
    pass_ = ml.ml_set(pass_, ml.all(check), 7)
    return pass_
