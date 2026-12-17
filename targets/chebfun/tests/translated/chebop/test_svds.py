"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_svds.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_svds(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = ml.ml_mtimes(1e1, ml.ml_getfield(pref, 'bvpTol'))
    d = ml.ml_horzcat(0, ml.pi)
    N = chebop(d)
    N = ml.ml_setfield(N, 'op', (lambda x, u: ml.diff(u)))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svds, N, 10)
    U = _out_0
    S = _out_1
    V = _out_2
    s = ml.diag(S)
    s_true = ml.ml_ctranspose(ml.ml_colon(9, 0, ml.ml_neg(1)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(s, s_true), ml.inf), ml.ml_mtimes(tol, ml.max(s))), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(N, V), ml.ml_mtimes(U, S))), ml.ml_mtimes(tol, ml.max(s))), 2)
    return pass_
