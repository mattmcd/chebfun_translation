"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_constructor_basic_periodic.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor_basic_periodic(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    FF = ml.ml_cell(((lambda x: ml.exp(ml.sin(ml.ml_mtimes(ml.pi, x)))), (lambda x: ml.exp(ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x))))), (lambda x: ml.exp(ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)), ml.ml_neg(ml.ml_power(ml.cos(ml.ml_mtimes(ml.pi, x)), 2)))))))
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(FF))):
        k = 0
        F = ml.ml_cell_get(FF, j)
        f = chebfun(F, ml.ml_horzcat(ml.ml_neg(1), 1), pref, 'periodic')
        g = chebfun(F, ml.ml_horzcat(ml.ml_neg(1), 1), pref, 'trig')
        xx = ml.linspace(ml.ml_neg(1), 1)
        err = ml.norm(ml.ml_sub(ml.feval(f, xx), ml.ml_get(F, xx)), ml.inf)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', f)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(f, g)), ml.ml_getfield(pref, 'chebfuneps')))), j, ml.ml_add(k, 1))
        pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(50, ml.ml_getfield(pref, 'chebfuneps'))), j, ml.ml_add(k, 2))
        k = ml.ml_add(k, 2)
        f = chebfun(F, pref, 'periodic')
        xx = ml.linspace(ml.ml_neg(1), 1)
        err = ml.norm(ml.ml_sub(ml.feval(f, xx), ml.ml_get(F, xx)), ml.inf)
        pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', f))), j, ml.ml_add(k, 1))
        pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(500, ml.ml_getfield(pref, 'chebfuneps'))), j, ml.ml_add(k, 2))
        k = ml.ml_add(k, 2)
        f = chebfun(F, ml.ml_horzcat(ml.ml_neg(100), 100), pref, 'periodic')
        g = chebfun(F, ml.ml_horzcat(ml.ml_neg(100), 100), pref, 'trig')
        xx = ml.linspace(ml.ml_neg(100), 100)
        err = ml.norm(ml.ml_sub(ml.feval(f, xx), ml.ml_get(F, xx)), ml.inf)
        pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(1e3, ml.eps), ml.ml_dispatch('vscale', f))), j, ml.ml_add(k, 1))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('hscale', f)), ml.ml_getfield(pref, 'chebfuneps')))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(f, g)), ml.ml_mtimes(100, ml.ml_getfield(pref, 'chebfuneps'))))), j, ml.ml_add(k, 2))
        k = ml.ml_add(k, 2)
    return pass_
