"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_coeffs2vals_vals2coeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
randnfundisk = LazySymbol('chebfun_nd.translated.randnfundisk', 'randnfundisk')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_coeffs2vals_vals2coeffs(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        j = 1
        f = diskfun(ml.ml_anon((lambda x, y: ml.sin(ml.ml_mtimes(4, ml.ml_add(ml.ml_power(ml.ml_sub(ml.ml_mtimes(3, x), 0.4), 2), y)))), '@(x,y)sin(4*((3*x-.4).^2+y))'))
        exact = ml.ml_dispatch('coeffs2', f)
        cfs = diskfun.vals2coeffs(diskfun.coeffs2vals(exact))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(exact, ml.ML_COLON), ml.ml_get(cfs, ml.ML_COLON)), 'inf'), tol), j)
        j = ml.ml_add(j, 1)
        f = diskfun(ml.ml_anon((lambda x, y: ml.exp(ml.ml_sub(ml.ml_mtimes(ml.ml_neg(2), ml.ml_power(x, 3)), ml.ml_power(ml.ml_sub(y, 0.4), 3)))), '@(x,y)exp(-2*x.^3-(y-.4).^3)'))
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        c = _out_0
        d = _out_1
        r = _out_2
        g = ml.ml_mtimes(ml.ml_mtimes(c, d), ml.ml_transpose(r))
        r = chebpts(51)
        t = trigpts(106, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, t, r)
        tt = _out_0
        rr = _out_1
        F = ml.ml_get(g, tt, rr)
        cfs = diskfun.vals2coeffs(F)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(cfs, ml.ml_dispatch('coeffs2', f, 106, 51)), 'inf'), tol), j)
        j = ml.ml_add(j, 1)
        vals = diskfun.coeffs2vals(ml.ml_dispatch('coeffs2', f))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, vals)
        m = _out_0
        n = _out_1
        t = trigpts(n, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
        r = chebpts(m)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, t, r)
        tt = _out_0
        rr = _out_1
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, tt, rr), vals), 'inf'), ml.ml_mtimes(1e2, tol)), j)
        j = ml.ml_add(j, 1)
        f = randnfundisk(0.3)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        c = _out_0
        d = _out_1
        r = _out_2
        c = ml.ml_getfield(c, 'coeffs')
        r = ml.ml_getfield(r, 'coeffs')
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, diskfun.coeffs2vals, c, d, r)
        u = _out_0
        s = _out_1
        v = _out_2
        vals = diskfun.coeffs2vals(ml.ml_dispatch('coeffs2', f))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(vals, ml.ml_mtimes(ml.ml_mtimes(u, s), ml.ml_transpose(v))), 'inf'), ml.ml_mtimes(10, tol)), j)
        j = ml.ml_add(j, 1)
        tt = trigpts(100, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
        rr = chebpts(51)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        c = _out_0
        d = _out_1
        r = _out_2
        c = ml.ml_get(c, rr)
        r = ml.ml_get(r, tt)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, diskfun.vals2coeffs, c, d, r)
        u = _out_0
        s = _out_1
        v = _out_2
        F = ml.ml_dispatch('coeffs2', f, 100, 51)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F, ml.ml_mtimes(ml.ml_mtimes(u, s), ml.ml_transpose(v))), 'inf'), ml.ml_mtimes(3, tol)), j)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
