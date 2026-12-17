"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/adchebfun/test_seed.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_seed(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    dom = ml.ml_horzcat(ml.ml_neg(2), 4)
    x = chebfun((lambda x: x), dom)
    u = adchebfun(x)
    tol = 1e-15
    u = ml.ml_dispatch('seed', u, 1, 1)
    uJac = ml.ml_getfield(u, 'jacobian')
    err = ml.norm(ml.ml_sub(ml.feval(ml.ml_dispatch('toFunction', uJac), x), x))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    u = ml.ml_dispatch('seed', u, 1, 0)
    uJac = ml.ml_getfield(u, 'jacobian')
    err = ml.norm(ml.ml_sub(uJac, 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    u = ml.ml_dispatch('seed', u, 2, 3)
    uJac = ml.ml_getfield(u, 'jacobian')
    err = ml.ml_add(ml.ml_add(ml.norm(ml.ml_sub(ml.feval(ml.ml_dispatch('toFunction', ml.ml_cell_get(uJac, 2)), x), x)), ml.norm(ml.feval(ml.ml_dispatch('toFunction', ml.ml_cell_get(uJac, 1)), x))), ml.norm(ml.feval(ml.ml_dispatch('toFunction', ml.ml_cell_get(uJac, 3)), x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    boolVec = ml.ml_horzcat(ml.true, ml.false, ml.false, ml.true)
    u = ml.ml_dispatch('seed', u, 3, boolVec)
    uJac = ml.ml_getfield(u, 'jacobian')
    err = ml.ml_add(ml.ml_add(ml.ml_add(ml.norm(ml.feval(ml.ml_dispatch('toFunction', ml.ml_cell_get(uJac, 1)), x)), ml.norm(ml.ml_cell_get(uJac, 2))), ml.norm(ml.ml_sub(ml.ml_cell_get(uJac, 3), 1))), ml.norm(ml.feval(ml.ml_dispatch('toFunction', ml.ml_cell_get(uJac, 4)), x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 4)
    u = ml.ml_dispatch('seed', u, 3, ml.ml_not(boolVec))
    uJac = ml.ml_getfield(u, 'jacobian')
    err = ml.ml_add(ml.ml_add(ml.ml_add(ml.norm(ml.ml_cell_get(uJac, 1)), ml.norm(ml.feval(ml.ml_dispatch('toFunction', ml.ml_cell_get(uJac, 2)), x))), ml.norm(ml.ml_sub(ml.feval(ml.ml_dispatch('toFunction', ml.ml_cell_get(uJac, 3)), x), x))), ml.norm(ml.ml_cell_get(uJac, 4)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 5)
    return pass_
