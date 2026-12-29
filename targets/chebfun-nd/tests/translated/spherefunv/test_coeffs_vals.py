"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefunv/test_coeffs_vals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
randnfunsphere = LazySymbol('chebfun_nd.translated.randnfunsphere', 'randnfunsphere')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_coeffs_vals(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        j = 1
        u = randnfunsphere(0.3)
        v = randnfunsphere(0.4)
        w = randnfunsphere(0.3)
        f = ml.ml_vertcat(u, v, w)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'coeffs2', f)
        x = _out_0
        y = _out_1
        z = _out_2
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(spherefun.coeffs2spherefun(x), u), ml.inf), tol), j)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(spherefun.coeffs2spherefun(y), v), ml.inf), tol), ml.ml_add(j, 1))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(spherefun.coeffs2spherefun(z), w), ml.inf), ml.ml_mtimes(10, tol)), ml.ml_add(j, 2))
        j = ml.ml_add(j, 3)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'coeffs2', f, 50, 60)
        x = _out_0
        y = _out_1
        z = _out_2
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(x, ml.ml_dispatch('coeffs2', u, 50, 60)), ml.inf), tol), j)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, ml.ml_dispatch('coeffs2', v, 50, 60)), ml.inf), tol), ml.ml_add(j, 1))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(z, ml.ml_dispatch('coeffs2', w, 50, 60)), ml.inf), tol), ml.ml_add(j, 2))
        j = ml.ml_add(j, 3)
        f2 = spherefunv.coeffs2spherefunv(ml.ml_dispatch('coeffs2', u), ml.ml_dispatch('coeffs2', v), ml.ml_dispatch('coeffs2', w))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, f2)), tol), j)
        j = ml.ml_add(j, 1)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'coeffs2', f2)
        x = _out_0
        y = _out_1
        z = _out_2
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, spherefunv.coeffs2vals, x, y, z)
        u = _out_0
        v = _out_1
        w = _out_2
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(spherefun.coeffs2vals(x), u), 'inf'), tol), j)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(spherefun.coeffs2vals(y), v), 'inf'), tol), ml.ml_add(j, 1))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(spherefun.coeffs2vals(z), w), 'inf'), tol), ml.ml_add(j, 2))
        j = ml.ml_add(j, 2)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, spherefunv.vals2coeffs, u, v, w)
        a = _out_0
        b = _out_1
        c = _out_2
        pass_ = ml.ml_set_cow(pass_, ml.norm(ml.ml_sub(x, a), 'inf'), j)
        pass_ = ml.ml_set_cow(pass_, ml.norm(ml.ml_sub(y, b), 'inf'), ml.ml_add(j, 1))
        pass_ = ml.ml_set_cow(pass_, ml.norm(ml.ml_sub(z, c), 'inf'), ml.ml_add(j, 2))
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
