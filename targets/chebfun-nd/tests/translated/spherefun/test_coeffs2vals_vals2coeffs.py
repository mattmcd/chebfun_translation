"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_coeffs2vals_vals2coeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
randnfunsphere = LazySymbol('chebfun_nd.translated.randnfunsphere', 'randnfunsphere')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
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
        f = spherefun(ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_neg(ml.ml_add(ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.4), 2), ml.ml_power(ml.ml_sub(y, 0.9), 2)), ml.ml_power(ml.ml_sub(z, 0.1), 2))))), '@(x,y,z)exp(-((x-.4).^2+(y-.9).^2+(z-.1).^2))'))
        exact = ml.ml_dispatch('coeffs2', f)
        cfs = spherefun.vals2coeffs(spherefun.coeffs2vals(exact))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(exact, ml.ML_COLON), ml.ml_get(cfs, ml.ML_COLON)), 'inf'), tol), j)
        j = ml.ml_add(j, 1)
        f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y)), ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), z)))), '@(x,y,z)sin(pi*x.*y)+sin(pi*x.*z)'))
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        c = _out_0
        d = _out_1
        r = _out_2
        g = ml.ml_mtimes(ml.ml_mtimes(c, d), ml.ml_transpose(r))
        lam = trigpts(50, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
        th = trigpts(60, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, th, lam)
        tt = _out_0
        ll = _out_1
        F = ml.ml_get(g, tt, ll)
        cfs = spherefun.vals2coeffs(F)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(cfs, ml.ml_dispatch('coeffs2', f, 60, 50)), 'inf'), tol), j)
        j = ml.ml_add(j, 1)
        vals = spherefun.coeffs2vals(ml.ml_dispatch('coeffs2', f))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, vals)
        m = _out_0
        n = _out_1
        th = trigpts(n, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
        lam = trigpts(m, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, th, lam)
        tt = _out_0
        ll = _out_1
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, tt, ll), vals), 'inf'), ml.ml_mtimes(1e2, tol)), j)
        j = ml.ml_add(j, 1)
        f = randnfunsphere(0.3)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        c = _out_0
        d = _out_1
        r = _out_2
        c = ml.ml_getfield(c, 'coeffs')
        r = ml.ml_getfield(r, 'coeffs')
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, spherefun.coeffs2vals, c, d, r)
        u = _out_0
        s = _out_1
        v = _out_2
        vals = spherefun.coeffs2vals(ml.ml_dispatch('coeffs2', f))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(vals, ml.ml_mtimes(ml.ml_mtimes(u, s), ml.ml_transpose(v))), 'inf'), ml.ml_mtimes(100, tol)), j)
        j = ml.ml_add(j, 1)
        tt = trigpts(101, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
        ll = trigpts(101, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        c = _out_0
        d = _out_1
        r = _out_2
        c = ml.ml_get(c, ll)
        r = ml.ml_get(r, tt)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, spherefun.vals2coeffs, c, d, r)
        u = _out_0
        s = _out_1
        v = _out_2
        F = ml.ml_dispatch('coeffs2', f, 101, 101)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F, ml.ml_mtimes(ml.ml_mtimes(u, s), ml.ml_transpose(v))), 'inf'), ml.ml_mtimes(3, tol)), j)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
