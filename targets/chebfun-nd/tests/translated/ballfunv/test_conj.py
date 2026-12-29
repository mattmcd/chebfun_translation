"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfunv/test_conj.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_conj(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ballfun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
        V = ml.conj(ballfunv(f, f, f))
        g = ballfun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
        exact = ballfunv(g, g, g)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(V, exact)), tol), 1)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(y, ml.ml_mtimes(1j, z))), '@(x,y,z)y+1i*z'))
        V = ml.conj(ballfunv(f, f, f))
        g = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_sub(y, ml.ml_mtimes(1j, z))), '@(x,y,z)y-1i*z'))
        exact = ballfunv(g, g, g)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(V, exact)), tol), 2)
        f1 = ballfun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
        f2 = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(1j, z)), '@(x,y,z)1i*z'))
        f3 = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(y), ml.ml_mtimes(1j, ml.sin(x)))), '@(x,y,z)cos(y)+1i*sin(x)'))
        V = ml.conj(ballfunv(f1, f2, f3))
        g1 = ballfun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
        g2 = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(ml.ml_neg(1j), z)), '@(x,y,z)-1i*z'))
        g3 = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.cos(y), ml.ml_mtimes(1j, ml.sin(x)))), '@(x,y,z)cos(y)-1i*sin(x)'))
        exact = ballfunv(g1, g2, g3)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(V, exact)), tol), 3)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
