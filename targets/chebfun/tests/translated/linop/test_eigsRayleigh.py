"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_eigsRayleigh.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_eigsRayleigh(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    prefs = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = cheboppref()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(pref, 'bvpTol'))
    dom = ml.ml_horzcat(ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), ml.ml_mrdivide(ml.pi, 2))
    D2 = operatorBlock.diff(dom, 2)
    E = functionalBlock.eval(dom)
    El = ml.ml_get(E, ml.ml_get(dom, 1))
    Er = ml.ml_get(E, ml.ml_get(dom, ml.ml_end(dom, 0, 1)))
    L = linop(D2)
    L = ml.ml_dispatch('addbc', L, El, 0)
    L = ml.ml_dispatch('addbc', L, Er, 0)
    e_true = ml.flipud(ml.ml_neg(ml.ml_power(ml.ml_transpose(ml.ml_colon(1, 6)), 2)))
    prefs = cheboppref()
    prefs = ml.ml_setfield(prefs, 'discretization', chebcolloc2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, L, 6, prefs, 'rayleigh')
    v = _out_0
    d = _out_1
    e = ml.diag(d)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(e, e_true), ml.inf), 1)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(L, v), ml.ml_mtimes(v, d))), 2)
    prefs = ml.ml_setfield(prefs, 'discretization', ultraS)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, L, 6, 0, prefs, 'rayleigh')
    V = _out_0
    D = _out_1
    e = ml.diag(D)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(e, e_true), ml.inf), 3)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(L, V), ml.ml_mtimes(V, D))), 4)
    prefs = ml.ml_setfield(prefs, 'discretization', chebcolloc1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, L, 6, prefs, 'rayleigh')
    V = _out_0
    D = _out_1
    e = ml.diag(D)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(e, e_true), ml.inf), 5)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(L, V), ml.ml_mtimes(V, D))), 6)
    pass_ = ml.ml_lt(err, tol)
    return pass_
