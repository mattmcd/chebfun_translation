"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_expm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_expm(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    A = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(pref, 'bvpTol'))
    A = chebop((lambda u: ml.diff(u, 2)), ml.ml_horzcat(ml.ml_neg(1), 1), 0)
    x = chebfun('x')
    u0 = ml.exp(ml.ml_mtimes(ml.ml_neg(20), ml.ml_power(ml.ml_add(x, 0.3), 2)))
    t = ml.ml_horzcat(0, 0.001, 0.01, 0.1, 0.5, 1)
    u = ml.expm(A, t, u0, pref)
    V4 = ml.ml_vertcat(0.000000000000000, 0.001144467788672, 0.004503386286796, 0.009766928773117, 0.016203479337652, 0.022565344171707, 0.027291616930494, 0.029038055428660, 0.027272749752324, 0.022536655030494, 0.016176338870674, 0.009748370213284, 0.004494411027930, 0.001142160800217, 0.000000000000000)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(V4, ml.feval(ml.ml_cell_get(u, 6), chebpts(15)))), tol), 1)
    A = chebop((lambda u: ml.diff(u, 2)), ml.ml_horzcat(ml.ml_neg(1), 1), 0)
    warnState = ml.warning('off', 'CHEBFUN:CHEBOP:expm:deprecated')
    E = ml.expm(A, t)
    ml.warning(warnState)
    u6 = ml.ml_mtimes(E, u0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(V4, ml.feval(u6, chebpts(15)))), tol), 2)
    dom = ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi))
    A = chebop((lambda u: ml.diff(u, 2)), dom)
    A = ml.ml_setfield(A, 'bc', 'periodic')
    u0 = chebfun((lambda x: ml.sin(x)), dom)
    t = ml.ml_horzcat(0, 0.001, 0.01, 0.1, 0.5, 1)
    u = ml.expm(A, t, u0)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_cell_get(u, 1), 'funs', False), 1), 'tech'), trigtech), 3)
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    v = ml.expm(A, t, u0, pref)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_cell_get(v, 1), 'funs', False), 1), 'tech'), chebtech2), 4)
    pref = ml.ml_setfield(pref, 'discretization', ultraS)
    w = ml.expm(A, t, u0, pref)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_cell_get(w, 1), 'funs', False), 1), 'tech'), chebtech2), 5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(u, 6), ml.ml_cell_get(v, 6)), ml.inf), tol), 6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_cell_get(w, 6), ml.ml_cell_get(v, 6)), ml.inf), tol), 7)
    return pass_
