"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@adchebfun/taylorTesting.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def taylorTesting(f: Any = _UNSET, hMax: Any = _UNSET, numOut: Any = _UNSET, plotting: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, hMax, numOut, plotting) if _a is not _UNSET])
        order1 = ml.ml_empty()
        order2 = ml.ml_empty()
        nDiff2 = ml.ml_empty()
        fu = ml.ml_empty()
        fuPert = ml.ml_empty()
        nDiff1 = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            hMax = 4
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            numOut = 1
        if ml.ml_bool(ml.ml_lt(_nargin, 4)):
            plotting = 0
        seedRNG(6179)
        N = 8
        u = adchebfun(chebfun(ml.ml_add(ml.ml_mtimes(0.1, ml.rand(N, 1)), 0.5), ml.ml_horzcat(ml.ml_neg(1), 1)))
        p = chebfun(ml.ml_add(ml.ml_mtimes(0.01, ml.rand(N, 1)), 0.05), ml.ml_horzcat(ml.ml_neg(1), 1))
        nDiff1 = ml.zeros(hMax, numOut)
        nDiff2 = ml.zeros(hMax, numOut)
        fact = ml.ml_mrdivide(1, 5)
        _cell_idx = ml.ml_colon(1, numOut)
        fu = ml.ml_cell_set(fu, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_get, f, u), _cell_idx)
        for hCounter in ml.ml_iter(ml.ml_colon(1, hMax)):
            pert = ml.ml_mtimes(ml.ml_mpower(fact, ml.ml_add(hCounter, 1)), p)
            _cell_idx = ml.ml_colon(1, numOut)
            fuPert = ml.ml_cell_set(fuPert, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_get, f, ml.ml_add(u, pert)), _cell_idx)
            nDiff1 = ml.ml_set(nDiff1, ml.cellfun((lambda u, v: ml.norm(ml.ml_sub(u, v), ml.inf)), fuPert, fu), hCounter, ml.ML_COLON)
            nDiff2 = ml.ml_set(nDiff2, ml.cellfun((lambda pert=pert: (lambda u, v: ml.norm(ml.ml_sub(ml.ml_sub(u, v), ml.ml_mtimes(ml.ml_getfield(v, 'jacobian'), pert)), ml.inf)))(), fuPert, fu), hCounter, ml.ML_COLON)
        order1 = ml.bsxfun(ml.ml_rdivide, ml.diff(ml.log(nDiff1)), ml.diff(ml.ml_ctranspose(ml.log(ml.ml_power(fact, ml.ml_colon(2, ml.ml_add(hMax, 1)))))))
        order2 = ml.bsxfun(ml.ml_rdivide, ml.diff(ml.log(nDiff2)), ml.diff(ml.ml_ctranspose(ml.log(ml.ml_power(fact, ml.ml_colon(2, ml.ml_add(hMax, 1)))))))
        order1 = ml.min(order1, ml.ml_empty(), 2)
        order2 = ml.min(order2, ml.ml_empty(), 2)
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
