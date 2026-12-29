"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_construction.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_construction(prefs: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (prefs,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        prefs = chebfunpref()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(prefs, 'techPrefs'), 'chebfuneps'))
    N = chebop2((lambda u: ml.ml_dispatch('laplacian', u)))
    N = ml.ml_setfield(N, 'lbc', 1)
    N = ml.ml_setfield(N, 'rbc', 1)
    N = ml.ml_setfield(N, 'ubc', 1)
    N = ml.ml_setfield(N, 'dbc', 1)
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, 1)), tol), 1)
    N = chebop2((lambda u: ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2))))
    N = ml.ml_setfield(N, 'lbc', 1)
    N = ml.ml_setfield(N, 'rbc', 1)
    N = ml.ml_setfield(N, 'ubc', 1)
    N = ml.ml_setfield(N, 'dbc', 1)
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, 1)), tol), 2)
    N = chebop2((lambda u: ml.ml_dispatch('laplacian', u)), ml.ml_horzcat(0, 1, 0, 1))
    N = ml.ml_setfield(N, 'lbc', 1)
    N = ml.ml_setfield(N, 'rbc', 1)
    N = ml.ml_setfield(N, 'ubc', 1)
    N = ml.ml_setfield(N, 'dbc', 1)
    u = ml.ml_mldivide(N, 0)
    myone = chebfun2((lambda x, y: ml.ml_add(1, ml.ml_mtimes(0, x))), ml.ml_horzcat(0, 1, 0, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, myone)), tol), 3)
    N = chebop2((lambda u: ml.ml_dispatch('laplacian', u)))
    N = ml.ml_setfield(N, 'lbc', (lambda x: ml.ml_add(1, ml.ml_mtimes(0, x))))
    N = ml.ml_setfield(N, 'rbc', chebfun((lambda x: ml.ml_add(1, ml.ml_mtimes(0, x)))))
    N = ml.ml_setfield(N, 'ubc', 1)
    N = ml.ml_setfield(N, 'dbc', 1)
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, 1)), tol), 4)
    N = chebop2((lambda u: ml.ml_dispatch('laplacian', u)))
    N = ml.ml_setfield(N, 'lbc', ml.sin)
    N = ml.ml_setfield(N, 'rbc', chebfun((lambda x: ml.ml_add(1, ml.ml_mtimes(0, x)))))
    N = ml.ml_setfield(N, 'ubc', 1)
    N = ml.ml_setfield(N, 'dbc', 1)
    N = chebop2((lambda u: ml.ml_dispatch('laplacian', u)))
    N = ml.ml_setfield(N, 'lbc', (lambda x, u: ml.diff(u)))
    N = ml.ml_setfield(N, 'rbc', chebfun((lambda x: ml.ml_add(1, ml.ml_mtimes(0, x)))))
    N = ml.ml_setfield(N, 'ubc', 1)
    N = ml.ml_setfield(N, 'dbc', 1)
    u = ml.ml_mldivide(N, 0)
    N1 = chebop2((lambda x, y, u: ml.ml_add(ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2)), ml.ml_times(x, u))))
    x = chebfun2((lambda x, y: x))
    N2 = chebop2((lambda x=x: (lambda u: ml.ml_add(ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2)), ml.ml_times(x, u))))())
    C1 = ml.ml_getfield(N1, 'coeffs')
    C2 = ml.ml_getfield(N2, 'coeffs')
    return pass_
