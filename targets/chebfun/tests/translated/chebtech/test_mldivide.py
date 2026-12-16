"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_mldivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mldivide(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make((lambda x: ml.sin(x)), ml.ml_empty(), pref)
        x = ml.ml_mldivide(f, f)
        err = ml.ml_sub(f, ml.ml_mtimes(x, f))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(x, 1)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 1)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_get(ml.ml_getfield(err, 'coeffs', False), ml.ML_COLON))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), n, 2)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), ml.ml_empty(), pref)
        g = testclass.make((lambda x: ml.sin(ml.ml_add(x, ml.ml_mrdivide(ml.pi, 4)))), ml.ml_empty(), pref)
        tol_f = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))
        tol_g = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))
        x = ml.ml_mldivide(f, g)
        err = ml.ml_sub(g, ml.ml_mtimes(f, x))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_sub(x, ml.ml_vertcat(ml.ml_mrdivide(1, ml.sqrt(2)), ml.ml_mrdivide(1, ml.sqrt(2)))))), ml.max(tol_f, tol_g)), n, 3)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_get(ml.ml_getfield(err, 'coeffs', False), ml.ML_COLON))), ml.max(tol_f, tol_g)), n, 4)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.ones(ml.size(x)), x, ml.ml_power(x, 2), ml.ml_power(x, 3))), ml.ml_empty(), pref)
        g = testclass.make((lambda x: ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_power(x, 4), ml.ml_power(x, 3)), x), 1)), ml.ml_empty(), pref)
        tol_f = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))
        tol_g = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))
        x = ml.ml_mldivide(f, g)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_sub(x, ml.ml_vertcat(ml.ml_mrdivide(32, 35), 1, ml.ml_mrdivide(6, 7), 1)))), ml.ml_mtimes(1e1, ml.max(tol_f, tol_g))), n, 5)
        try:
            f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_empty(), pref)
            ml.ml_mldivide(f, 2)
            pass_ = ml.ml_set(pass_, 0, n, 6)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBTECH:mldivide:chebtechMldivideUnknown'), n, 6)
    return pass_
