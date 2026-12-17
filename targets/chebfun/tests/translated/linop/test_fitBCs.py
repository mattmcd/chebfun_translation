"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_fitBCs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_fitBCs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = 1e-10
    type = ml.ml_cell((chebcolloc1, chebcolloc2, ultraS))
    err = ml.ml_add(ml.Inf, ml.zeros(ml.length(type), 4))
    for k in ml.ml_iter(ml.ml_colon(1, 3)):
        pref = ml.ml_setfield(pref, 'discretization', ml.ml_cell_get(type, k))
        _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, linop.primitiveOperators)
        Z = _out_0
        I = _out_1
        D = _out_2
        C = _out_3
        M = _out_4
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, linop.primitiveFunctionals)
        zr = _out_0
        ev = _out_1
        su = _out_2
        dt = _out_3
        bc = (lambda x, u: ml.ml_vertcat(ml.ml_sub(ml.sum(u), 2), ml.ml_sub(ml.ml_add(ml.ml_get(u, ml.ml_neg(1)), ml.ml_get(u, 1)), 3)))
        L = linop(ml.ml_mpower(D, 2))
        L = ml.ml_dispatch('addConstraint', L, su, ml.ml_neg(2))
        L = ml.ml_dispatch('addConstraint', L, ml.ml_add(ml.ml_get(ev, ml.ml_neg(1)), ml.ml_get(ev, 1)), ml.ml_neg(3))
        u = ml.ml_dispatch('fitBCs', L, pref)
        x = chebfun('x')
        err = ml.ml_set(err, ml.norm(ml.ml_get(bc, x, ml.ml_cell_get(u, 1))), k, 1)
        bc = (lambda x, u: ml.ml_vertcat(ml.ml_sub(ml.sum(u), 2), ml.ml_sub(ml.ml_add(ml.ml_get(u, ml.ml_neg(1)), ml.ml_get(u, 1)), 3), ml.feval(ml.diff(u, 2), ml.ml_neg(0))))
        L = linop(ml.ml_mpower(D, 3))
        L = ml.ml_dispatch('addConstraint', L, su, ml.ml_neg(2))
        L = ml.ml_dispatch('addConstraint', L, ml.ml_add(ml.ml_get(ev, ml.ml_neg(1)), ml.ml_get(ev, 1)), ml.ml_neg(3))
        L = ml.ml_dispatch('addConstraint', L, ml.ml_mtimes(ml.ml_get(ev, 0), ml.ml_mpower(D, 2)), 0)
        u = ml.ml_dispatch('fitBCs', L, pref)
        x = chebfun('x')
        err = ml.ml_set(err, ml.norm(ml.ml_get(bc, x, ml.ml_cell_get(u, 1))), k, 2)
        bc = (lambda x, u, v: ml.ml_vertcat(ml.ml_sub(ml.sum(u), 1), ml.ml_sub(ml.ml_get(u, 0), ml.ml_get(v, 1)), ml.ml_sub(ml.ml_get(v, 0.5), ml.ml_get(v, 0.7)), ml.ml_sub(ml.sum(v), 2)))
        L = linop(ml.ml_vertcat(ml.ml_horzcat(ml.ml_mpower(D, 2), I), ml.ml_horzcat(ml.ml_mpower(D, 2), ml.ml_neg(I))))
        L = ml.ml_dispatch('addConstraint', L, ml.ml_horzcat(su, zr), ml.ml_neg(1))
        L = ml.ml_dispatch('addConstraint', L, ml.ml_horzcat(ml.ml_get(ev, 0), ml.ml_neg(ml.ml_get(ev, 1))), 0)
        L = ml.ml_dispatch('addConstraint', L, ml.ml_horzcat(zr, ml.ml_sub(ml.ml_get(ev, 0.5), ml.ml_get(ev, 0.7))), 0)
        L = ml.ml_dispatch('addConstraint', L, ml.ml_horzcat(zr, su), ml.ml_neg(2))
        uu = ml.ml_dispatch('fitBCs', L, pref)
        x = chebfun('x')
        err = ml.ml_set(err, ml.norm(ml.ml_get(bc, x, ml.ml_cell_get(uu, 1), ml.ml_cell_get(uu, 2))), k, 3)
        dom = ml.ml_horzcat(0, 0.3, 1)
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, linop.primitiveOperators, dom)
        Z = _out_0
        I = _out_1
        D = _out_2
        C = _out_3
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, linop.primitiveFunctionals, dom)
        z = _out_0
        e = _out_1
        s = _out_2
        j = functionalBlock.jumpAt(dom)
        A = linop(ml.ml_vertcat(ml.ml_horzcat(ml.ml_mpower(D, 2), I), ml.ml_horzcat(ml.ml_neg(D), ml.ml_add(ml.ml_mpower(D, 2), I))))
        A = ml.ml_dispatch('addConstraint', A, ml.ml_horzcat(ml.ml_get(e, 0), z), ml.ml_neg(1))
        A = ml.ml_dispatch('addConstraint', A, ml.ml_horzcat(ml.ml_get(e, 1), z), 0)
        A = ml.ml_dispatch('addConstraint', A, ml.ml_horzcat(z, ml.ml_get(e, 0)), 0)
        A = ml.ml_dispatch('addConstraint', A, ml.ml_horzcat(z, ml.ml_get(e, 1)), 1)
        A = ml.ml_dispatch('addContinuity', A, ml.ml_horzcat(ml.ml_get(j, 0.3, 1), z), 2)
        A = ml.ml_dispatch('addContinuity', A, ml.ml_horzcat(z, ml.ml_get(j, 0.3, 1)), 0)
        A = ml.ml_dispatch('addContinuity', A, ml.ml_horzcat(ml.ml_get(j, 0.3, 0), z), 0)
        A = ml.ml_dispatch('addContinuity', A, ml.ml_horzcat(z, ml.ml_get(j, 0.3, 0)), ml.ml_neg(0.5))
        uu = ml.ml_dispatch('fitBCs', A, pref)
        u1 = ml.ml_cell_get(uu, 1)
        u2 = ml.ml_cell_get(uu, 2)
        err = ml.ml_set(err, ml.norm(ml.ml_vertcat(ml.ml_sub(ml.ml_get(u1, 0), 1), ml.ml_get(u1, 1), ml.ml_get(u2, 0), ml.ml_add(ml.ml_get(u2, 1), 1), ml.ml_add(ml.ml_dispatch('jump', ml.diff(u1), 0.3), 2), ml.ml_dispatch('jump', u1, 0.3), ml.ml_sub(ml.ml_dispatch('jump', u2, 0.3), 0.5), ml.ml_dispatch('jump', ml.diff(u2), 0.3))), k, 4)
    pass_ = ml.ml_lt(err, tol)
    return pass_
