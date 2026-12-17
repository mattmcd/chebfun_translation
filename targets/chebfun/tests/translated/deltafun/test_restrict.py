"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/deltafun/test_restrict.m via matlab-backends (NumPy)."""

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

def test_restrict(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    d = deltafun()
    pass_ = ml.ml_set(pass_, ml.isempty(ml.ml_dispatch('restrict', d, ml.ml_horzcat(ml.ml_neg(0.5), 0.5))), 1)
    f = bndfun(ml.sin)
    d = deltafun(f, ml.struct('deltaMag', 1, 'deltaLoc', 0))
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isa(ml.ml_dispatch('restrict', d, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5))), 'deltafun')), 2)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.isa(ml.ml_dispatch('restrict', d, ml.ml_horzcat(0.5, 1)), 'deltafun')), 3)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('anyDelta', ml.ml_dispatch('restrict', d, ml.ml_horzcat(ml.ml_neg(0.5), 0.5))), 4)
    f = fun.constructor((lambda x: ml.exp(x)), ml.struct('domain', ml.ml_horzcat(ml.ml_neg(1), 1)))
    d = deltafun(f, ml.struct('deltaMag', ml.ml_horzcat(1, 1, 1, 1), 'deltaLoc', ml.ml_horzcat(ml.ml_neg(0.5), ml.ml_neg(0.25), 0, 1)))
    A = ml.ml_dispatch('restrict', d, ml.ml_horzcat(ml.ml_neg(1), 0, 0.5, 1))
    d1 = ml.ml_cell_get(A, 1)
    d2 = ml.ml_cell_get(A, 2)
    d3 = ml.ml_cell_get(A, 3)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(d1, 'deltaLoc'), ml.ml_horzcat(ml.ml_neg(0.5), ml.ml_neg(0.25), 0))), 5)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(ml.ml_getfield(d2, 'funPart'), 'domain'), ml.ml_horzcat(0, 0.5))), 6)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(d3, 'deltaMag'), 1)), 7)
    f = fun.constructor((lambda x: ml.exp(x)), ml.struct('domain', ml.ml_horzcat(ml.ml_neg(1), 1)))
    data = ml.ml_setfield(data, 'deltaMag', ml.ml_horzcat(1, 1, 1, 1, 1, 1, 1))
    data = ml.ml_setfield(data, 'deltaLoc', ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), ml.ml_neg(0.25), 0, 0.25, 0.5, 1))
    d = deltafun(f, data)
    A = ml.ml_dispatch('restrict', d, ml.ml_horzcat(ml.ml_neg(1), 0, 0.5, 1))
    d1 = ml.ml_cell_get(A, 1)
    d2 = ml.ml_cell_get(A, 2)
    d3 = ml.ml_cell_get(A, 3)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(d1, 'deltaLoc'), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), ml.ml_neg(0.25), 0)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(d1, 'deltaMag'), ml.ml_horzcat(1, 1, 1, 0.5))))), 8)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(d2, 'deltaLoc'), ml.ml_horzcat(0, 0.25, 0.5)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(d2, 'deltaMag'), ml.ml_horzcat(0.5, 1, 0.5))))), 9)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(d3, 'deltaLoc'), ml.ml_horzcat(0.5, 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(d3, 'deltaMag'), ml.ml_horzcat(0.5, 1))))), 10)
    return pass_
