"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_feval2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
quasimatrix = LazySymbol('chebfun_target.translated.quasimatrix', 'quasimatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_feval2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    op = (lambda x, u: ml.ml_add(ml.diff(u, 2), ml.ml_times(x, u)))
    bc = (lambda x, u: ml.ml_vertcat(ml.ml_get(u, ml.ml_neg(1)), ml.ml_get(u, 1)))
    A = chebop(op, ml.ml_horzcat(ml.ml_neg(1), 1), bc)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, A)
    ev = _out_0
    ew = _out_1
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda A=A, ev=ev: (lambda : ml.ml_mtimes(A, chebfun(ev))))()), 1)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda A=A, ev=ev: (lambda : ml.ml_mtimes(A, quasimatrix(ev))))()), 2)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda A=A, ev=ev: (lambda : ml.ml_mtimes(A, ev)))()), 3)
    return pass_

def doesNotCrash(fn: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    try:
        fn()
        pass_ = ml.true
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.false
    return pass_
