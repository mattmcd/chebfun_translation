"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_expm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_expm() -> Any:
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    pref = ml.ml_empty()
    tol = 1e-9
    d = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    x = chebfun('x', d)
    pref = cheboppref()
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, linop.primitiveOperators, d)
    Z = _out_0
    I = _out_1
    D = _out_2
    C = _out_3
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, linop.primitiveFunctionals, d)
    z = _out_0
    E = _out_1
    s = _out_2
    A = linop(ml.ml_mpower(D, 2))
    A = ml.ml_dispatch('addConstraint', A, ml.ml_get(E, ml.ml_neg(ml.pi)), 0)
    A = ml.ml_dispatch('addConstraint', A, ml.ml_get(E, ml.pi), 0)
    u0 = ml.ml_times(ml.sin(ml.exp(x)), ml.ml_sub(ml.ml_mpower(ml.pi, 2), ml.ml_power(x, 2)))
    t = 0.02
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    u = ml.expm(A, t, u0, pref)
    exact = ml.ml_neg(4.720369127510475)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(u, ml.ml_mrdivide(ml.pi, 2)), exact)), 1, 1)
    err = ml.ml_set(err, ml.abs(ml.ml_get(u, ml.ml_neg(ml.pi))), 1, 2)
    err = ml.ml_set(err, ml.abs(ml.ml_get(u, ml.pi)), 1, 3)
    tol = 1e-9
    d = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    x = chebfun('x', d)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, linop.primitiveOperators, d)
    Z = _out_0
    I = _out_1
    D = _out_2
    C = _out_3
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, linop.primitiveFunctionals, d)
    z = _out_0
    E = _out_1
    s = _out_2
    A = linop(ml.ml_mpower(D, 2))
    A = ml.ml_dispatch('addConstraint', A, ml.ml_get(E, ml.ml_neg(ml.pi)), 0)
    A = ml.ml_dispatch('addConstraint', A, ml.ml_get(E, ml.pi), 0)
    u0 = chebfun((lambda x: ml.ml_add(ml.ml_mrdivide(ml.ml_neg(ml.abs(x)), ml.pi), 1)), ml.ml_horzcat(ml.ml_neg(ml.pi), 0, ml.pi))
    u = ml.expm(A, 0.01, u0, pref)
    exact = 0.95545945604534127
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(u, 0.1), exact)), 2, 1)
    err = ml.ml_set(err, ml.abs(ml.ml_get(u, ml.ml_neg(ml.pi))), 2, 2)
    err = ml.ml_set(err, ml.abs(ml.ml_get(u, ml.pi)), 2, 3)
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc1)
    x = chebfun((lambda x: x), d, 'chebkind', 1)
    u0 = ml.ml_times(ml.sin(ml.exp(x)), ml.ml_sub(ml.ml_mpower(ml.pi, 2), ml.ml_power(x, 2)))
    u = ml.expm(A, 0.02, u0, pref)
    exact = ml.ml_neg(4.720369127510475)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(u, ml.ml_mrdivide(ml.pi, 2)), exact)), 3, 1)
    err = ml.ml_set(err, ml.abs(ml.ml_get(u, ml.ml_neg(ml.pi))), 3, 2)
    err = ml.ml_set(err, ml.abs(ml.ml_get(u, ml.pi)), 3, 3)
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc1)
    u0 = chebfun((lambda x: ml.ml_add(ml.ml_mrdivide(ml.ml_neg(ml.abs(x)), ml.pi), 1)), ml.ml_horzcat(ml.ml_neg(ml.pi), 0, ml.pi), 'chebkind', 1)
    u = ml.expm(A, 0.01, u0, pref)
    exact = 0.95545945604534127
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(u, 0.1), exact)), 4, 1)
    err = ml.ml_set(err, ml.abs(ml.ml_get(u, ml.ml_neg(ml.pi))), 4, 2)
    err = ml.ml_set(err, ml.abs(ml.ml_get(u, ml.pi)), 4, 3)
    pref = ml.ml_setfield(pref, 'discretization', ultraS)
    x = chebfun((lambda x: x), d)
    u0 = ml.ml_times(ml.sin(ml.exp(x)), ml.ml_sub(ml.ml_mpower(ml.pi, 2), ml.ml_power(x, 2)))
    u = ml.expm(A, 0.02, u0, pref)
    exact = ml.ml_neg(4.720369127510475)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(u, ml.ml_mrdivide(ml.pi, 2)), exact)), 5, 1)
    err = ml.ml_set(err, ml.abs(ml.ml_get(u, ml.ml_neg(ml.pi))), 5, 2)
    err = ml.ml_set(err, ml.abs(ml.ml_get(u, ml.pi)), 5, 3)
    u0 = chebfun((lambda x: ml.ml_add(ml.ml_mrdivide(ml.ml_neg(ml.abs(x)), ml.pi), 1)), ml.ml_horzcat(ml.ml_neg(ml.pi), 0, ml.pi))
    u = ml.expm(A, 0.01, u0, pref)
    exact = 0.95545945604534127
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(u, 0.1), exact)), 6, 1)
    err = ml.ml_set(err, ml.abs(ml.ml_get(u, ml.ml_neg(ml.pi))), 6, 2)
    err = ml.ml_set(err, ml.abs(ml.ml_get(u, ml.pi)), 6, 3)
    u0 = ml.exp(ml.ml_mtimes(ml.ml_neg(55), ml.ml_power(x, 2)))
    A = linop(ml.ml_add(ml.ml_mpower(D, 2), D))
    A = ml.ml_dispatch('addConstraint', A, ml.ml_get(E, ml.ml_neg(ml.pi)), 0)
    A = ml.ml_dispatch('addConstraint', A, ml.ml_get(E, ml.pi), 0)
    v = ml.expm(A, 0, u0, pref)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(u0, v), ml.inf), 7, 1)
    err = ml.ml_set(err, ml.ml_ne(ml.length(u0), ml.length(v)), 7, 2)
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, linop.primitiveOperators, d)
    Z = _out_0
    I = _out_1
    D = _out_2
    C = _out_3
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, linop.primitiveFunctionals, d)
    z = _out_0
    E = _out_1
    s = _out_2
    x = chebfun('x', d)
    U0 = ml.ml_vertcat(ml.ml_power(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), 2), ml.ml_add(1, ml.ml_mtimes(0, x)))
    A = linop(ml.ml_vertcat(ml.ml_horzcat(ml.ml_mpower(D, 2), Z), ml.ml_horzcat(Z, ml.ml_mpower(D, 2))))
    A = ml.ml_dispatch('addConstraint', A, ml.ml_horzcat(ml.ml_get(E, ml.ml_neg(1)), z), 0)
    A = ml.ml_dispatch('addConstraint', A, ml.ml_horzcat(ml.ml_get(E, 1), z), 0)
    A = ml.ml_dispatch('addConstraint', A, ml.ml_horzcat(z, ml.ml_get(E, ml.ml_neg(1))), 0)
    A = ml.ml_dispatch('addConstraint', A, ml.ml_horzcat(z, ml.ml_get(E, 1)), 0)
    V = ml.expm(A, 0, U0, pref)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(U0, V), ml.inf), 8, 1)
    err = ml.ml_set(err, ml.all(ml.ml_ne(ml.cellfun(ml.length, ml.ml_cell((ml.ml_cell_get(U0, ml.ml_colon(1, ml.ml_end(U0, 0, 1))),))), ml.cellfun(ml.length, ml.ml_cell((ml.ml_cell_get(V, ml.ml_colon(1, ml.ml_end(V, 0, 1))),))))), 8, 2)
    pass_ = ml.ml_lt(err, tol)
    return pass_
