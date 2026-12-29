"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_mrdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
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
        tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(x, y)), '@(x,y,z)x+y'))
        g = ml.ml_mrdivide(f, 2)
        exact = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mrdivide(ml.ml_add(x, y), 2)), '@(x,y,z)(x+y)/2'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 1)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_times(x, z)), '@(x,y,z)x.*z'))
        g = ml.ml_mrdivide(f, ml.ml_neg(3))
        exact = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mrdivide(ml.ml_times(ml.ml_neg(x), z), 3)), '@(x,y,z)-x.*z/3'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 2)
        f = ballfun(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'))
        g = ml.ml_mrdivide(f, 1j)
        exact = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(ml.ml_neg(1j), y)), '@(x,y,z)-1i*y'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 3)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
