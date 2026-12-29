"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_optimization.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_optimization(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    tt = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(20000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    Battery = ml.ml_cell((ml.ml_anon((lambda x, y: ml.cos(ml.ml_mtimes(ml.pi, x))), '@(x,y)cos(pi*x)'), ml.ml_anon((lambda x, y: ml.cos(ml.ml_mtimes(ml.pi, y))), '@(x,y)cos(pi*y)'), ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, y)))), '@(x,y)cos(pi*x).*cos(pi*y)'), ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), y)))), '@(x,y)cos(2*pi*x).*cos(2*pi*y)'), ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_add(ml.ml_power(ml.ml_sub(x, ml.ml_mrdivide(1, ml.sqrt(2))), 2), ml.ml_power(y, 2))))), '@(x,y)exp(-10*((x-1/sqrt(2)).^2+y.^2))')))
    Maxi = ml.ml_vertcat(1, 1, 1, 1, 1)
    Mini = ml.ml_vertcat(ml.ml_neg(1), ml.ml_neg(1), ml.ml_neg(1), ml.ml_neg(1), 0)
    tt = ml.ml_empty()
    for jj in ml.ml_iter(ml.ml_colon(1, ml.length(Battery))):
        f = ml.ml_cell_get(Battery, jj)
        g = diskfun(f)
        s = ml.tic()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'minandmax2', g)
        Y = _out_0
        X = _out_1
        t = ml.toc(s)
        tt = ml.ml_set_cow(tt, t, jj)
        err = ml.ml_set_cow(err, ml.ml_add(ml.norm(ml.ml_sub(ml.ml_get(Y, 1), ml.ml_get(Mini, jj))), ml.norm(ml.ml_sub(ml.ml_get(Y, 2), ml.ml_get(Maxi, jj)))), jj)
    pass_ = ml.ml_lt(err, tol)
    return pass_
