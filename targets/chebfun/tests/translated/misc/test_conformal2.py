"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_conformal2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_conformal2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.lastwarn)
    lastmsg = _out_0
    lastid = _out_1
    ml.lastwarn('')
    z = chebfun('exp(1i*pi*z)', 'trig')
    C1 = ml.ml_times(z, ml.abs(ml.ml_add(1, ml.ml_mtimes(0.1, ml.ml_mpower(z, 4)))))
    C2 = ml.ml_times(ml.ml_mtimes(0.5, z), ml.abs(ml.ml_add(1, ml.ml_mtimes(0.2, ml.ml_mpower(z, 3)))))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, conformal2, C1, C2)
    f = _out_0
    finv = _out_1
    rho = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(rho, 0.539197)), 1e-3)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(finv, ml.ml_get(f, ml.ml_add(1, 0.1j))), ml.ml_add(1, 0.1j))), 1e-3))), 1)
    return pass_
