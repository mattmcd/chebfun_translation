"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/singfun/test_plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')
smoothfun = LazySymbol('chebfun_target.translated.smoothfun._class', 'smoothfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plus(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    pref_fixed = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(666)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    alpha = ml.ml_add(ml.ml_neg(0.194758928283640), 0.075474485412665j)
    f = singfun()
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_neg(1), 0))
    g = singfun((lambda x: ml.ml_rdivide(1, ml.ml_add(1, x))), data, pref)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isempty(ml.ml_add(f, f))) and ml.ml_bool(ml.isempty(ml.ml_add(f, g))))) and ml.ml_bool(ml.isempty(ml.ml_add(g, f)))), 1)
    f = singfun((lambda x: ml.sin(x)))
    g = singfun((lambda x: ml.cos(x)))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isa(ml.ml_add(f, g), 'singfun')), 2)
    f = smoothfun.constructor((lambda x: ml.sin(x)))
    g = singfun((lambda x: ml.cos(x)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(ml.ml_add(f, g), 'smoothfun')) and ml.ml_bool(ml.isa(ml.ml_add(g, f), 'smoothfun'))), 3)
    fh = (lambda x: ml.ml_rdivide(1, ml.ml_times(ml.ml_add(1, x), ml.ml_sub(1, x))))
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(1)))
    f = singfun(fh, data, pref)
    pass_ = ml.ml_set(pass_, test_add_function_to_scalar(f, fh, alpha, x), ml.ml_colon(4, 5))
    fh = (lambda x: ml.zeros(ml.size(x)))
    data = ml.ml_setfield(data, 'exponents', ml.ml_empty())
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('none', 'none')))
    f = singfun(fh, data, pref)
    pass_ = ml.ml_set(pass_, test_add_function_to_function(f, fh, f, fh, x), ml.ml_colon(6, 7))
    fh = (lambda x: ml.ml_rdivide(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.ml_sub(1, x)))
    f = singfun(fh, ml.ml_empty(), pref)
    gh = (lambda x: ml.ml_rdivide(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.ml_sub(1, x)))
    g = singfun(gh, ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, test_add_function_to_function(f, fh, g, gh, x), ml.ml_colon(8, 9))
    gh = (lambda x: ml.cos(ml.ml_mtimes(1e2, x)))
    g = singfun(gh, ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, test_add_function_to_function(f, fh, g, gh, x), ml.ml_colon(10, 11))
    gh = (lambda t: ml.sinh(ml.ml_mtimes(t, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), 6)))))
    g = singfun(gh, ml.ml_empty(), pref)
    pass_ = ml.ml_set(pass_, test_add_function_to_function(f, fh, g, gh, x), ml.ml_colon(12, 13))
    f = singfun((lambda x: x), ml.ml_empty(), pref)
    g = singfun((lambda x: ml.ml_sub(ml.cos(x), 1)), ml.ml_empty(), pref)
    h1 = ml.ml_add(f, g)
    h2 = singfun((lambda x: ml.ml_sub(ml.ml_add(x, ml.cos(x)), 1)), ml.ml_empty(), pref)
    tol = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.get(h1, 'vscale'), ml.eps), ml.ml_mtimes(ml.get(h2, 'vscale'), ml.eps)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h1, x), ml.feval(h2, x)), ml.inf), tol), 14)
    warnState = ml.warning('off', 'CHEBFUN:SINGFUN:plus:exponentDiff')
    pref_fixed = pref
    pref_fixed = ml.ml_setfield(pref_fixed, 'fixedLength', 256)
    op = (lambda x: ml.ml_power(ml.ml_mrdivide(ml.ml_add(x, 1), 2), ml.pi))
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_sub(ml.pi, 3), 0))
    f = singfun(op, data, pref)
    g = singfun(op, ml.ml_empty(), pref_fixed)
    h = ml.ml_sub(f, g)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.get(h, 'ishappy')) and ml.ml_bool(ml.ml_lt(ml.length(h), 1024))), 15)
    ml.warning(warnState)
    return pass_

def test_add_function_to_scalar(f: Any = _UNSET, fh: Any = _UNSET, c: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    g1 = ml.ml_add(f, c)
    g2 = ml.ml_add(c, f)
    result = ml.ml_set(result, ml.isequal(g1, g2), 1)
    g_exact = (lambda c=c, fh=fh: (lambda x: ml.ml_add(ml.ml_get(fh, x), c)))()
    result = ml.ml_set(result, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g1, x), ml.ml_get(g_exact, x)), ml.inf), ml.ml_mtimes(1e3, ml.eps)), 2)
    return result

def test_add_function_to_function(f: Any = _UNSET, fh: Any = _UNSET, g: Any = _UNSET, gh: Any = _UNSET, x: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    h1 = ml.ml_add(f, g)
    h2 = ml.ml_add(g, f)
    result = ml.ml_set(result, ml.isequal(h1, h2), 1)
    h_exact = (lambda fh=fh, gh=gh: (lambda x: ml.ml_add(ml.ml_get(fh, x), ml.ml_get(gh, x))))()
    result = ml.ml_set(result, ml.ml_le(ml.norm(ml.ml_sub(ml.feval(h1, x), ml.ml_get(h_exact, x)), ml.inf), ml.ml_mtimes(2e3, ml.eps)), 2)
    return result
