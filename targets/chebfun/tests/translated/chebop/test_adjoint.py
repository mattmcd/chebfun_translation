"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_adjoint.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_adjoint(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    L = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = cheboppref()
    tol = ml.ml_getfield(pref, 'bvpTol')
    dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun('x', dom)
    c = ml.sin(ml.ml_mtimes(ml.pi, ml.ml_power(x, 2)))
    o = ml.ml_add(ml.ml_mtimes(0, x), 1)
    u = ml.ml_times(ml.ml_times(ml.ml_sub(x, ml.ml_get(dom, 1)), ml.ml_sub(x, ml.ml_get(dom, ml.ml_end(dom, 0, 1)))), ml.exp(x))
    nrm = ml.norm(u)
    # command: clear L
    L = chebop(dom)
    L = ml.ml_setfield(L, 'op', (lambda c=c: (lambda x, u: ml.ml_add(ml.ml_neg(ml.diff(u, 2)), ml.ml_times(c, u))))())
    L = ml.ml_setfield(L, 'lbc', 0)
    L = ml.ml_setfield(L, 'rbc', 0)
    Ls = ml.ml_dispatch('adjoint', L)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_add(ml.ml_neg(ml.diff(u, 2)), ml.ml_times(c, u)), ml.ml_get(Ls, u))), ml.ml_mtimes(nrm, tol)), 1)
    pass_ = ml.ml_set(pass_, ml.feval(ml.ml_get(ml.ml_getfield(Ls, 'lbc', False), o), ml.ml_get(dom, 1)), 2)
    pass_ = ml.ml_set(pass_, ml.feval(ml.ml_get(ml.ml_getfield(Ls, 'rbc', False), o), ml.ml_get(dom, ml.ml_end(dom, 0, 1))), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(u), ml.ml_mtimes(L, u)), ml.ml_mtimes(ml.ml_ctranspose(ml.ml_mtimes(Ls, u)), u))), ml.ml_mtimes(nrm, tol)), 4)
    u = ml.ml_times(ml.ml_times(ml.ml_sub(x, ml.ml_get(dom, 1)), ml.ml_sub(x, ml.ml_get(dom, ml.ml_end(dom, 0, 1)))), ml.exp(x))
    nrm = ml.norm(u)
    # command: clear L
    L = chebop(dom)
    L = ml.ml_setfield(L, 'op', (lambda c=c: (lambda x, u: ml.ml_add(ml.ml_neg(ml.diff(u, 2)), ml.ml_times(c, u))))())
    L = ml.ml_setfield(L, 'bc', 'periodic')
    Ls = ml.ml_dispatch('adjoint', L)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_add(ml.ml_neg(ml.diff(u, 2)), ml.ml_times(c, u)), ml.ml_mtimes(Ls, u))), ml.ml_mtimes(nrm, tol)), 5)
    pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(Ls, 'bc'), 'periodic'), 6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(u), ml.ml_mtimes(L, u)), ml.ml_mtimes(ml.ml_ctranspose(ml.ml_mtimes(Ls, u)), u))), ml.ml_mtimes(nrm, tol)), 7)
    u = ml.exp(x)
    v = ml.ml_times(ml.ml_times(ml.ml_sub(x, ml.ml_get(dom, 1)), ml.ml_sub(x, ml.ml_get(dom, ml.ml_end(dom, 0, 1)))), ml.exp(x))
    nrm = ml.ml_add(ml.norm(u), ml.norm(v))
    # command: clear L
    L = chebop(dom)
    L = ml.ml_setfield(L, 'op', (lambda x, u: ml.diff(u)))
    Ls = ml.ml_dispatch('adjoint', L)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_neg(ml.diff(v)), ml.ml_mtimes(Ls, v))), ml.ml_mtimes(nrm, tol)), 8)
    pass_ = ml.ml_set(pass_, ml.feval(ml.ml_get(ml.ml_getfield(Ls, 'lbc', False), o), ml.ml_get(dom, 1)), 9)
    pass_ = ml.ml_set(pass_, ml.feval(ml.ml_get(ml.ml_getfield(Ls, 'rbc', False), o), ml.ml_get(dom, ml.ml_end(dom, 0, 1))), 10)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(v), ml.ml_mtimes(L, u)), ml.ml_mtimes(ml.ml_ctranspose(ml.ml_mtimes(Ls, v)), u))), ml.ml_mtimes(nrm, tol)), 11)
    u1 = ml.ml_times(ml.ml_sub(x, ml.ml_get(dom, 1)), ml.exp(x))
    u2 = ml.ml_times(ml.ml_sub(x, ml.ml_get(dom, 1)), ml.sin(x))
    v1 = ml.ml_times(ml.ml_sub(x, ml.ml_get(dom, ml.ml_end(dom, 0, 1))), ml.exp(x))
    v2 = ml.ml_times(ml.ml_sub(x, ml.ml_get(dom, ml.ml_end(dom, 0, 1))), ml.sin(x))
    nrm = ml.ml_add(ml.ml_add(ml.ml_add(ml.norm(u1), ml.norm(u2)), ml.norm(v1)), ml.norm(v2))
    # command: clear L
    L = chebop(dom)
    L = ml.ml_setfield(L, 'op', (lambda x, u1, u2: ml.ml_vertcat(ml.ml_add(ml.diff(u1), u2), ml.ml_add(u1, ml.diff(u2)))))
    L = ml.ml_setfield(L, 'lbc', (lambda u1, u2: ml.ml_vertcat(u1, u2)))
    Ls = ml.ml_dispatch('adjoint', L)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_vertcat(ml.ml_add(ml.ml_neg(ml.diff(v1)), v2), ml.ml_sub(v1, ml.diff(v2))), ml.ml_mtimes(Ls, ml.ml_vertcat(v1, v2)))), ml.ml_mtimes(nrm, tol)), 12)
    pass_ = ml.ml_set(pass_, ml.min(ml.feval(ml.ml_get(ml.ml_getfield(Ls, 'rbc', False), o, o), ml.ml_get(dom, ml.ml_end(dom, 0, 1)))), 13)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(ml.ml_vertcat(v1, v2)), ml.ml_mtimes(L, ml.ml_vertcat(u1, u2))), ml.ml_mtimes(ml.ml_ctranspose(ml.ml_mtimes(Ls, ml.ml_vertcat(v1, v2))), ml.ml_vertcat(u1, u2)))), ml.ml_mtimes(nrm, tol)), 14)
    u1 = ml.ml_times(ml.ml_sub(x, ml.ml_get(dom, ml.ml_end(dom, 0, 1))), ml.exp(x))
    u2 = ml.ml_times(ml.ml_sub(x, ml.ml_get(dom, ml.ml_end(dom, 0, 1))), ml.sin(x))
    v1 = ml.ml_times(ml.ml_sub(x, ml.ml_get(dom, 1)), ml.cos(x))
    v2 = ml.ml_times(ml.ml_sub(x, ml.ml_get(dom, 1)), ml.sin(x))
    nrm = ml.ml_add(ml.ml_add(ml.ml_add(ml.norm(u1), ml.norm(u2)), ml.norm(v1)), ml.norm(v2))
    # command: clear L
    L = chebop(dom)
    L = ml.ml_setfield(L, 'op', (lambda x, u1, u2: ml.ml_vertcat(ml.ml_sub(ml.diff(u1), ml.diff(u2)), ml.ml_add(u1, ml.diff(u2)))))
    L = ml.ml_setfield(L, 'rbc', (lambda u1, u2: ml.ml_vertcat(u1, u2)))
    Ls = ml.ml_dispatch('adjoint', L)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_vertcat(ml.ml_add(ml.ml_neg(ml.diff(v1)), v2), ml.ml_sub(ml.diff(v1), ml.diff(v2))), ml.ml_mtimes(Ls, ml.ml_vertcat(v1, v2)))), ml.ml_mtimes(nrm, tol)), 15)
    pass_ = ml.ml_set(pass_, ml.min(ml.feval(ml.ml_get(ml.ml_getfield(Ls, 'lbc', False), o, o), ml.ml_get(dom, 1))), 16)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(ml.ml_vertcat(v1, v2)), ml.ml_mtimes(L, ml.ml_vertcat(u1, u2))), ml.ml_mtimes(ml.ml_ctranspose(ml.ml_mtimes(Ls, ml.ml_vertcat(v1, v2))), ml.ml_vertcat(u1, u2)))), ml.ml_mtimes(nrm, tol)), 17)
    Ls1 = ml.ml_dispatch('adjoint', L)
    Ls2 = ml.ml_ctranspose(L)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(Ls1, ml.ml_vertcat(v1, v2)), ml.ml_mtimes(Ls2, ml.ml_vertcat(v1, v2)))), ml.ml_mtimes(nrm, tol)), 18)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.imag(ml.ml_mtimes(ml.ml_ctranspose(ml.ml_vertcat(v1, v2)), ml.ml_mtimes(ml.ml_add(L, ml.ml_ctranspose(L)), ml.ml_vertcat(v1, v2))))), ml.ml_mtimes(nrm, tol)), 19)
    return pass_
