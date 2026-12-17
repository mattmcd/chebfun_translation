"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_eigs_basic.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_eigs_basic(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    errFuns = ml.ml_empty()
    errVals = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tolVals = 1e-10
    tolFuns = 1e-7
    d = domain(0, ml.pi)
    L = ml.ml_neg(ml.diff(d, 2))
    e = functionalBlock.eval(d)
    L = ml.ml_dispatch('addConstraint', L, chebmatrix(ml.ml_get(e, 0)))
    L = ml.ml_dispatch('addConstraint', L, chebmatrix(ml.ml_get(e, ml.pi)))
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, L, 10, pref)
    V = _out_0
    D = _out_1
    e1 = ml.sqrt(ml.ml_neg(ml.diag(D)))
    errVals = ml.ml_set(errVals, ml.norm(ml.ml_sub(e1, ml.ml_mtimes(1j, ml.ml_transpose(ml.ml_colon(1, 10)))), ml.inf), 1)
    errFuns = ml.ml_set(errFuns, ml.norm(ml.ml_sub(ml.ml_mtimes(L, V), ml.ml_mtimes(V, D))), 1)
    d = ml.ml_horzcat(0, ml.pi)
    N = chebop(d)
    N = ml.ml_setfield(N, 'op', (lambda x, u: ml.ml_neg(ml.diff(u, 2))))
    N = ml.ml_setfield(N, 'lbc', 'dirichlet')
    N = ml.ml_setfield(N, 'rbc', 'dirichlet')
    pref = ml.ml_setfield(pref, 'discretization', 'values')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, N, 10, pref)
    V = _out_0
    D = _out_1
    e2 = ml.sqrt(ml.ml_neg(ml.diag(D)))
    errVals = ml.ml_set(errVals, ml.norm(ml.ml_sub(e2, ml.ml_mtimes(1j, ml.ml_transpose(ml.ml_colon(1, 10)))), ml.inf), 2)
    errFuns = ml.ml_set(errFuns, ml.norm(ml.ml_sub(ml.ml_get(N, V), ml.ml_mtimes(V, D))), 2)
    pass_ = ml.ml_horzcat(ml.ml_lt(errVals, tolVals), ml.ml_lt(errFuns, tolFuns))
    return pass_
