"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@adchebfun/taylorTestingBinary.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def taylorTestingBinary(func: Any = _UNSET, hMax: Any = _UNSET, plotting: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (func, hMax, plotting) if _a is not _UNSET])
        order1 = ml.ml_empty()
        order2 = ml.ml_empty()
        nDiff2 = ml.ml_empty()
        nDiff1 = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            hMax = 3
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            plotting = 0
        seedRNG(6179)
        N = 8
        u1 = adchebfun(chebfun(ml.ml_add(ml.ml_mtimes(0.1, ml.rand(N, 1)), 0.5), ml.ml_horzcat(ml.ml_neg(1), 1)))
        u2 = adchebfun(chebfun(ml.ml_add(ml.ml_mtimes(0.1, ml.rand(N, 1)), 0.5), ml.ml_horzcat(ml.ml_neg(1), 1)))
        v1 = ml.ml_dispatch('seed', u1, 1, 2)
        v2 = ml.ml_dispatch('seed', u2, 2, 2)
        w1 = chebfun(ml.ml_add(ml.ml_mtimes(0.1, ml.rand(N, 1)), 0.5))
        w2 = chebfun(ml.ml_add(ml.ml_mtimes(0.1, ml.rand(N, 1)), 0.5))
        s1 = ml.rand()
        s2 = ml.rand()
        p1 = chebfun(ml.ml_add(ml.ml_mtimes(0.01, ml.rand(N, 1)), 0.05), ml.ml_horzcat(ml.ml_neg(1), 1))
        p2 = chebfun(ml.ml_add(ml.ml_mtimes(0.01, ml.rand(N, 1)), 0.05), ml.ml_horzcat(ml.ml_neg(1), 1))
        v1v2 = ml.ml_get(func, v1, v2)
        u1w2 = ml.ml_get(func, u1, w2)
        w1u2 = ml.ml_get(func, w1, u2)
        u1s2 = ml.ml_get(func, u1, s2)
        s1u2 = ml.ml_get(func, s1, u2)
        v1v2Jac = ml.ml_getfield(v1v2, 'jacobian')
        u1w2Jac = ml.ml_getfield(u1w2, 'jacobian')
        w1u2Jac = ml.ml_getfield(w1u2, 'jacobian')
        u1s2Jac = ml.ml_getfield(u1s2, 'jacobian')
        s1u2Jac = ml.ml_getfield(s1u2, 'jacobian')
        nDiff1 = ml.zeros(hMax, 5)
        nDiff2 = ml.zeros(hMax, 5)
        fact = ml.ml_mrdivide(1, 5)
        for hCounter in ml.ml_iter(ml.ml_colon(1, hMax)):
            pert1 = ml.ml_mtimes(ml.ml_mpower(fact, ml.ml_add(hCounter, 1)), p1)
            pert2 = ml.ml_mtimes(ml.ml_mpower(fact, ml.ml_add(hCounter, 1)), p2)
            v1v2Pert = ml.ml_get(func, ml.ml_add(v1, pert1), ml.ml_add(v2, pert2))
            u1w2Pert = ml.ml_get(func, ml.ml_add(u1, pert1), w2)
            w1u2Pert = ml.ml_get(func, w1, ml.ml_add(u2, pert2))
            u1s2Pert = ml.ml_get(func, ml.ml_add(u1, pert1), s2)
            s1u2Pert = ml.ml_get(func, s1, ml.ml_add(u2, pert2))
            nDiff1 = ml.ml_set_cow(nDiff1, ml.norm(ml.ml_sub(v1v2Pert, v1v2), ml.inf), hCounter, 1)
            nDiff1 = ml.ml_set_cow(nDiff1, ml.norm(ml.ml_sub(u1w2Pert, u1w2), ml.inf), hCounter, 2)
            nDiff1 = ml.ml_set_cow(nDiff1, ml.norm(ml.ml_sub(w1u2Pert, w1u2), ml.inf), hCounter, 3)
            nDiff1 = ml.ml_set_cow(nDiff1, ml.norm(ml.ml_sub(u1s2Pert, u1s2), ml.inf), hCounter, 4)
            nDiff1 = ml.ml_set_cow(nDiff1, ml.norm(ml.ml_sub(s1u2Pert, s1u2), ml.inf), hCounter, 5)
            v1v2JacPert = chebmatrix(ml.ml_mtimes(v1v2Jac, ml.ml_vertcat(pert1, pert2)))
            nDiff2 = ml.ml_set_cow(nDiff2, ml.norm(ml.ml_sub(ml.ml_sub(v1v2Pert, v1v2), ml.ml_cell_get(v1v2JacPert, 1)), ml.inf), hCounter, 1)
            nDiff2 = ml.ml_set_cow(nDiff2, ml.norm(ml.ml_sub(ml.ml_sub(u1w2Pert, u1w2), ml.ml_mtimes(u1w2Jac, pert1)), ml.inf), hCounter, 2)
            nDiff2 = ml.ml_set_cow(nDiff2, ml.norm(ml.ml_sub(ml.ml_sub(w1u2Pert, w1u2), ml.ml_mtimes(w1u2Jac, pert2)), ml.inf), hCounter, 3)
            nDiff2 = ml.ml_set_cow(nDiff2, ml.norm(ml.ml_sub(ml.ml_sub(u1s2Pert, u1s2), ml.ml_mtimes(u1s2Jac, pert1)), ml.inf), hCounter, 4)
            nDiff2 = ml.ml_set_cow(nDiff2, ml.norm(ml.ml_sub(ml.ml_sub(s1u2Pert, s1u2), ml.ml_mtimes(s1u2Jac, pert2)), ml.inf), hCounter, 5)
        order1 = ml.bsxfun(ml.ml_rdivide, ml.diff(ml.log(nDiff1)), ml.diff(ml.ml_ctranspose(ml.log(ml.ml_power(fact, ml.ml_colon(2, ml.ml_add(hMax, 1)))))))
        order2 = ml.bsxfun(ml.ml_rdivide, ml.diff(ml.log(nDiff2)), ml.diff(ml.ml_ctranspose(ml.log(ml.ml_power(fact, ml.ml_colon(2, ml.ml_add(hMax, 1)))))))
        if ml.ml_bool(ml.ml_eq(plotting, 1)):
            ml.loglog(ml.ml_power(fact, ml.ml_colon(1, hMax)), nDiff1, '-*')
            # command: hold on
            ml.loglog(ml.ml_power(fact, ml.ml_colon(1, hMax)), nDiff2, 'r-*')
            ml.loglog(ml.ml_horzcat(1, ml.ml_mpower(fact, 10)), ml.ml_horzcat(1, ml.ml_mpower(fact, 20)), 'k--')
            ml.loglog(ml.ml_horzcat(1, ml.ml_mpower(fact, 20)), ml.ml_horzcat(1, ml.ml_mpower(fact, 20)), 'k--')
            # command: hold off
            ml.set(gca, 'XDir', 'reverse')
            # command: grid on
            ml.axis('equal')
            shg
        return ml.ml_return_n(_nargout, order1, order2, nDiff2)
