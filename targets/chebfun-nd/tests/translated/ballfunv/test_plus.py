"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfunv/test_plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plus(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f1 = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(y)), '@(x,y,z)cos(y)'))
        f2 = ballfun(ml.ml_anon((lambda x, y, z: ml.sin(x)), '@(x,y,z)sin(x)'))
        f3 = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(y, z))), '@(x,y,z)cos(y.*z)'))
        f = ballfunv(f1, f2, f3)
        g = ml.ml_add(f, f)
        e1 = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(2, ml.cos(y))), '@(x,y,z)2*cos(y)'))
        e2 = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(2, ml.sin(x))), '@(x,y,z)2*sin(x)'))
        e3 = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(2, ml.cos(ml.ml_times(y, z)))), '@(x,y,z)2*cos(y.*z)'))
        exact = ballfunv(e1, e2, e3)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 1)
        f1 = ballfun(ml.ml_anon((lambda x, y, z: ml.sin(y)), '@(x,y,z)sin(y)'))
        f2 = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(x)), '@(x,y,z)cos(x)'))
        f3 = ballfun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(y, z))), '@(x,y,z)sin(y.*z)'))
        f = ballfunv(f1, f2, f3)
        g = ml.ml_add(f, 1)
        e1 = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.sin(y), 1)), '@(x,y,z)sin(y)+1'))
        e2 = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(x), 1)), '@(x,y,z)cos(x)+1'))
        e3 = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.sin(ml.ml_times(y, z)), 1)), '@(x,y,z)sin(y.*z)+1'))
        exact = ballfunv(e1, e2, e3)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 2)
        f1 = ballfun(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'))
        f2 = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(x)), '@(x,y,z)cos(x)'))
        f3 = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_times(z, x)), '@(x,y,z)z.*x'))
        f = ballfunv(f1, f2, f3)
        g = ml.ml_add(3, f)
        e1 = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(y, 3)), '@(x,y,z)y+3'))
        e2 = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(x), 3)), '@(x,y,z)cos(x)+3'))
        e3 = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(z, x), 3)), '@(x,y,z)z.*x+3'))
        exact = ballfunv(e1, e2, e3)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 3)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
