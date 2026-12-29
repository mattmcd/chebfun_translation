"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_conj_imag_real.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_conj_imag_real(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_add(x, 0.1), y))), '@(x,y)cos((x+.1).*y)'))
    u = ml.ml_dispatch('grad', f)
    ml.rng(7)
    r0 = ml.rand()
    th0 = ml.ml_mtimes(ml.pi, ml.ml_sub(ml.ml_mtimes(2, ml.rand()), 1))
    v = ml.conj(u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, th0, r0, 'polar'), ml.ml_get(v, th0, r0, 'polar'))), tol), 1)
    v = ml.real(u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, th0, r0, 'polar'), ml.ml_get(v, th0, r0, 'polar'))), tol), 2)
    v = ml.imag(u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(v), tol), 3)
    return pass_
