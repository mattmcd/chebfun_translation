"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_eig.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
cheb = LazySymbol('chebfun_nd.cheb', 'cheb')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_eig(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = cheb.gallery2('challenge')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, f)
    V = _out_0
    D = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(f, V), ml.ml_mtimes(V, D))), tol), 1)
    f = chebfun2(ml.ml_anon((lambda x, y, z: ml.ml_add(x, y)), '@(x,y,z)x+y'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(2), 2))
    try:
        d = ml.eig(f)
        pass_ = ml.ml_set_cow(pass_, ml.false, 2)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN2:eig:domainerr'), 2)
    return pass_
