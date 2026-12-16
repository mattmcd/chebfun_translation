"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_conformal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_conformal(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.lastwarn)
    lastmsg = _out_0
    lastid = _out_1
    ml.lastwarn('')
    circle = chebfun('exp(pi*1i*x)', 'trig')
    C = ml.ml_add(ml.real(circle), ml.ml_mtimes(.8j, ml.imag(circle)))
    ctr = ml.ml_add(0.1, .1j)
    _out_0, _out_1 = ml.ml_call_nargout(2, conformal, C, ctr)
    f = _out_0
    finv = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, conformal, C, ctr, 'poly')
    f2 = _out_0
    f2inv = _out_1
    z = ml.ml_sub(0.2, .1j)
    err = ml.abs(ml.ml_sub(ml.ml_get(f, z), ml.ml_get(f2, z)))
    errinv = ml.abs(ml.ml_sub(ml.ml_get(finv, z), ml.ml_get(f2inv, z)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(err, 1e-4)) and ml.ml_bool(ml.ml_lt(errinv, 1e-4))), 1)
    C = chebfun('exp(pi*1i*t)*(1+.2*cos(6*pi*t))', 'trig')
    _out_0, _out_1 = ml.ml_call_nargout(2, conformal, C)
    f = _out_0
    finv = _out_1
    Z = ml.ml_mtimes(0.5, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), ml.ml_ctranspose(ml.ml_colon(1, 100))), 100)))
    err = ml.norm(ml.ml_sub(Z, ml.ml_get(finv, ml.ml_get(f, Z))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, 1e-4), 2)
    ff = (lambda z: ml.ml_mrdivide(ml.atanh(ml.ml_mtimes(2, z)), 1.2))
    ffinv = (lambda w: ml.ml_mrdivide(ml.tanh(ml.ml_mtimes(1.2, w)), 2))
    C = ml.ml_get(ffinv, circle)
    _out_0, _out_1 = ml.ml_call_nargout(2, conformal, C)
    f = _out_0
    finv = _out_1
    z = ml.ml_neg(.1j)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, z), ml.ml_get(ff, z))), 1e-4), 3)
    w = 0.2
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(finv, w), ml.ml_get(ffinv, w))), 1e-4), 4)
    return pass_
