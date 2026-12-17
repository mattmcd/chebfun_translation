"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_linearize.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_linearize(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = 1e-14
    dom = ml.ml_horzcat(0, 1, ml.pi)
    x = chebfun('x', dom)
    u = ml.sin(x)
    v = ml.cos(x)
    w = ml.exp(ml.ml_neg(x))
    N = chebop((lambda u: ml.diff(u)), dom)
    L = ml.ml_dispatch('linearize', N)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(L, u), ml.diff(u))), 1)
    N = chebop((lambda x=x: (lambda u: ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.diff(u)), ml.ml_times(ml.sin(x), u))))(), dom)
    L = ml.ml_dispatch('linearize', N)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(L, u), ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.diff(u)), ml.ml_times(ml.sin(x), u)))), 2)
    N = chebop((lambda u: ml.ml_power(u, 2)), dom)
    L = ml.ml_dispatch('linearize', N, u, ml.ml_empty(), ml.false, ml.false)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(L, v), ml.ml_times(ml.ml_mtimes(2, u), v))), 3)
    N = chebop((lambda u: ml.ml_add(ml.diff(u, 2), ml.ml_power(u, 2))), dom)
    L = ml.ml_dispatch('linearize', N, u)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(L, v), ml.ml_add(ml.diff(v, 2), ml.ml_times(ml.ml_mtimes(2, u), v)))), 4)
    N = chebop((lambda x, u, v: ml.ml_vertcat(ml.ml_add(ml.diff(u, 2), ml.ml_power(v, 2)), ml.ml_sub(ml.diff(v), ml.cos(u)))), dom)
    L = ml.ml_dispatch('linearize', N, ml.ml_vertcat(u, v))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(L, ml.ml_vertcat(w, v)), ml.ml_vertcat(ml.ml_add(ml.diff(w, 2), ml.ml_mtimes(2, ml.ml_power(v, 2))), ml.ml_add(ml.diff(v), ml.ml_times(ml.sin(u), w))))), 5)
    N = chebop((lambda x, u, a: ml.ml_add(ml.diff(u, 2), ml.ml_power(a, 2))), dom)
    u0 = ml.ml_vertcat(chebfun(0, dom), 1)
    L = ml.ml_dispatch('linearize', N, u0)
    err = ml.ml_set(err, ml.ml_not(ml.isa(ml.ml_cell_get(ml.ml_getfield(L, 'blocks', False), 2), 'chebfun')), 6)
    L = ml.ml_dispatch('linearize', N)
    err = ml.ml_set(err, ml.ml_not(ml.isa(ml.ml_cell_get(ml.ml_getfield(L, 'blocks', False), 2), 'chebfun')), 7)
    N = chebop((lambda x, u, v, a, b: ml.ml_vertcat(ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_times(x, v), ml.ml_mtimes(0.001, ml.diff(u, 2))), a), ml.ml_mtimes(2, b)), ml.ml_sub(ml.diff(ml.ml_times(a, v)), u))), ml.ml_horzcat(ml.ml_neg(1), 1))
    u0 = ml.ml_vertcat(chebfun(ml.sin), chebfun(ml.cos), 1, 0)
    L = ml.ml_dispatch('linearize', N, u0)
    tmp = ml.ml_ne(ml.cellfun((lambda b: ml.isa(b, 'chebfun')), ml.ml_getfield(L, 'blocks')), ml.ml_vertcat(ml.ml_horzcat(0, 0, 1, 1), ml.ml_horzcat(0, 0, 1, 1)))
    err = ml.ml_set(err, ml.any(ml.ml_get(tmp, ml.ML_COLON)), 8)
    L = ml.ml_dispatch('linearize', N)
    tmp = ml.ml_ne(ml.cellfun((lambda b: ml.isa(b, 'chebfun')), ml.ml_getfield(L, 'blocks')), ml.ml_vertcat(ml.ml_horzcat(0, 0, 0, 1), ml.ml_horzcat(0, 0, 0, 1)))
    err = ml.ml_set(err, ml.any(ml.ml_get(tmp, ml.ML_COLON)), 9)
    pass_ = ml.ml_lt(err, tol)
    return pass_
