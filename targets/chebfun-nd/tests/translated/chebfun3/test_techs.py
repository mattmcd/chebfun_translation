"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_techs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_techs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    pref = ml.ml_setfield(pref, 'tech', chebtech1)
    ff = ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)')
    dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1)
    f = chebfun3(ff, dom, pref)
    pass_ = ml.ml_set_cow(pass_, ml.isa(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f, 'cols'), 'funs', False), 1), 'onefun'), 'chebtech1'), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(f, 0, 0, 0), ml.ml_get(ff, 0, 0, 0))), tol), 2)
    pref = ml.ml_setfield(pref, 'tech', chebtech2)
    f = chebfun3(ff, dom, pref)
    pass_ = ml.ml_set_cow(pass_, ml.isa(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f, 'cols'), 'funs', False), 1), 'onefun'), 'chebtech2'), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(f, 0, 0, 0), ml.ml_get(ff, 0, 0, 0))), tol), 4)
    pref = ml.ml_setfield(pref, 'tech', trigtech)
    ff = ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.cos(ml.ml_mtimes(ml.pi, z)), ml.sin(ml.ml_mtimes(ml.pi, y))), ml.sin(ml.ml_mtimes(ml.pi, x)))), '@(x,y,z)cos(pi*z).*sin(pi*y).*sin(pi*x)')
    f = chebfun3(ff, dom, pref)
    pass_ = ml.ml_set_cow(pass_, ml.isa(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f, 'cols'), 'funs', False), 1), 'onefun'), 'trigtech'), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(f, 0, 0, 0), ml.ml_get(ff, 0, 0, 0))), ml.ml_mtimes(100, tol)), 6)
    return pass_
