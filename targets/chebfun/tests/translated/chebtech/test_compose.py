"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_compose(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 4)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
            if ml.ml_bool(ml.ml_eq(n, 3)):
                pref = ml.ml_setfield(pref, 'refinementFunction', 'resampling')
            if ml.ml_bool(ml.ml_eq(n, 4)):
                pref = ml.ml_setfield(pref, 'extrapolate', ml.true)
        f = testclass.make((lambda x: x))
        g = ml.compose(f, ml.sin, ml.ml_empty(), ml.ml_empty(), pref)
        h = testclass.make(ml.sin)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h, 'coeffs'), ml.ml_getfield(g, 'coeffs')), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), n, 1)
        f = testclass.make((lambda x: ml.ml_horzcat(x, x)))
        g = ml.compose(f, ml.sin, ml.ml_empty(), ml.ml_empty(), pref)
        h = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.sin(x))))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h, 'coeffs'), ml.ml_getfield(g, 'coeffs')), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), n, 2)
        f = testclass.make((lambda x: ml.ml_horzcat(x, ml.ml_power(x, 2))))
        g = ml.compose(f, ml.sin, ml.ml_empty(), ml.ml_empty(), pref)
        x = g.points()
        values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sin(ml.ml_horzcat(x, ml.ml_power(x, 2))), values), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), n, 3)
        f = testclass.make((lambda x: ml.ml_horzcat(x, x, ml.ml_power(x, 2))))
        g = ml.compose(f, ml.sin, ml.ml_empty(), ml.ml_empty(), pref)
        x = g.points()
        values = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sin(ml.ml_horzcat(x, x, ml.ml_power(x, 2))), values), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), n, 4)
        f1 = testclass.make((lambda x: ml.sin(x)))
        f2 = testclass.make((lambda x: ml.cos(x)))
        g = ml.compose(f1, ml.ml_add, f2, ml.ml_empty(), pref)
        x = ml.ml_getfield(g, 'points')
        h = testclass.make(ml.ml_add(ml.sin(x), ml.cos(x)))
        hvalues = h.coeffs2vals(ml.ml_getfield(h, 'coeffs'))
        gvalues = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hvalues, gvalues), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), n, 5)
        f1 = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))))
        f2 = testclass.make((lambda x: ml.ml_horzcat(ml.cos(x), ml.exp(x))))
        g = ml.compose(f1, ml.ml_times, f2, ml.ml_empty(), pref)
        h = testclass.make((lambda x: ml.ml_horzcat(ml.ml_times(ml.sin(x), ml.cos(x)), ml.ml_times(ml.cos(x), ml.exp(x)))))
        hvalues = h.coeffs2vals(ml.ml_getfield(h, 'coeffs'))
        gvalues = g.coeffs2vals(ml.ml_getfield(g, 'coeffs'))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hvalues, gvalues), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)))), n, 6)
        f = testclass.make((lambda x: ml.ml_power(x, 2)))
        g = testclass.make((lambda x: ml.sin(x)))
        h = ml.compose(f, g)
        hvalues = h.coeffs2vals(ml.ml_getfield(h, 'coeffs'))
        x = testclass.chebpts(ml.length(h))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hvalues, ml.sin(ml.ml_power(x, 2))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), n, 7)
        f = testclass.make((lambda x: ml.ml_power(x, 2)))
        g = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))))
        h = ml.compose(f, g)
        x = testclass.chebpts(ml.length(h))
        hvalues = h.coeffs2vals(ml.ml_getfield(h, 'coeffs'))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hvalues, ml.ml_horzcat(ml.sin(ml.ml_power(x, 2)), ml.cos(ml.ml_power(x, 2)))), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), n, 8)
        f = testclass.make((lambda x: ml.ml_horzcat(x, ml.ml_power(x, 2))))
        g = testclass.make((lambda x: ml.sin(x)))
        h = ml.compose(f, g)
        x = testclass.chebpts(ml.length(h))
        hvalues = h.coeffs2vals(ml.ml_getfield(h, 'coeffs'))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(hvalues, ml.ml_horzcat(ml.sin(x), ml.sin(ml.ml_power(x, 2)))), ml.inf), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', h), ml.eps)))), n, 9)
        try:
            f = testclass.make((lambda x: ml.ml_horzcat(x, ml.ml_power(x, 2))))
            g = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))))
            ml.compose(f, g)
            pass_ = ml.ml_set(pass_, ml.false, n, 10)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBTECH:compose:arrval'), n, 10)
        try:
            f = testclass.make((lambda x: ml.ml_horzcat(x, ml.ml_power(x, 2))))
            g = testclass.make((lambda x: ml.sin(x)))
            ml.compose(f, ml.ml_add, g)
            if ml.ml_bool(ml.verLessThan('matlab', '9.1')):
                pass_ = ml.ml_set(pass_, ml.false, n, 11)
            else:
                pass_ = ml.ml_set(pass_, ml.true, n, 11)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            if ml.ml_bool(ml.verLessThan('matlab', '9.1')):
                pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'message'), 'Matrix dimensions must agree.'), n, 11)
            else:
                pass_ = ml.ml_set(pass_, ml.false, n, 11)
    return pass_
