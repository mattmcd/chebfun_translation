"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_vertcat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_vertcat(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    x = chebfun('x', pref)
    f = ml.ml_vertcat(x, 1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isa(f, 'chebmatrix')) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(f, 'blocks')), ml.ml_horzcat(2, 1)))))) and ml.ml_bool(ml.isnumeric(ml.ml_cell_get(ml.ml_getfield(f, 'blocks', False), 2, 1)))), 1)
    f = ml.ml_vertcat(x, x)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isa(f, 'chebmatrix')) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(f, 'blocks')), ml.ml_horzcat(2, 1)))))) and ml.ml_bool(ml.isa(ml.ml_cell_get(ml.ml_getfield(f, 'blocks', False), 2, 1), 'chebfun'))), 2)
    f = ml.ml_vertcat(ml.ml_horzcat(x, 1), ml.ml_horzcat(x, 1))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(f, 'chebmatrix')) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(f, 'blocks')), ml.ml_horzcat(2, 2)))))) and ml.ml_bool(ml.isa(ml.ml_cell_get(ml.ml_getfield(f, 'blocks', False), 2, 1), 'chebfun')))) and ml.ml_bool(ml.isa(ml.ml_cell_get(ml.ml_getfield(f, 'blocks', False), 1, 2), 'chebfun'))), 3)
    f = ml.ml_vertcat(ml.ml_horzcat(x, x), ml.ml_horzcat(x, x))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(f, 'chebmatrix')) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(f, 'blocks')), ml.ml_horzcat(2, 2)))))) and ml.ml_bool(ml.isa(ml.ml_cell_get(ml.ml_getfield(f, 'blocks', False), 2, 1), 'chebfun')))) and ml.ml_bool(ml.isa(ml.ml_cell_get(ml.ml_getfield(f, 'blocks', False), 1, 2), 'chebfun'))), 4)
    f = ml.ml_vertcat(ml.ml_horzcat(x, ml.abs(x)), ml.ml_horzcat(x, x))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(f, 'chebmatrix')) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(f, 'blocks')), ml.ml_horzcat(2, 2)))))) and ml.ml_bool(ml.isa(ml.ml_cell_get(ml.ml_getfield(f, 'blocks', False), 2, 1), 'chebfun')))) and ml.ml_bool(ml.isa(ml.ml_cell_get(ml.ml_getfield(f, 'blocks', False), 1, 2), 'chebfun'))), 4)
    xt = ml.ml_ctranspose(x)
    f = ml.ml_vertcat(xt, xt)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(f, 'chebfun')) and ml.ml_bool(ml.ml_eq(ml.ml_dispatch('numColumns', f), 2))), 5)
    try:
        f = ml.ml_vertcat(x, xt)
        pass_ = ml.ml_set(pass_, ml.false, 6)
    except Exception:
        pass_ = ml.ml_set(pass_, ml.true, 6)
    f = ml.ml_vertcat(x, ml.ml_vertcat(0, 0))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(f, 'chebmatrix')) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(f, 'blocks')), ml.ml_horzcat(3, 1))))), 7)
    return pass_
