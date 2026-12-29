"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_syntax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_syntax(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    for jj in ml.ml_iter(ml.ml_colon(1, 2)):
        f = (lambda jj=jj: ml.ml_anon((lambda x, y: ml.ml_mtimes(jj, ml.sin(ml.ml_times(x, y)))), '@(x,y)jj*sin(x.*y)'))()
        g = (lambda jj=jj: ml.ml_anon((lambda x, y: ml.ml_mtimes(jj, ml.cos(ml.ml_times(x, y)))), '@(x,y)jj*cos(x.*y)'))()
        fd = diskfun(f)
        gd = diskfun(g)
        F1 = diskfunv(f, g)
        F2 = diskfunv(fd, gd)
        F3 = ml.ml_vertcat(fd, gd)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F1, F2)), tol), 1, jj)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F2, F3)), tol), 2, jj)
    pass_ = ml.ml_ctranspose(ml.ml_get(pass_, ml.ML_COLON))
    return pass_
