"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_scalarODE_breakpoints.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_scalarODE_breakpoints(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        if pref is not _UNSET:
            pref = ml.ml_copy(pref)
        pass_ = ml.ml_empty()
        u1 = ml.ml_empty()
        u2 = ml.ml_empty()
        info1 = ml.ml_empty()
        info2 = ml.ml_empty()
        N = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = cheboppref()
        dom = ml.ml_horzcat(0, 1, 2, ml.pi)
        pref = ml.ml_setfield(pref, 'damping', 1)
        N = chebop((lambda x, u: ml.ml_add(ml.diff(u, 2), ml.sin(ml.ml_sub(u, 0.2)))), dom)
        N = ml.ml_setfield(N, 'lbc', (lambda u: ml.ml_sub(u, 2)))
        N = ml.ml_setfield(N, 'rbc', (lambda u: ml.ml_sub(u, 3)))
        rhs = 0
        pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'solvebvp', N, rhs, pref)
        u1 = _out_0
        info1 = _out_1
        pref = ml.ml_setfield(pref, 'discretization', ultraS)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'solvebvp', N, rhs, pref)
        u2 = _out_0
        info2 = _out_1
        pref = ml.ml_setfield(pref, 'discretization', chebcolloc1)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'solvebvp', N, rhs, pref)
        u3 = _out_0
        info3 = _out_1
        tol = ml.ml_mtimes(5e4, ml.ml_getfield(pref, 'bvpTol'))
        err1 = ml.ml_dispatch('normest', ml.ml_get(N, u1))
        err2 = ml.ml_dispatch('normest', ml.ml_get(N, u2))
        err3 = ml.ml_dispatch('normest', ml.ml_get(N, u3))
        pass_ = ml.ml_set(pass_, ml.ml_lt(err1, tol), 1)
        pass_ = ml.ml_set(pass_, ml.ml_lt(err2, tol), 2)
        pass_ = ml.ml_set(pass_, ml.ml_lt(err3, tol), 3)
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.norm(ml.ml_sub(u1, u2)), 0)) and ml.ml_bool(ml.ml_ne(ml.norm(ml.ml_sub(u2, u3)), 0)))) and ml.ml_bool(ml.ml_ne(ml.norm(ml.ml_sub(u1, u3)), 0))), 4)
        return ml.ml_return_n(_nargout, pass_, u1, u2, info1, info2)
