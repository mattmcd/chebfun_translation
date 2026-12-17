"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_ellipjODE.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ellipjODE(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = 1e-10
    m = 0.1
    K = ml.ellipke(m)
    d = ml.ml_horzcat(0, K)
    x = chebfun((lambda x: x), d)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ellipj, x, m)
    sn = _out_0
    cn = _out_1
    dn = _out_2
    N = chebop(d)
    N = ml.ml_setfield(N, 'op', (lambda m=m: (lambda x, u: ml.ml_sub(ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(ml.ml_add(1, m), u)), ml.ml_mtimes(ml.ml_mtimes(2, m), ml.ml_power(u, 3)))))())
    N = ml.ml_setfield(N, 'lbc', (lambda u: u))
    N = ml.ml_setfield(N, 'rbc', (lambda u: ml.ml_sub(u, 1)))
    u = ml.ml_mldivide(N, 0)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(u, sn), ml.inf), 1)
    N = ml.ml_setfield(N, 'op', (lambda m=m: (lambda x, u: ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(ml.ml_sub(1, ml.ml_mtimes(2, m)), u)), ml.ml_mtimes(ml.ml_mtimes(2, m), ml.ml_power(u, 3)))))())
    N = ml.ml_setfield(N, 'lbc', (lambda u: ml.ml_sub(u, 1)))
    N = ml.ml_setfield(N, 'rbc', (lambda u: u))
    u = ml.ml_mldivide(N, 0, pref)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(u, cn), ml.inf), 2)
    pass_ = ml.ml_lt(err, ml.ml_horzcat(tol, tol))
    return pass_
