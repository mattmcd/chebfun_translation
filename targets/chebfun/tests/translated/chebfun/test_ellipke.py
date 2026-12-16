"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_ellipke.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ellipke(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    m = chebfun('m', ml.ml_horzcat(0, 0.99), pref)
    K1 = ml.ml_dispatch('ellipke', m)
    K2 = chebfun((lambda m: ml.ml_dispatch('ellipke', m)), ml.ml_horzcat(0, 0.99), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(K1, K2)), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', K1))), 1)
    f = chebfun((lambda x: ml.ml_add(0.05, ml.abs(ml.ml_mtimes(0.9, ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x))))))), ml.ml_colon(ml.ml_neg(1), 1, 0.5))
    K1 = ml.ml_dispatch('ellipke', f)
    F = (lambda m: ml.ml_dispatch('ellipke', ml.ml_add(0.05, ml.abs(ml.ml_mtimes(0.9, ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, m)), ml.cos(ml.ml_mtimes(ml.pi, m))))))))
    K2 = chebfun((lambda F=F: (lambda x: ml.ml_get(F, x)))(), ml.ml_colon(ml.ml_neg(1), 1, 0.5), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(K1, K2)), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.eps), ml.ml_dispatch('vscale', K1))), 2)
    m = chebfun('m', ml.ml_horzcat(0, 0.99), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'ellipke', m)
    K1 = _out_0
    E1 = _out_1
    E2 = chebfun((lambda m: myellipke(m)), ml.ml_horzcat(0, 0.99), pref)
    err = ml.ml_dispatch('normest', ml.ml_sub(E1, E2))
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', E1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    f = chebfun((lambda x: ml.ml_add(0.05, ml.abs(ml.ml_mtimes(0.9, ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x))))))), ml.ml_colon(ml.ml_neg(1), 1, 0.5))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'ellipke', f)
    K1 = _out_0
    E1 = _out_1
    F = (lambda m: myellipke(ml.ml_add(0.05, ml.abs(ml.ml_mtimes(0.9, ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, m)), ml.cos(ml.ml_mtimes(ml.pi, m))))))))
    E2 = chebfun((lambda F=F: (lambda x: ml.ml_get(F, x)))(), ml.ml_colon(ml.ml_neg(1), 1, 0.5), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(E1, E2)), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.eps), ml.ml_dispatch('vscale', E1))), 4)
    return pass_

def myellipke(m: Any = _UNSET) -> Any:
    E = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'ellipke', m)
    ignored = _out_0
    E = _out_1
    return E
