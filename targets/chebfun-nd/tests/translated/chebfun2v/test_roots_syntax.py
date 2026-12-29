"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_roots_syntax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_roots_syntax(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    pdomain = ml.ml_horzcat(0.01, 25)
    phidomain = ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi))
    V1 = ml.ml_horzcat(phidomain, pdomain)
    phi = chebfun2(ml.ml_anon((lambda phi, p: phi), '@(phi,p)phi'), V1)
    p = chebfun2(ml.ml_anon((lambda phi, p: p), '@(phi,p)p'), V1)
    q = 1.4
    A = ml.ml_add(ml.ml_add(ml.ml_mrdivide(ml.ml_add(ml.ml_times(ml.ml_mtimes(q, ml.cos(ml.ml_mtimes(q, ml.pi))), ml.cos(phi)), ml.ml_times(ml.ml_mtimes(ml.ml_sub(ml.ml_mtimes(2, ml.ml_mpower(q, 2)), 1), ml.sin(ml.ml_mtimes(q, ml.pi))), ml.sin(phi))), ml.ml_sub(ml.ml_mpower(q, 2), 1)), ml.ml_rdivide(ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(q, ml.pi))), p)), ml.ml_rdivide(ml.cos(ml.ml_mtimes(q, ml.pi)), ml.ml_mtimes(q, p)))
    B = ml.ml_sub(ml.ml_add(ml.ml_mrdivide(ml.ml_add(ml.ml_times(ml.ml_mtimes(ml.ml_neg(q), ml.sin(ml.ml_mtimes(q, ml.pi))), ml.cos(phi)), ml.ml_times(ml.ml_mtimes(ml.ml_sub(ml.ml_mtimes(2, ml.ml_mpower(q, 2)), 1), ml.cos(ml.ml_mtimes(q, ml.pi))), ml.sin(phi))), ml.ml_sub(ml.ml_mpower(q, 2), 1)), ml.ml_rdivide(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(q, ml.pi))), p)), ml.ml_rdivide(ml.sin(ml.ml_mtimes(q, ml.pi)), ml.ml_mtimes(q, p)))
    eq43 = ml.ml_sub(ml.ml_add(ml.ml_sub(1, ml.ml_mtimes(ml.ml_times(ml.ml_times(q, A), p), ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), q)))), ml.ml_mtimes(ml.ml_times(ml.ml_times(q, B), p), ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), q)))), ml.ml_mrdivide(ml.ml_times(ml.ml_times(ml.ml_mpower(q, 2), p), ml.cos(phi)), ml.ml_sub(ml.ml_mpower(q, 2), 1)))
    eq44 = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_times(ml.ml_mpower(q, 2), A), ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), q))), ml.ml_mtimes(ml.ml_times(ml.ml_mpower(q, 2), B), ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), q)))), ml.ml_mrdivide(ml.ml_times(ml.ml_mpower(q, 2), ml.sin(phi)), ml.ml_sub(ml.ml_mpower(q, 2), 1)))
    r1 = ml.roots(eq43, eq44, 'ms')
    r2 = ml.roots(eq43, eq44)
    r3 = ml.roots(eq43, eq44, 'resultant')
    r4 = ml.roots(ml.ml_vertcat(eq43, eq44), 'ms')
    r5 = ml.roots(ml.ml_vertcat(eq43, eq44))
    r6 = ml.roots(ml.ml_vertcat(eq43, eq44), 'resultant')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r1, r2)), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r1, r3)), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r1, r4)), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r1, r5)), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r1, r6)), tol), 5)
    return pass_
