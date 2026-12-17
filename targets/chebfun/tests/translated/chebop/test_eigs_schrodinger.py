"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_eigs_schrodinger.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_eigs_schrodinger(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    x = chebfun((lambda x: x))
    V = ml.ml_mtimes(1.5, ml.ml_lt(ml.abs(ml.ml_sub(x, 0.05)), 0.25))
    L = chebop((lambda V=V: (lambda x, u: ml.ml_add(ml.ml_mtimes(ml.ml_neg(0.007), ml.diff(u, 2)), ml.ml_times(V, u))))(), ml.ml_horzcat(ml.ml_neg(1), 1), 0)
    e = ml.eigs(L, 12, pref)
    V4 = ml.ml_vertcat(0.091480998228413, 0.116757122005510, 0.363909308597386, 0.463167687390724, 0.808941736699187, 1.021145960786674, 1.390812031498242, 1.652575851343383, 1.871230031210140, 2.174488704534987, 2.533176594994942, 2.924094539795185)
    err = ml.norm(ml.ml_sub(V4, e), ml.inf)
    pass_ = ml.ml_lt(err, 1e-10)
    return pass_
