"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_constructor2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    seedRNG(0)
    r = ml.rand(3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, ml.ml_dispatch('chebcoeffs2', chebfun2(r, 'coeffs')))), ml.ml_mtimes(10, tol)), 1)
    r = ml.rand(4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, ml.ml_dispatch('chebcoeffs2', chebfun2(r, 'coeffs')))), ml.ml_mtimes(10, tol)), 2)
    r = ml.rand(4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, ml.ml_dispatch('chebpolyval2', chebfun2(r)))), ml.ml_mtimes(10, tol)), 3)
    g = ml.ml_anon((lambda x, y: ml.exp(ml.ml_rdivide(ml.ml_neg(ml.ml_add(ml.ml_power(ml.ml_add(x, ml.pi), 2), ml.ml_power(y, 2))), ml.max(ml.ml_sub(1, ml.ml_add(ml.ml_power(ml.ml_add(x, ml.pi), 2), ml.ml_power(y, 2))), 0)))), '@(x,y)exp(-((x+pi).^2+y.^2)./max(1-((x+pi).^2+y.^2),0))')
    f = chebfun2(g, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, ml.ml_neg(ml.pi), ml.pi))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.linspace(ml.ml_neg(ml.pi), ml.pi, 1001))
    xx = _out_0
    yy = _out_1
    err = ml.ml_sub(ml.ml_get(g, xx, yy), ml.ml_get(f, xx, yy))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(2e7, tol)), 4)
    f1 = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.sin(ml.ml_mtimes(ml.pi, y)))), '@(x,y)cos(pi*x).*sin(pi*y)'), 'trig')
    f2 = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.sin(ml.ml_mtimes(ml.pi, y)))), '@(x,y)cos(pi*x).*sin(pi*y)'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1, f2)), tol), 5)
    f1 = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_add(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, y)))))), '@(x,y)cos(pi*cos(pi*x)+pi*sin(pi*y))'), 'trig')
    f2 = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_add(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, y)))))), '@(x,y)cos(pi*cos(pi*x)+pi*sin(pi*y))'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1, f2)), ml.ml_mtimes(10, tol)), 6)
    techRow = ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f1, 'cols'), 'funs', False), 1), 'tech')
    techCol = ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f1, 'rows'), 'funs', False), 1), 'tech')
    pass_ = ml.ml_set_cow(pass_, ml.isa(techRow(), 'trigtech'), 7)
    pass_ = ml.ml_set_cow(pass_, ml.isa(techCol(), 'trigtech'), 8)
    f1 = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_add(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, y)))))), '@(x,y)cos(pi*cos(pi*x)+pi*sin(pi*y))'), 'periodic')
    f2 = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_add(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, y)))))), '@(x,y)cos(pi*cos(pi*x)+pi*sin(pi*y))'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1), 'periodic')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1, f2)), ml.ml_mtimes(10, tol)), 9)
    techRow = ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f1, 'cols'), 'funs', False), 1), 'tech')
    techCol = ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f1, 'rows'), 'funs', False), 1), 'tech')
    pass_ = ml.ml_set_cow(pass_, ml.isa(techRow(), 'trigtech'), 10)
    pass_ = ml.ml_set_cow(pass_, ml.isa(techCol(), 'trigtech'), 11)
    f = chebfun2(1, 'coeffs')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, 1)), tol), 12)
    f = chebfun2('x')
    z = ml.ml_add(0.5, ml.ml_mtimes(ml.ml_mrdivide(ml.sqrt(3), 3), 1j))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, ml.real(z), ml.imag(z)), z)), tol), 13)
    m = 8
    n = 10
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'), ml.ml_horzcat(m, n))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    mF = _out_0
    nF = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_eq(mF, m)) and ml.ml_bool(ml.ml_eq(nF, n))), 14)
    r = 5
    f = chebfun2(ml.ml_anon((lambda x, y: ml.exp(ml.cos(ml.ml_times(x, y)))), '@(x,y)exp(cos(x.*y))'), r)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.rank(f), r), 15)
    r = 2
    m = 8
    n = 10
    f = chebfun2(ml.ml_anon((lambda x, y: ml.exp(ml.cos(ml.ml_times(x, y)))), '@(x,y)exp(cos(x.*y))'), r, ml.ml_horzcat(m, n))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    mF = _out_0
    nF = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.rank(f), r)) and ml.ml_bool(ml.ml_eq(mF, m)))) and ml.ml_bool(ml.ml_eq(nF, n))), 16)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.exp(ml.cos(ml.ml_times(x, y)))), '@(x,y)exp(cos(x.*y))'), ml.ml_horzcat(m, n), r)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    mF = _out_0
    nF = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.rank(f), r)) and ml.ml_bool(ml.ml_eq(mF, m)))) and ml.ml_bool(ml.ml_eq(nF, n))), 17)
    dom = ml.ml_horzcat(ml.ml_neg(1.5), 1.5, ml.ml_neg(0.5), 0.75)
    r = 3
    f = chebfun2(ml.ml_anon((lambda x, y: ml.exp(ml.cos(ml.ml_times(x, y)))), '@(x,y)exp(cos(x.*y))'), dom, r)
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_eq(ml.rank(f), r)) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(f, 'domain'), dom)))), 18)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.exp(ml.cos(ml.ml_times(x, y)))), '@(x,y)exp(cos(x.*y))'), r, dom)
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_eq(ml.rank(f), r)) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(f, 'domain'), dom)))), 19)
    dom = ml.ml_horzcat(ml.ml_neg(1.5), 1.5, ml.ml_neg(0.5), 0.75)
    r = 3
    m = 20
    n = 37
    f = chebfun2(ml.ml_anon((lambda x, y: ml.exp(ml.cos(ml.ml_times(x, y)))), '@(x,y)exp(cos(x.*y))'), dom, ml.ml_horzcat(m, n), r)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    mF = _out_0
    nF = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.rank(f), r)) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(f, 'domain'), dom))))) and ml.ml_bool(ml.ml_eq(mF, m)))) and ml.ml_bool(ml.ml_eq(nF, n))), 20)
    g = chebfun2(ml.ml_anon((lambda x, y: ml.exp(ml.cos(ml.ml_times(x, y)))), '@(x,y)exp(cos(x.*y))'))
    r = 2
    m = 8
    n = 10
    f = chebfun2(g, r, ml.ml_horzcat(m, n))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    mF = _out_0
    nF = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.rank(f), r)) and ml.ml_bool(ml.ml_eq(mF, m)))) and ml.ml_bool(ml.ml_eq(nF, n))), 21)
    m = 8
    n = 10
    f = chebfun2(ml.ml_anon((lambda x, y: ml.exp(ml.cos(ml.ml_times(x, y)))), '@(x,y)exp(cos(x.*y))'), ml.ml_horzcat(m, n), dom)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    mF = _out_0
    nF = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(f, 'domain'), dom))) and ml.ml_bool(ml.ml_eq(mF, m)))) and ml.ml_bool(ml.ml_eq(nF, n))), 22)
    m = 8
    n = 10
    f = chebfun2(ml.ml_anon((lambda x, y: ml.exp(ml.cos(ml.ml_times(x, y)))), '@(x,y)exp(cos(x.*y))'), dom, ml.ml_horzcat(m, n))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    mF = _out_0
    nF = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(f, 'domain'), dom))) and ml.ml_bool(ml.ml_eq(mF, m)))) and ml.ml_bool(ml.ml_eq(nF, n))), 23)
    try:
        f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.sin(x), ml.sin(y))), '@(x,y)sin(x).*sin(y)'), 'equi')
        pass_ = ml.ml_set_cow(pass_, ml.false, 24)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN2:constructor:equi'), 24)
    r = ml.rand(2, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, ml.ml_dispatch('chebpolyval2', chebfun2(r)))), ml.ml_mtimes(10, tol)), 25)
    r = ml.rand(1, 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, ml.ml_dispatch('chebpolyval2', chebfun2(r)))), ml.ml_mtimes(10, tol)), 26)
    return pass_
