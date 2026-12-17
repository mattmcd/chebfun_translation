"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_eigs_periodic.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_eigs_periodic(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    L = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = cheboppref()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(pref, 'bvpTol'))
    dom = ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi))
    L = chebop((lambda u: ml.ml_neg(ml.diff(u, 2))), dom)
    L = ml.ml_setfield(L, 'bc', 'periodic')
    k = 7
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, L, k)
    V = _out_0
    D = _out_1
    D = ml.diag(D)
    Dexact = ml.ml_ctranspose(ml.ml_horzcat(0, 1, 1, 4, 4, 9, 9))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(D, Dexact), ml.inf), tol), 1)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_cell_get(V, 1), 'funs', False), 1), 'tech'), trigtech), 2)
    dom = ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi))
    q = 2
    L = chebop((lambda q=q: (lambda x, u: ml.ml_add(ml.ml_neg(ml.diff(u, 2)), ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, q), ml.cos(ml.ml_mtimes(2, x))), u))))(), dom)
    L = ml.ml_setfield(L, 'bc', 'periodic')
    k = 7
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, L, k)
    V = _out_0
    D = _out_1
    D = ml.diag(D)
    Dwolfram = ml.ml_vertcat(ml.ml_neg(1.513956885056520), ml.ml_neg(1.390676501225323), 2.379199880488686, 3.672232706497191, 5.172665133358294, 9.140627737766440, 9.370322483621104)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(D, Dwolfram), ml.inf), tol), 3)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_cell_get(V, 1), 'funs', False), 1), 'tech'), trigtech), 4)
    return pass_
