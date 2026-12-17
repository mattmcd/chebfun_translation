"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_eigs_drum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_eigs_drum(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    A = ml.ml_empty()
    B = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    r = chebfun('r', ml.ml_horzcat(0, 1))
    A = chebop(0, 1)
    A = ml.ml_setfield(A, 'op', (lambda r, u: ml.ml_add(ml.ml_times(r, ml.diff(u, 2)), ml.diff(u))))
    A = ml.ml_setfield(A, 'lbc', 'neumann')
    A = ml.ml_setfield(A, 'rbc', 'dirichlet')
    B = chebop(0, 1)
    B = ml.ml_setfield(B, 'op', (lambda r, u: ml.ml_times(r, u)))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, A, B, pref)
    V = _out_0
    D = _out_1
    omega = ml.sort(ml.sqrt(ml.ml_neg(ml.diag(D))))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(omega, ml.roots(ml.besselj(0, chebfun('r', ml.ml_horzcat(0, 20)))))), 1)
    err = ml.ml_set(err, 0, 2)
    for vCounter in ml.ml_iter(ml.ml_colon(1, ml.size(V, 2))):
        err = ml.ml_set(err, ml.ml_add(ml.ml_get(err, 2), ml.ml_power(ml.norm(ml.ml_sub(ml.ml_get(A, ml.ml_get(V, ml.ML_COLON, vCounter)), ml.ml_mtimes(ml.ml_get(B, ml.ml_get(V, ml.ML_COLON, vCounter)), ml.ml_get(D, vCounter, vCounter)))), 2)), 2)
    err = ml.ml_set(err, ml.sqrt(ml.ml_get(err, 2)), 2)
    tol = ml.ml_horzcat(1e-9, 1e-6)
    pass_ = ml.ml_lt(err, tol)
    return pass_
