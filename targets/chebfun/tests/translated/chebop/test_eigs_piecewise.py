"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_eigs_piecewise.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_eigs_piecewise(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    x = chebfun('x')
    ep = 0.25
    F = ml.ml_mrdivide(ml.ml_lt(ml.abs(x), ep), ml.ml_mtimes(2, ep))
    L = chebop((lambda x, u: ml.diff(u, 2)), ml.ml_horzcat(ml.ml_neg(1), 1), 0, 0)
    M = chebop((lambda F=F: (lambda x, u: ml.ml_times(ml.ml_get(F, x), u)))())
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    ec2 = ml.eigs(L, M, pref)
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc1)
    ec1 = ml.eigs(L, M, pref)
    pref = ml.ml_setfield(pref, 'discretization', ultraS)
    eus = ml.eigs(L, M, pref)
    refSoln = ml.ml_mtimes(1.0e+02, ml.ml_vertcat(ml.ml_neg(4.987961490158024), ml.ml_neg(3.211336584876317), ml.ml_neg(1.829388534636815), ml.ml_neg(0.841876384196023), ml.ml_neg(0.247291299790162), ml.ml_neg(0.023950791540263)))
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(pref, 'bvpTol'))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ec2, refSoln), ml.inf), 1)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ec1, refSoln), ml.inf), 2)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(eus, refSoln), ml.inf), 3)
    pass_ = ml.ml_lt(err, tol)
    return pass_
