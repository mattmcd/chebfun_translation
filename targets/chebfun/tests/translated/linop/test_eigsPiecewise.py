"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_eigsPiecewise.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_eigsPiecewise(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    prefs = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    d = ml.ml_horzcat(ml.ml_neg(5), 5)
    x = chebfun('x', d)
    h = 0.1
    a = 4
    b = ml.ml_neg(1)
    c = 0.9
    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, linop.primitiveOperators, d)
    Z = _out_0
    I = _out_1
    diffOp = _out_2
    C = _out_3
    M = _out_4
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, linop.primitiveFunctionals, d)
    z = _out_0
    e = _out_1
    s = _out_2
    r = _out_3
    L = linop(ml.ml_add(ml.ml_mtimes(ml.ml_neg(h), ml.ml_mpower(diffOp, 2)), ml.ml_get(M, ml.ml_mtimes(a, ml.ml_sub(ml.sign(ml.ml_sub(x, b)), ml.sign(ml.ml_sub(x, c)))))))
    L = ml.ml_dispatch('addbc', L, ml.ml_get(e, ml.ml_neg(5)), 0)
    L = ml.ml_dispatch('addbc', L, ml.ml_get(e, 5), 0)
    v4results = ml.ml_vertcat(0.055633547864, 0.058372224970, 0.222492474974, 0.233441822781, 0.500447687842, 0.525062886469)
    prefs = cheboppref()
    prefs = ml.ml_setfield(prefs, 'discretization', chebcolloc1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, L, 6, prefs)
    V = _out_0
    D = _out_1
    e = ml.diag(D)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(e, v4results), ml.inf), 1)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(L, V), ml.ml_mtimes(V, D))), 2)
    prefs = ml.ml_setfield(prefs, 'discretization', chebcolloc2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, L, 6, prefs)
    V = _out_0
    D = _out_1
    e = ml.diag(D)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(e, v4results), ml.inf), 3)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(L, V), ml.ml_mtimes(V, D))), 4)
    prefs = ml.ml_setfield(prefs, 'discretization', ultraS)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, L, 6, prefs)
    V = _out_0
    D = _out_1
    e = ml.diag(D)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(e, v4results), ml.inf), 5)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(L, V), ml.ml_mtimes(V, D))), 6)
    tol = ml.ml_horzcat(1e-10, 5e-8, 1e-10, 5e-8, 1e-10, 5e-8)
    pass_ = ml.ml_lt(err, tol)
    return pass_
