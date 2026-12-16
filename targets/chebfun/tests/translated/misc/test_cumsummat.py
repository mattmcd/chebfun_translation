"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_cumsummat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
cumsummat = LazySymbol('chebfun_target.translated.cumsummat', 'cumsummat')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cumsummat(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = 1e-10
    c1 = chebcolloc1()
    c2 = chebcolloc2()
    N = 5
    Da = cumsummat(N)
    Db = c2.cumsummat(N)
    err = ml.norm(ml.ml_sub(Da, Db))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    N = 5
    Da = cumsummat(N, ml.ml_horzcat(ml.ml_neg(2), 2))
    Db = ml.ml_mtimes(c2.cumsummat(N), 2)
    err = ml.norm(ml.ml_sub(Da, Db))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    N = 5
    Da = cumsummat(N, ml.ml_horzcat(ml.ml_neg(2), 2), c2)
    Db = ml.ml_mtimes(c2.cumsummat(N), 2)
    err = ml.norm(ml.ml_sub(Da, Db))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    N = 5
    Da = cumsummat(N, chebcolloc1)
    Db = c1.cumsummat(N)
    err = ml.norm(ml.ml_sub(Da, Db))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 4)
    N = 5
    Da = cumsummat(N, ml.ml_horzcat(ml.ml_neg(0.5), 0.5), 'chebcolloc1')
    Db = ml.ml_mrdivide(c1.cumsummat(N), 2)
    err = ml.norm(ml.ml_sub(Da, Db))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 5)
    p = cheboppref()
    cheboppref.setDefaults('discretization', chebcolloc2)
    try:
        N = 5
        Da = cumsummat(N)
        Db = c2.cumsummat(N)
        err = ml.norm(ml.ml_sub(Da, Db))
        pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 6)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        ml.ml_get(ml.ml_getfield(chebopref, 'setDefaults', False), p)
        ml.rethrow(ME)
    cheboppref.setDefaults(p)
    return pass_
