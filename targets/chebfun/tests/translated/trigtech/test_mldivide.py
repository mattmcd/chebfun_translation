"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_mldivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mldivide(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    f = testclass.make((lambda x: ml.cos(ml.sin(ml.ml_mtimes(ml.pi, x)))), ml.ml_empty(), pref)
    x = ml.ml_mldivide(f, f)
    err = ml.ml_sub(f, ml.ml_mtimes(x, f))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(x, 1)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_get(ml.ml_getfield(err, 'coeffs', False), ml.ML_COLON))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 2)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)))), ml.ml_empty(), pref)
    g = testclass.make((lambda x: ml.sin(ml.ml_add(ml.ml_mtimes(ml.pi, x), ml.ml_mrdivide(ml.pi, 4)))), ml.ml_empty(), pref)
    tol_f = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))
    tol_g = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))
    x = ml.ml_mldivide(f, g)
    err = ml.ml_sub(g, ml.ml_mtimes(f, x))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_sub(x, ml.ml_vertcat(ml.ml_mrdivide(1, ml.sqrt(2)), ml.ml_mrdivide(1, ml.sqrt(2)))))), ml.max(tol_f, tol_g)), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_get(ml.ml_getfield(err, 'values', False), ml.ML_COLON))), ml.max(tol_f, tol_g)), 4)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.ones(ml.size(x)), ml.cos(ml.ml_mtimes(ml.pi, x)), ml.sin(ml.ml_mtimes(ml.pi, x)))), ml.ml_empty(), pref)
    g = testclass.make((lambda x: ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_empty(), pref)
    tol_f = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))
    tol_g = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))
    x = ml.ml_mldivide(f, g)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_sub(x, ml.ml_vertcat(0, 1, 0)))), ml.max(tol_f, tol_g)), 5)
    try:
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x)))), ml.ml_empty(), pref)
        ml.ml_mldivide(f, 2)
        pass_ = ml.ml_set(pass_, 0, 6)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TRIGTECH:mldivide:trigtechMldivideUnknown'), 6)
    return pass_
