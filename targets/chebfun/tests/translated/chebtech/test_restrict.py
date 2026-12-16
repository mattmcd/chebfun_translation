"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_restrict.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_restrict(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make()
        f = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(0.5), 0.5))
        pass_ = ml.ml_set(pass_, ml.isempty(f), n, 1)
        f = testclass.make((lambda x: ml.sin(x)), ml.ml_empty(), pref)
        g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(1), 1))
        pass_ = ml.ml_set(pass_, ml.isequal(f, g), n, 2)
        try:
            g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(1), 3))
            pass_ = ml.ml_set(pass_, 0, n, 3)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBTECH:restrict:badInterval'), n, 3)
        try:
            g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(2), 1))
            pass_ = ml.ml_set(pass_, 0, n, 4)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBTECH:restrict:badInterval'), n, 4)
        try:
            g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.25), 0.3, 0.1, 1))
            pass_ = ml.ml_set(pass_, 0, n, 5)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBTECH:restrict:badInterval'), n, 5)
        pass_ = ml.ml_set(pass_, test_spotcheck_restrict(testclass, (lambda x: ml.ml_sub(ml.exp(x), 1)), ml.ml_horzcat(ml.ml_neg(0.2), 0.1), pref), n, 6)
        pass_ = ml.ml_set(pass_, test_spotcheck_restrict(testclass, (lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2)))), ml.ml_horzcat(ml.ml_neg(0.7), 0.9), pref), n, 7)
        pass_ = ml.ml_set(pass_, test_spotcheck_restrict(testclass, (lambda x: ml.cos(ml.ml_mtimes(1e3, x))), ml.ml_horzcat(0.1, 0.5), pref), n, 8)
        pass_ = ml.ml_set(pass_, test_spotcheck_restrict(testclass, (lambda t: ml.sinh(ml.ml_mtimes(t, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), 6))))), ml.ml_horzcat(ml.ml_neg(0.4), 1), pref), n, 9)
        f = testclass.make((lambda x: ml.ml_add(ml.sin(x), ml.sin(ml.ml_power(x, 2)))), ml.ml_empty(), pref)
        g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(0.7), 0.3, 0.8))
        h1 = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(0.7), 0.3))
        h2 = ml.ml_dispatch('restrict', f, ml.ml_horzcat(0.3, 0.8))
        x = ml.ml_transpose(ml.linspace(ml.ml_neg(1), 1, 100))
        err1 = ml.norm(ml.feval(ml.ml_sub(ml.ml_cell_get(g, 1), h1), x), ml.inf)
        err2 = ml.norm(ml.feval(ml.ml_sub(ml.ml_cell_get(g, 2), h2), x), ml.inf)
        tol = ml.ml_mtimes(10, ml.eps)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(err1, tol)) and ml.ml_bool(ml.ml_lt(err2, tol))), n, 10)
        pass_ = ml.ml_set(pass_, test_spotcheck_restrict(testclass, (lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.7)), pref), n, 11)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), ml.ml_empty(), pref)
        g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(0.6), 0.1, 1))
        h1 = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(0.6), 0.1))
        h2 = ml.ml_dispatch('restrict', f, ml.ml_horzcat(0.1, 1))
        x = ml.ml_transpose(ml.linspace(ml.ml_neg(1), 1, 100))
        err1 = ml.norm(ml.feval(ml.ml_sub(ml.ml_cell_get(g, 1), h1), x), ml.inf)
        err2 = ml.norm(ml.feval(ml.ml_sub(ml.ml_cell_get(g, 2), h2), x), ml.inf)
        tol = ml.ml_mtimes(10, ml.eps)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(err1, tol)) and ml.ml_bool(ml.ml_lt(err2, tol))), n, 10)
    return pass_

def test_spotcheck_restrict(testclass: Any = _UNSET, fun_op: Any = _UNSET, subint: Any = _UNSET, pref: Any = _UNSET) -> Any:
    result = ml.ml_empty()
    f = testclass.make(fun_op, ml.ml_empty(), pref)
    g = ml.ml_dispatch('restrict', f, subint)
    a = ml.ml_get(subint, 1)
    b = ml.ml_get(subint, 2)
    map = (lambda a=a, b=b: (lambda t: ml.ml_sub(ml.ml_mtimes(ml.ml_mrdivide(2, ml.ml_sub(b, a)), ml.ml_sub(t, a)), 1)))()
    x = ml.ml_transpose(ml.linspace(a, b, 100))
    y_exact = ml.ml_get(fun_op, x)
    y_approx = ml.feval(g, ml.ml_get(map, x))
    result = ml.ml_lt(ml.norm(ml.ml_sub(y_exact, y_approx), ml.Inf), ml.ml_mtimes(1e3, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps))))
    return result
