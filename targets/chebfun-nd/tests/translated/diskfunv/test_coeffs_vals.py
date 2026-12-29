"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_coeffs_vals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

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
        u = diskfun(ml.ml_anon((lambda x, y: ml.exp(ml.ml_neg(ml.cos(ml.ml_mtimes(ml.pi, ml.ml_add(x, y)))))), '@(x,y)exp(-cos(pi*(x+y)))'))
        v = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(x, ml.sin(ml.ml_times(x, y)))), '@(x,y)x.*sin(x.*y)'))
        f = ml.ml_vertcat(u, v)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'coeffs2', f)
        x = _out_0
        y = _out_1
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(diskfun.coeffs2diskfun(x), u), ml.inf), tol), j)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(diskfun.coeffs2diskfun(y), v), ml.inf), tol), ml.ml_add(j, 1))
        j = ml.ml_add(j, 2)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'coeffs2', f, 50, 60)
        x = _out_0
        y = _out_1
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(x, ml.ml_dispatch('coeffs2', u, 50, 60)), ml.inf), tol), j)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, ml.ml_dispatch('coeffs2', v, 50, 60)), ml.inf), tol), ml.ml_add(j, 1))
        j = ml.ml_add(j, 2)
        f2 = diskfunv.coeffs2diskfunv(ml.ml_dispatch('coeffs2', u), ml.ml_dispatch('coeffs2', v))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, f2)), tol), j)
        j = ml.ml_add(j, 1)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'coeffs2', f2)
        x = _out_0
        y = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, diskfunv.coeffs2vals, x, y)
        u = _out_0
        v = _out_1
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(diskfun.coeffs2vals(x), u), 'inf'), tol), j)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(diskfun.coeffs2vals(y), v), 'inf'), tol), ml.ml_add(j, 1))
        j = ml.ml_add(j, 2)
        _out_0, _out_1 = ml.ml_call_nargout(2, diskfunv.vals2coeffs, u, v)
        a = _out_0
        b = _out_1
        pass_ = ml.ml_set_cow(pass_, ml.norm(ml.ml_sub(x, a), 'inf'), j)
        pass_ = ml.ml_set_cow(pass_, ml.norm(ml.ml_sub(y, b), 'inf'), ml.ml_add(j, 1))
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
