"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_diag.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_diag() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun.coeffs2diskfun(0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('iszero', ml.diag(f)), 1)
    ff = ml.ml_anon((lambda th, r: ml.exp(ml.ml_times(ml.ml_times(ml.ml_neg(ml.ml_power(r, 2)), ml.cos(th)), ml.cos(th)))), '@(th,r)exp(-r.^2.*cos(th).*cos(th))')
    f = diskfun(ff, 'polar')
    ml.rng(10062001)
    alp = ml.ml_mtimes(ml.pi, ml.ml_sub(1, ml.ml_mtimes(2, ml.rand(10, 1))))
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(alp))):
        g = chebfun((lambda alp=alp, ff=ff, j=j: ml.ml_anon((lambda r: ml.ml_get(ff, ml.ml_get(alp, j), r)), '@(r)ff(alp(j),r)'))(), ml.ml_horzcat(ml.ml_neg(1), 1))
        d = ml.diag(f, ml.ml_get(alp, j))
        pass_ = ml.ml_set_cow(pass_, ml.norm(ml.ml_sub(g, d)), ml.ml_add(1, j))
    try:
        d = ml.diag(f, ml.ml_mtimes(10, ml.pi))
        pass_ = ml.ml_set_cow(pass_, 0, ml.ml_add(2, j))
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:DISKFUN:diag:angleOutOfRange'), ml.ml_add(2, j))
    return pass_
