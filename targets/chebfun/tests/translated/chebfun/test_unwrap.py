"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_unwrap.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_unwrap(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.unwrap(chebfun())), 1)
    f = chebfun((lambda x: ml.exp(x)), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    pass_ = ml.ml_set(pass_, ml.isequal(f, ml.unwrap(f)), 2)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'extrapolate', 1)
    pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
    f = chebfun(mysawtooth, ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi), ml.ml_mtimes(4, ml.pi), ml.ml_mtimes(6, ml.pi), ml.ml_mtimes(8, ml.pi)), pref)
    uf = ml.unwrap(f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(uf, x), ml.ml_sub(x, ml.pi)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', uf)), ml.eps)), 3)
    g = ml.ml_mtimes(10, f)
    ug = ml.unwrap(g, ml.ml_mtimes(10, ml.pi))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(ug, x), ml.ml_mtimes(10, ml.ml_sub(x, ml.pi))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ug)), ml.eps)), 4)
    try:
        f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), ml.ml_horzcat(ml.ml_neg(1), 0, 1))
        g = ml.unwrap(f)
        pass_ = ml.ml_set(pass_, ml.false, 5)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:unwrap:array'), 5)
    return pass_

def mysawtooth(x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    y = ml.ml_sub(ml.mod(x, ml.ml_mtimes(2, ml.pi)), ml.pi)
    return y
