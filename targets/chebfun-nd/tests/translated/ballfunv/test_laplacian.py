"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfunv/test_laplacian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_laplacian(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e7, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), ml.ml_power(z, 2))), '@(x,y,z)x.^2+y.^2+z.^2'))
        V = ballfunv(f, ml.ml_mtimes(2, f), ml.ml_neg(f))
        g = ml.ml_dispatch('laplacian', V)
        exact = ballfunv(ballfun(ml.ml_anon((lambda x, y, z: 6), '@(x,y,z)6')), ballfun(ml.ml_anon((lambda x, y, z: 12), '@(x,y,z)12')), ballfun(ml.ml_anon((lambda x, y, z: ml.ml_neg(6)), '@(x,y,z)-6')))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 1)
        f1 = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(x, y))), '@(x,y,z)cos(x.*y)'))
        f2 = ballfun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(y, z))), '@(x,y,z)sin(y.*z)'))
        f3 = ballfun(ml.ml_anon((lambda x, y, z: ml.ml_power(z, 3)), '@(x,y,z)z.^3'))
        v = ballfunv(f1, f2, f3)
        g = ml.ml_dispatch('laplacian', v)
        exact = ml.ml_sub(ml.ml_dispatch('grad', ml.ml_dispatch('div', v)), ml.ml_dispatch('curl', ml.ml_dispatch('curl', v)))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, exact)), tol), 2)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
