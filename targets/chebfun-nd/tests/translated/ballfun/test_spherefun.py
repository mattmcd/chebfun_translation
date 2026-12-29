"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_spherefun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_spherefun(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(x, y))), '@(x,y,z)cos(x.*y)'))
        g = spherefun(f)
        h = spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(x, y))), '@(x,y,z)cos(x.*y)'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, h)), tol), 1)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.sin(z)), '@(x,y,z)sin(z)'))
        g = spherefun(f, 0.5)
        h = spherefun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_mtimes(0.5, z))), '@(x,y,z)sin(0.5*z)'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, h)), tol), 2)
        f = ballfun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
        g = ml.ml_get(f, 10, ml.ML_COLON, ml.ML_COLON, 'spherical')
        h = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(10, x)), '@(x,y,z)10*x'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, h)), tol), 3)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
