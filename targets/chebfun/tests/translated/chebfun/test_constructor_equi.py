"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_constructor_equi.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor_equi(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(6178)
    xx = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    f = (lambda x: ml.cos(x))
    x = ml.linspace(ml.ml_neg(1), 1, 10)
    v = ml.ml_get(f, x)
    g = chebfun(v, 'equi')
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(ml.size(g), ml.ml_horzcat(ml.Inf, 10))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, xx, ml.ML_COLON), ml.repmat(v, 100, 1))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)))), 1)
    g = chebfun(ml.ml_ctranspose(ml.ml_get(v, ml.ml_colon(1, 3))), 'equi')
    pass_ = ml.ml_set(pass_, ml.isequal(ml.size(g), ml.ml_horzcat(ml.Inf, 1)), 2)
    g = chebfun(ml.ml_ctranspose(ml.ml_get(v, ml.ml_colon(1, 2))), 'equi')
    pass_ = ml.ml_set(pass_, ml.isequal(ml.size(g), ml.ml_horzcat(ml.Inf, 1)), 3)
    g = chebfun(ml.repmat(ml.ml_ctranspose(v), 1, 10), 'equi')
    pass_ = ml.ml_set(pass_, ml.isequal(ml.size(g), ml.ml_horzcat(ml.Inf, 10)), 4)
    g = chebfun(ml.repmat(ml.ml_ctranspose(v), 1, 11), 'equi')
    pass_ = ml.ml_set(pass_, ml.isequal(ml.size(g), ml.ml_horzcat(ml.Inf, 11)), 5)
    g = chebfun(ml.ml_ctranspose(ml.ml_horzcat(ml.ml_neg(1), 0, 1)), 'equi')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, chebfun('x'))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 6)
    g = chebfun(ml.ml_ctranspose(ml.ml_horzcat(ml.ml_neg(3), ml.ml_neg(1), 1, 3)), 'equi')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, chebfun('3*x'))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 7)
    g = chebfun(ml.ml_ctranspose(ml.ml_horzcat(ml.ml_neg(1e5), 1e5)), 'equi')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, chebfun('1e5*x'))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 8)
    g = chebfun(ml.ml_ctranspose(ml.ml_horzcat(0, 1, 0)), 'equi')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, chebfun('1 - x.^2'))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 9)
    u = ml.ml_get(xx, ml.ml_end(xx, 0, 1))
    g = chebfun(u, 'equi')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, u)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), 10)
    try:
        g = chebfun('exp(x)', 'equi')
        pass_ = ml.ml_set(pass_, ml.false, 11)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:parseInputs:equi'), 11)
    return pass_
