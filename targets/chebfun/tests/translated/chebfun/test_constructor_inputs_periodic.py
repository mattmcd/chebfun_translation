"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_constructor_inputs_periodic.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor_inputs_periodic(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(6178)
    xx = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    seedRNG(6178)
    xx = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    try:
        f = chebfun((lambda x: ml.ml_mpower(ml.cos(ml.ml_mtimes(ml.pi, x)), 2)), pref, 'periodic', 'vectorize')
        pass_ = ml.ml_set(pass_, ml.true, 1)
    except Exception:
        pass_ = ml.ml_set(pass_, ml.false, 1)
    try:
        f = chebfun((lambda x: ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), 'periodic')
        pass_ = ml.ml_set(pass_, ml.false, 2)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:parseInputs:periodic'), 2)
    f = chebfun((lambda x: ml.exp(ml.sin(ml.ml_mtimes(ml.pi, x)))), 'periodic', 10)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(f, 'funs')), 1)) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 1), 10))), 3)
    f = chebfun(ml.rand(10, 3), 'periodic', 'equi')
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(f, 'funs')), 1)) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 1), 10))), 4)
    f = chebfun(ml.ml_vertcat(0.5, 0, 0.5), 'periodic', 'coeffs')
    pass_ = ml.ml_set(pass_, ml.isequal(ml.ml_getfield(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 'onefun'), 'coeffs'), ml.ml_vertcat(0.5, 0, 0.5)), 5)
    f = chebfun('1', 'periodic')
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.feval(f, ml.linspace(ml.ml_neg(1), 1, 10)), 1)), 6)
    f = chebfun((lambda x: ml.ml_add(1, ml.sin(ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x)))))), 'periodic', 'trunc', 11)
    c = ml.get(f, 'coeffs')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(1, ml.ml_get(c, 6))), ml.eps), 7)
    f = ml.ml_ctranspose(chebfun((lambda x: ml.cos(ml.ml_mtimes(ml.pi, x))), 'trig'))
    g = chebfun(f)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(g, 'isTransposed'), 0), 8)
    return pass_
