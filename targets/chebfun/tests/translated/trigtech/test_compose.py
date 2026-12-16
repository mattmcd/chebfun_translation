"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_compose(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    f = testclass.make((lambda x: ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, ml.ml_sub(x, 0.1))))))
    g = ml.compose(f, ml.sin, ml.ml_empty(), ml.ml_empty(), pref)
    h = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, ml.ml_sub(x, 0.1)))))))
    n = ml.max(ml.length(g), ml.length(h))
    g = ml.ml_dispatch('prolong', g, n)
    h = ml.ml_dispatch('prolong', h, n)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h, 'coeffs'), ml.ml_getfield(g, 'coeffs')), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), 1)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))))))
    g = ml.compose(f, ml.sin, ml.ml_empty(), ml.ml_empty(), pref)
    h = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, x)))), ml.sin(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))))))
    n = ml.max(ml.length(g), ml.length(h))
    g = ml.ml_dispatch('prolong', g, n)
    h = ml.ml_dispatch('prolong', h, n)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h, 'coeffs'), ml.ml_getfield(g, 'coeffs')), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), 2)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))))))
    g = ml.compose(f, ml.sin, ml.ml_empty(), ml.ml_empty(), pref)
    x = g.points()
    values = ml.ml_getfield(g, 'values')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sin(ml.ml_horzcat(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))))), values), ml.inf), ml.ml_mtimes(100, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), 3)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), x))))))
    g = ml.compose(f, ml.sin, ml.ml_empty(), ml.ml_empty(), pref)
    x = g.points()
    values = ml.ml_getfield(g, 'values')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sin(ml.ml_horzcat(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), x))))), values), ml.inf), ml.ml_mtimes(100, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), 4)
    f1 = testclass.make((lambda x: ml.exp(ml.sin(ml.ml_mtimes(ml.pi, x)))))
    f2 = testclass.make((lambda x: ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x)))))
    g = ml.compose(f1, ml.ml_add, f2, ml.ml_empty(), pref)
    x = ml.ml_getfield(g, 'points')
    h = testclass.make(ml.ml_add(ml.exp(ml.sin(ml.ml_mtimes(ml.pi, x))), ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x)))))
    hvalues = h.coeffs2vals(ml.ml_getfield(h, 'coeffs'))
    gvalues = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hvalues, gvalues), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), 5)
    f1 = testclass.make((lambda x: ml.exp(ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x))))))
    f2 = testclass.make((lambda x: ml.exp(ml.ml_horzcat(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.sin(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, x))))))))
    g = ml.compose(f1, ml.ml_times, f2, ml.ml_empty(), pref)
    x = ml.ml_getfield(g, 'points')
    h = testclass.make(ml.ml_horzcat(ml.exp(ml.ml_add(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)))), ml.exp(ml.ml_add(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.sin(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, x))))))))
    hvalues = h.coeffs2vals(ml.ml_getfield(h, 'coeffs'))
    gvalues = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hvalues, gvalues), ml.inf), ml.max(ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', h)), ml.eps))), 6)
    f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))))
    g = testclass.make((lambda x: ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x)))))
    h = ml.compose(f, g)
    hvalues = h.coeffs2vals(ml.ml_getfield(h, 'coeffs'))
    x = testclass.trigpts(ml.length(h))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hvalues, ml.exp(ml.cos(ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, x)))))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), 7)
    f = testclass.make((lambda x: ml.cos(ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, x))))))
    g = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, ml.ml_sub(x, 0.1))), ml.cos(ml.ml_mtimes(ml.pi, ml.ml_add(x, 0.5))))))
    h = ml.compose(f, g)
    x = testclass.trigpts(ml.length(h))
    hvalues = h.coeffs2vals(ml.ml_getfield(h, 'coeffs'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hvalues, ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, ml.ml_sub(ml.cos(ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, x)))), 0.1))), ml.cos(ml.ml_mtimes(ml.pi, ml.ml_add(ml.cos(ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, x)))), 0.5))))), ml.inf), ml.ml_mtimes(100, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), 8)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, ml.ml_sub(x, 0.1))), ml.cos(ml.ml_mtimes(ml.pi, ml.ml_add(x, 0.5))))))
    g = testclass.make((lambda x: ml.cos(ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, x))))))
    h = ml.compose(f, g)
    x = testclass.trigpts(ml.length(h))
    hvalues = h.coeffs2vals(ml.ml_getfield(h, 'coeffs'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hvalues, ml.cos(ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, ml.ml_sub(x, 0.1))), ml.cos(ml.ml_mtimes(ml.pi, ml.ml_add(x, 0.5))))))))), ml.inf), ml.ml_mtimes(100, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), 9)
    try:
        f = testclass.make((lambda x: ml.ml_horzcat(ml.exp(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, ml.ml_sub(x, 0.14))))), ml.exp(ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, ml.ml_sub(x, 0.14))))))))
        g = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)))))
        ml.compose(f, g)
        pass_ = ml.ml_set(pass_, ml.false, 10)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TRIGTECH:compose:arrval'), 10)
    try:
        f = testclass.make((lambda x: ml.ml_horzcat(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.sin(ml.ml_mtimes(ml.pi, ml.ml_sub(x, 0.17))))))
        g = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))))
        ml.compose(f, ml.ml_add, g)
        pass_ = ml.ml_set(pass_, ml.false, 11)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TRIGTECH:compose:dim'), 11)
    return pass_
