"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_restrict.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_restrict(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    f = testclass.make()
    f = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(0.5), 0.5))
    pass_ = ml.ml_set(pass_, ml.isempty(f), 1)
    f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.ml_empty(), pref)
    g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(1), 1))
    pass_ = ml.ml_set(pass_, ml.isequal(f, g), 2)
    try:
        g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(1), 3))
        pass_ = ml.ml_set(pass_, 0, 3)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'TRIGTECH:restrict:badinterval'), 3)
    try:
        g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(2), 1))
        pass_ = ml.ml_set(pass_, 0, 4)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'TRIGTECH:restrict:badinterval'), 4)
    try:
        g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.25), 0.3, 0.1, 1))
        pass_ = ml.ml_set(pass_, 0, 5)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'TRIGTECH:restrict:badinterval'), 5)
    pass_ = ml.ml_set(pass_, test_spotcheck_restrict(testclass, (lambda x: ml.ml_sub(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), 1)), ml.ml_horzcat(ml.ml_neg(0.5), 0.5), pref), 6)
    pass_ = ml.ml_set(pass_, test_spotcheck_restrict(testclass, (lambda x: ml.ml_rdivide(3, ml.ml_sub(5, ml.ml_mtimes(4, ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))))), ml.ml_horzcat(ml.ml_neg(0.5), 0.5), pref), 7)
    pass_ = ml.ml_set(pass_, test_spotcheck_restrict(testclass, (lambda x: ml.cos(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), x))), ml.ml_horzcat(ml.ml_neg(0.25), 0.25), pref), 8)
    f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), x))), ml.ml_empty(), pref)
    try:
        g = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5))
        pass_ = ml.ml_set(pass_, ml.false, 9)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        if ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TRIGTECH:restrict:multIntervals')):
            pass_ = ml.ml_set(pass_, ml.true, 9)
        else:
            ml.rethrow(ME)
    h1 = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5)))
    h2 = ml.ml_dispatch('restrict', f, ml.ml_horzcat(0, 0.5))
    g = testclass.make((lambda x: ml.ml_neg(ml.sin(ml.ml_mtimes(ml.pi, x)))), ml.ml_empty(), pref)
    x = ml.ml_transpose(ml.linspace(ml.ml_neg(1), 1, 100))
    err1 = ml.norm(ml.feval(ml.ml_sub(g, h1), x), ml.inf)
    err2 = ml.norm(ml.feval(ml.ml_sub(g, h2), x), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(err1, err2), ml.ml_mtimes(10, ml.eps)), 9)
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
    result = ml.ml_lt(ml.norm(ml.ml_sub(y_exact, y_approx), ml.Inf), ml.ml_mtimes(100, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps))))
    return result
