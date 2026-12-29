"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_power.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_power(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
    f = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.cos(lam)), ml.sin(th))), '@(r,lam,th)r.*cos(lam).*sin(th)'), 'spherical')
    g = ml.ml_power(f, 5)
    h = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(ml.ml_power(r, 5), ml.ml_power(ml.cos(lam), 5)), ml.ml_power(ml.sin(th), 5))), '@(r,lam,th)r.^5.*cos(lam).^5.*sin(th).^5'), 'spherical')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, h)), tol), 1)
    return pass_
