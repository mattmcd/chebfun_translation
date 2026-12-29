"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfunv/test_mrdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mrdivide(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        zero = ballfun(ml.ml_anon((lambda x, y, z: 0), '@(x,y,z)0'))
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(y, z))), '@(x,y,z)cos(y.*z)'))
        V = ballfunv(f, zero, zero)
        W = ml.ml_mrdivide(V, 2)
        g = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mrdivide(ml.cos(ml.ml_times(y, z)), 2)), '@(x,y,z)cos(y.*z)/2'))
        exact = ballfunv(g, zero, zero)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(W, exact)), tol), 1)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(y, z))), '@(x,y,z)sin(y.*z)'))
        V = ballfunv(f, f, f)
        W = ml.ml_mrdivide(V, ml.ml_neg(3))
        g = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mrdivide(ml.ml_neg(ml.sin(ml.ml_times(y, z))), 3)), '@(x,y,z)-sin(y.*z)/3'))
        exact = ballfunv(g, g, g)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(W, exact)), tol), 2)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(2, ml.sin(x))), '@(x,y,z)2*sin(x)'))
        V = ballfunv(f, zero, f)
        W = ml.ml_mrdivide(V, 1j)
        g = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mrdivide(ml.ml_mtimes(2, ml.sin(x)), 1j)), '@(x,y,z)2*sin(x)/1i'))
        exact = ballfunv(g, zero, g)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(W, exact)), tol), 3)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
