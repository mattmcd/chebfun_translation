"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_extractBoundaryRoots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_extractBoundaryRoots(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    seedRNG(6178)
    x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        ml_ = 3
        f = testclass.make((lambda ml_=ml_: (lambda x: ml.ml_times(ml.sin(ml.ml_mtimes(2, x)), ml.ml_power(ml.ml_add(1, x), ml_))))(), ml.ml_empty(), pref)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'extractBoundaryRoots', f)
        g = _out_0
        l = _out_1
        r = _out_2
        gexact = testclass.make((lambda x: ml.sin(ml.ml_mtimes(2, x))), ml.ml_empty(), pref)
        err = ml.ml_sub(ml.feval(g, x), ml.feval(gexact, x))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(err, ml.Inf), ml.ml_mtimes(ml.ml_mpower(1e3, ml_), ml.eps))) and ml.ml_bool(ml.ml_eq(l, ml_))), n, 1)
        mr = 2
        f = testclass.make((lambda mr=mr: (lambda x: ml.ml_times(ml.sin(ml.cos(ml.ml_mtimes(3, x))), ml.ml_power(ml.ml_sub(1, x), mr))))(), ml.ml_empty(), pref)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'extractBoundaryRoots', f)
        g = _out_0
        l = _out_1
        r = _out_2
        gexact = testclass.make((lambda x: ml.sin(ml.cos(ml.ml_mtimes(3, x)))), ml.ml_empty(), pref)
        err = ml.ml_sub(ml.feval(g, x), ml.feval(gexact, x))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(err, ml.Inf), ml.ml_mtimes(ml.ml_mpower(5e2, mr), ml.eps))) and ml.ml_bool(ml.ml_eq(r, mr))), n, 2)
        ml_ = 1
        mr = 2
        f = testclass.make((lambda ml_=ml_, mr=mr: (lambda x: ml.ml_times(ml.ml_times(ml.exp(x), ml.ml_power(ml.ml_add(1, x), ml_)), ml.ml_power(ml.ml_sub(1, x), mr))))(), ml.ml_empty(), pref)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'extractBoundaryRoots', f)
        g = _out_0
        l = _out_1
        r = _out_2
        gexact = testclass.make((lambda x: ml.exp(x)), ml.ml_empty(), pref)
        err = ml.ml_sub(ml.feval(g, x), ml.feval(gexact, x))
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(err, ml.Inf), ml.ml_mtimes(ml.ml_mpower(1e2, ml.ml_add(ml_, mr)), ml.eps))) and ml.ml_bool(ml.ml_eq(l, ml_)))) and ml.ml_bool(ml.ml_eq(r, mr))), n, 3)
        ml_ = 1
        mr = 2
        f_op = (lambda ml_=ml_, mr=mr: (lambda x: ml.ml_times(ml.ml_times(ml.ml_add(ml.ml_add(ml.ml_power(x, 2), ml.exp(x)), ml.ml_mtimes(1j, ml.cos(ml.ml_mtimes(2, x)))), ml.ml_power(ml.ml_add(1, x), ml_)), ml.ml_power(ml.ml_sub(1, x), mr))))()
        f = testclass.make(f_op, ml.ml_empty(), pref)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'extractBoundaryRoots', f)
        g = _out_0
        l = _out_1
        r = _out_2
        gexact = testclass.make((lambda x: ml.ml_add(ml.ml_add(ml.ml_power(x, 2), ml.exp(x)), ml.ml_mtimes(1j, ml.cos(ml.ml_mtimes(2, x))))), ml.ml_empty(), pref)
        err = ml.ml_sub(ml.feval(g, x), ml.feval(gexact, x))
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(err, ml.Inf), ml.ml_mtimes(ml.ml_mpower(2e1, ml.ml_add(ml_, mr)), ml.eps))) and ml.ml_bool(ml.ml_eq(l, ml_)))) and ml.ml_bool(ml.ml_eq(r, mr))), n, 4)
        f = testclass.make((lambda x: ml.ml_rdivide(ml.sin(ml.ml_sub(1, x)), ml.ml_sub(1, x))), ml.ml_empty(), pref)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'extractBoundaryRoots', f)
        g = _out_0
        l = _out_1
        r = _out_2
        err = ml.ml_sub(ml.feval(g, x), ml.feval(f, x))
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.norm(err, ml.Inf), 0)) and ml.ml_bool(ml.ml_eq(l, 0)))) and ml.ml_bool(ml.ml_eq(r, 0))), n, 5)
        f = testclass.make((lambda x: ml.sin(ml.ml_sub(1, x))), ml.ml_empty(), pref)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'extractBoundaryRoots', f)
        g = _out_0
        l = _out_1
        r = _out_2
        gexact = testclass.make((lambda x: ml.ml_rdivide(ml.sin(ml.ml_sub(1, x)), ml.ml_sub(1, x))), ml.ml_empty(), pref)
        err = ml.ml_sub(ml.feval(g, x), ml.feval(gexact, x))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(err, ml.Inf), ml.ml_mtimes(1e2, ml.eps))) and ml.ml_bool(ml.ml_eq(r, 1))), n, 6)
        f_op = (lambda x: ml.ml_horzcat(ml.ml_times(ml.sin(x), ml.ml_power(ml.ml_sub(1, x), 2)), ml.ml_times(ml.ml_times(ml.cos(ml.ml_power(x, 2)), ml.ml_add(1, x)), ml.ml_sub(1, x))))
        f = testclass.make(f_op, ml.ml_empty(), pref)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'extractBoundaryRoots', f)
        g = _out_0
        l = _out_1
        r = _out_2
        gexact = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(ml.ml_power(x, 2)))), ml.ml_empty(), pref)
        err = ml.ml_sub(ml.feval(g, x), ml.feval(gexact, x))
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(err, ml.Inf), ml.ml_mtimes(ml.ml_mpower(1e2, 2), ml.eps))) and ml.ml_bool(ml.all(ml.ml_eq(l, ml.ml_horzcat(0, 1)))))) and ml.ml_bool(ml.all(ml.ml_eq(r, ml.ml_horzcat(2, 1))))), n, 7)
        ml_ = 1
        mr = 2
        f = testclass.make((lambda ml_=ml_, mr=mr: (lambda x: ml.ml_times(ml.ml_times(ml.exp(x), ml.ml_power(ml.ml_add(1, x), ml_)), ml.ml_power(ml.ml_sub(1, x), mr))))(), ml.ml_empty(), pref)
        g = ml.ml_dispatch('extractBoundaryRoots', f, ml.ml_vertcat(ml_, mr))
        gexact = testclass.make((lambda x: ml.exp(x)), ml.ml_empty(), pref)
        err = ml.ml_sub(ml.feval(g, x), ml.feval(gexact, x))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.Inf), ml.ml_mtimes(ml.ml_mpower(1e2, ml.ml_add(ml_, mr)), ml.eps)), n, 8)
        ml_ = 1
        mr = 2
        f = testclass.make((lambda ml_=ml_, mr=mr: (lambda x: ml.ml_times(ml.ml_times(ml.exp(x), ml.ml_power(ml.ml_add(1, x), ml_)), ml.ml_power(ml.ml_sub(1, x), mr))))(), ml.ml_empty(), pref)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'extractBoundaryRoots', f, ml.ml_vertcat(ml.ml_add(ml_, 1), ml.ml_add(mr, 2)))
        g = _out_0
        l = _out_1
        r = _out_2
        gexact = testclass.make((lambda x: ml.exp(x)), ml.ml_empty(), pref)
        err = ml.ml_sub(ml.feval(g, x), ml.feval(gexact, x))
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(err, ml.Inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.ml_mpower(1e1, ml.ml_add(ml_, mr))), ml.eps))) and ml.ml_bool(ml.ml_eq(l, ml_)))) and ml.ml_bool(ml.ml_eq(r, mr))), n, 9)
    return pass_
