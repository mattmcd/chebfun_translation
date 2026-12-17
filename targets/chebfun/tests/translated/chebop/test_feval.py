"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_feval(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    dom = ml.ml_horzcat(0, ml.pi)
    x = chebfun((lambda x: x), dom, pref)
    u = ml.sin(x)
    Nu = ml.ml_add(ml.diff(u, 2), ml.cos(u))
    N = chebop((lambda u: ml.ml_add(ml.diff(u, 2), ml.cos(u))), dom)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.feval(N, u), Nu)), 1)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(N, u), Nu)), ml.ml_add(ml.length(err), 1))
    N = chebop((lambda x, u: ml.ml_add(ml.diff(u, 2), ml.cos(u))), dom)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.feval(N, u), Nu)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(N, u), Nu)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(N, u), Nu)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.feval(N, x, u), Nu)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(N, x, u), Nu)), ml.ml_add(ml.length(err), 1))
    N = chebop((lambda u: ml.ml_add(ml.diff(u, 2), ml.cos(u))), dom)
    u = chebmatrix(ml.ml_cell((u,)))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.feval(N, u), Nu)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(N, u), Nu)), ml.ml_add(ml.length(err), 1))
    N = chebop((lambda x, u: ml.ml_add(ml.diff(u, 2), ml.cos(u))), dom)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.feval(N, u), Nu)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(N, u), Nu)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(N, u), Nu)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.feval(N, x, u), Nu)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(N, x, u), Nu)), ml.ml_add(ml.length(err), 1))
    N = chebop((lambda x, u, v: ml.ml_vertcat(ml.ml_add(ml.diff(u, 2), ml.cos(v)), ml.ml_sub(ml.diff(v, 2), ml.sin(u)))), dom)
    x = chebfun((lambda x: x), dom, pref)
    u = ml.sin(x)
    v = ml.exp(x)
    uv = ml.ml_vertcat(u, v)
    Nuv = ml.ml_vertcat(ml.ml_add(ml.diff(u, 2), ml.cos(v)), ml.ml_sub(ml.diff(v, 2), ml.sin(u)))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.feval(N, u, v), Nuv)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.feval(N, x, u, v), Nuv)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.feval(N, uv), Nuv)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(N, u, v), Nuv)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(N, x, u, v), Nuv)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(N, uv), Nuv)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(N, uv), Nuv)), ml.ml_add(ml.length(err), 1))
    N = chebop((lambda x, u: ml.ml_vertcat(ml.ml_add(ml.diff(ml.ml_cell_get(u, 1), 2), ml.cos(ml.ml_cell_get(u, 2))), ml.ml_sub(ml.diff(ml.ml_cell_get(u, 2), 2), ml.sin(ml.ml_cell_get(u, 1))))))
    x = chebfun((lambda x: x), ml.ml_horzcat(0, ml.pi), pref)
    u = ml.ml_vertcat(ml.sin(x), ml.exp(x))
    Nu = ml.ml_vertcat(ml.ml_add(ml.diff(ml.ml_cell_get(u, 1), 2), ml.cos(ml.ml_cell_get(u, 2))), ml.ml_sub(ml.diff(ml.ml_cell_get(u, 2), 2), ml.sin(ml.ml_cell_get(u, 1))))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.feval(N, u), Nu)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.feval(N, x, u), Nu)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(N, u), Nu)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(N, x, u), Nu)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(N, u), Nu)), ml.ml_add(ml.length(err), 1))
    N = chebop((lambda u: ml.ml_vertcat(ml.ml_add(ml.diff(ml.ml_cell_get(u, 1), 2), ml.cos(ml.ml_cell_get(u, 2))), ml.ml_sub(ml.diff(ml.ml_cell_get(u, 2), 2), ml.sin(ml.ml_cell_get(u, 1))))))
    x = chebfun((lambda x: x), ml.ml_horzcat(0, ml.pi), pref)
    u = ml.ml_vertcat(ml.sin(x), ml.exp(x))
    Nu = ml.ml_vertcat(ml.ml_add(ml.diff(ml.ml_cell_get(u, 1), 2), ml.cos(ml.ml_cell_get(u, 2))), ml.ml_sub(ml.diff(ml.ml_cell_get(u, 2), 2), ml.sin(ml.ml_cell_get(u, 1))))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.feval(N, u), Nu)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(N, u), Nu)), ml.ml_add(ml.length(err), 1))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(N, u), Nu)), ml.ml_add(ml.length(err), 1))
    dom = ml.ml_horzcat(0, ml.pi)
    op = (lambda x, u, v: ml.ml_vertcat(ml.ml_neg(ml.diff(v)), ml.diff(u)))
    bc = (lambda x, u, v: ml.ml_vertcat(ml.ml_get(u, 0), ml.ml_get(u, ml.pi)))
    A = chebop(op, dom, bc)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, A)
    ev = _out_0
    ew = _out_1
    err = ml.ml_set(err, ml.ml_mrdivide(ml.norm(ml.ml_sub(ml.ml_mtimes(A, ev), ml.ml_mtimes(ev, ew))), 1e3), ml.ml_add(ml.length(err), 1))
    tol = 1e-12
    pass_ = ml.ml_lt(err, tol)
    return pass_
