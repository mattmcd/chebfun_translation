"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_iszero.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_iszero(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make(0, ml.ml_empty(), pref)
        f = ml.ml_setfield(f, 'coeffs', ml.ml_vertcat(ml.ml_horzcat(0, 1, 0), ml.ml_horzcat(0, 0, ml.NaN)))
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_dispatch('iszero', f), ml.ml_horzcat(1, 0, 0))), n, 1)
        f = ml.ml_setfield(f, 'coeffs', ml.ml_horzcat(0, ml.NaN, 1))
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_dispatch('iszero', f), ml.ml_horzcat(1, 0, 0))), n, 2)
        f = ml.ml_setfield(f, 'coeffs', ml.ml_ctranspose(ml.ml_horzcat(0, ml.NaN, 1)))
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_dispatch('iszero', f), 0)), n, 3)
        f = ml.ml_setfield(f, 'coeffs', ml.zeros(3, 1))
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_dispatch('iszero', f), 1)), n, 4)
        f = ml.ml_setfield(f, 'coeffs', ml.NaN)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_dispatch('iszero', f), 0)), n, 5)
    return pass_
