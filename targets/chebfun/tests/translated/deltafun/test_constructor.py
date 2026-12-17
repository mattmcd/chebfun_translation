"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    f = bndfun(0)
    deltaTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    proximityTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'proximityTol')
    d = deltafun()
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isempty(d)) and ml.ml_bool(ml.isa(d, 'deltafun'))), 1)
    d = deltafun(fun.constructor(0))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(d, 'deltafun')) and ml.ml_bool(ml.isempty(ml.ml_getfield(d, 'deltaMag'))))) and ml.ml_bool(ml.isempty(ml.ml_getfield(d, 'deltaLoc'))))) and ml.ml_bool(ml.ml_dispatch('iszero', ml.ml_getfield(d, 'funPart')))), 2)
    d = deltafun(fun.constructor((lambda x: ml.sin(x)), ml.struct('domain', ml.ml_horzcat(0, 1))))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(d, 'deltafun')) and ml.ml_bool(ml.isempty(ml.ml_getfield(d, 'deltaMag'))))) and ml.ml_bool(ml.isempty(ml.ml_getfield(d, 'deltaLoc'))))) and ml.ml_bool(ml.ml_not(ml.ml_dispatch('iszero', ml.ml_getfield(d, 'funPart'))))), 3)
    d = deltafun(f, ml.struct('deltaMag', ml.rand(3, 3), 'deltaLoc', ml.rand(1, 3)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(d, 'deltaMag')), ml.ml_horzcat(3, 3)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(d, 'deltaLoc')), ml.ml_horzcat(1, 3))))), 4)
    d = deltafun(f, ml.struct('deltaMag', ml.rand(5, 5), 'deltaLoc', ml.rand(5, 1)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(d, 'deltaMag')), ml.ml_horzcat(5, 5)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(d, 'deltaLoc')), ml.ml_horzcat(1, 5))))), 5)
    deltas = ml.rand(5, 5)
    locs = ml.linspace(ml.ml_neg(0.9), 0.9, 5)
    a = ml.randn()
    b = ml.randn()
    f = fun.constructor((lambda a=a, b=b: (lambda x: ml.ml_mtimes(ml.ml_mtimes(20, a), ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, b), x)))))(), ml.struct('domain', ml.ml_horzcat(ml.ml_neg(1), 1)))
    d = deltafun(f, ml.struct('deltaMag', deltas, 'deltaLoc', locs))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_dispatch('iszero', ml.ml_sub(f, ml.ml_getfield(d, 'funPart')))) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_getfield(d, 'deltaMag'), deltas), ml.inf), 0)))) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(ml.ml_getfield(d, 'deltaLoc', False), ml.ML_COLON), ml.ml_get(locs, ml.ML_COLON))), 0))), 6)
    d = deltafun(f, ml.struct('deltaMag', deltas, 'deltaLoc', locs), pref)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_dispatch('iszero', ml.ml_sub(f, ml.ml_getfield(d, 'funPart')))) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_getfield(d, 'deltaMag'), deltas), ml.inf), 0)))) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(ml.ml_getfield(d, 'deltaLoc', False), ml.ML_COLON), ml.ml_get(locs, ml.ML_COLON))), 0))), 7)
    data = ml.ml_setfield(data, 'deltaMag', ml.ml_horzcat(ml.ml_neg(1), ml.ml_mrdivide(deltaTol, 2), 1, ml.ml_mrdivide(deltaTol, 2)))
    data = ml.ml_setfield(data, 'deltaLoc', ml.ml_horzcat(ml.ml_neg(1), 0, 0.5, 1))
    d = deltafun(f, data)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_getfield(d, 'deltaMag'), ml.ml_horzcat(ml.ml_neg(1), 1)), ml.inf), 0)) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_getfield(d, 'deltaLoc'), ml.ml_horzcat(ml.ml_neg(1), 0.5)), ml.inf), 0))), 8)
    return pass_
