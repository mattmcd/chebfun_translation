"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_arclength.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_arclength(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(50, x))))
    l = ml.ml_dispatch('arcLength', f)
    lExact = 63.549358387599270
    err = ml.abs(ml.ml_sub(l, lExact))
    tol = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1e6, lExact), ml.ml_dispatch('vscale', f)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    dom = ml.ml_horzcat(ml.ml_neg(0.5), 0.7)
    lPart = ml.ml_dispatch('arcLength', ml.ml_cell_get(f, ml.ml_get(dom, 1), ml.ml_get(dom, 2)))
    lPartExact = 38.339961332457015
    err = ml.abs(ml.ml_sub(lPart, lPartExact))
    tol = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1e7, lPartExact), ml.ml_dispatch('vscale', f)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    f = chebfun(ml.ml_cell(((lambda x: ml.sin(x)), (lambda x: ml.cos(ml.ml_mtimes(2, x))))), ml.ml_horzcat(ml.ml_neg(1), 1, 2))
    l = ml.ml_dispatch('arcLength', f)
    lExact = 4.044985856867475
    err = ml.abs(ml.ml_sub(l, lExact))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(10, lExact), ml.ml_dispatch('vscale', f)), ml.eps)), 3)
    f = chebfun((lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), x))), ml.ml_horzcat(0, 1))
    l = ml.ml_dispatch('arcLength', f)
    lExact = ml.ml_mtimes(2, ml.pi)
    err = ml.abs(ml.ml_sub(l, lExact))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(10, lExact), ml.ml_dispatch('vscale', f)), ml.eps)), 4)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(ml.ml_mtimes(2, x)))))
    l = ml.ml_dispatch('arcLength', f, ml.ml_horzcat(ml.ml_neg(0.6), 0.9))
    lExact = ml.ml_horzcat(2.019977962648605, 2.482606372493216)
    err = ml.abs(ml.ml_sub(l, lExact))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(1e3, ml.max(ml.ml_mtimes(ml.ml_mtimes(lExact, ml.ml_dispatch('vscale', f)), ml.eps)))), 5)
    f = chebfun((lambda x: ml.ml_times(ml.sin(ml.ml_mtimes(2, x)), ml.ml_power(ml.ml_add(x, 1), 0.5))), 'exps', ml.ml_horzcat(0.5, 0), 'splitting', 'on')
    l = ml.ml_dispatch('arcLength', f)
    lExact = 3.452674964506957
    err = ml.abs(ml.ml_sub(l, lExact))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1e3, lExact), ml.ml_dispatch('vscale', f)), ml.eps)), 6)
    return pass_
