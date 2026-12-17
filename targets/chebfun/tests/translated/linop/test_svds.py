"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_svds.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_svds(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = cheboppref()
    tol = ml.ml_mtimes(1e1, ml.ml_getfield(pref, 'bvpTol'))
    dom = ml.ml_horzcat(0, ml.pi)
    D = operatorBlock.diff(dom)
    x = chebfun('x', dom)
    c = ml.ml_power(x, 2)
    C = operatorBlock.mult(c)
    z = functionalBlock.zero(dom)
    E = functionalBlock.eval(dom)
    El = ml.ml_get(E, ml.ml_get(dom, 1))
    Er = ml.ml_get(E, ml.ml_get(dom, ml.ml_end(dom, 0, 1)))
    s_true = ml.ml_ctranspose(ml.ml_colon(5, 0, ml.ml_neg(1)))
    L = linop(D)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svds, L, 6, 'bvp', pref)
    U = _out_0
    S = _out_1
    V = _out_2
    s = ml.diag(S)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(s, s_true), ml.inf), ml.ml_mtimes(ml.max(s), tol)), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(L, V), ml.ml_mtimes(U, S))), ml.ml_mtimes(ml.max(s), tol)), 2)
    s_true = ml.ml_power(ml.ml_ctranspose(ml.ml_colon(6, 1, ml.ml_neg(1))), 2)
    L = linop(ml.ml_mpower(D, 2))
    L = ml.ml_dispatch('addbc', L, El, 0)
    L = ml.ml_dispatch('addbc', L, Er, 0)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svds, L, 6, 'bvp', pref)
    U = _out_0
    S = _out_1
    V = _out_2
    s = ml.diag(S)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(s, s_true), ml.inf), ml.ml_mtimes(ml.max(s), tol)), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(L, V), ml.ml_mtimes(U, S))), ml.ml_mtimes(ml.max(s), tol)), 4)
    return pass_
