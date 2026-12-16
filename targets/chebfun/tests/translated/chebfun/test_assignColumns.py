"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_assignColumns.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
quasimatrix = LazySymbol('chebfun_target.translated.quasimatrix', 'quasimatrix')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_assignColumns(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    xx = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    funlist = ml.ml_cell((chebfun, quasimatrix))
    for k in ml.ml_iter(ml.ml_colon(1, 2)):
        myfun = ml.ml_cell_get(funlist, k)
        seedRNG(6178)
        x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(10, 1)), 1)
        f = ml.ml_get(myfun, (lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
        g = ml.ml_get(myfun, (lambda x: x), ml.ml_horzcat(ml.ml_neg(1), 1), pref)
        h = ml.ml_dispatch('assignColumns', f, 1, g)
        h_exact = (lambda x: ml.ml_horzcat(x, ml.cos(x), ml.exp(x)))
        err = ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), k, 1)
        h = ml.ml_dispatch('assignColumns', f, 3, g)
        h_exact = (lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), x))
        err = ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), k, 2)
        g = ml.ml_get(myfun, (lambda x: ml.ml_horzcat(x, ml.ml_power(x, 2))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
        h = ml.ml_dispatch('assignColumns', f, ml.ml_horzcat(3, 1), g)
        h_exact = (lambda x: ml.ml_horzcat(ml.ml_power(x, 2), ml.cos(x), x))
        err = ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), k, 3)
        h = ml.ml_dispatch('assignColumns', f, ml.ml_horzcat(2, 2), g)
        h_exact = (lambda x: ml.ml_horzcat(ml.sin(x), ml.ml_power(x, 2), ml.exp(x)))
        err = ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), k, 4)
        g = ml.ml_get(myfun, (lambda x: ml.ml_horzcat(x, ml.ml_power(x, 2), ml.ml_power(x, 3))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.5, 1), pref)
        h = ml.ml_dispatch('assignColumns', f, ml.ml_horzcat(1, 2, 3), g)
        h_exact = (lambda x: ml.ml_horzcat(x, ml.ml_power(x, 2), ml.ml_power(x, 3)))
        err = ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), k, 5)
        hc = ml.ml_dispatch('assignColumns', f, ':', g)
        pass_ = ml.ml_set(pass_, ml.isequal(hc, h), k, 6)
        h = ml.ml_dispatch('assignColumns', f, ml.ml_horzcat(2, 1), ml.ml_horzcat(ml.ml_neg(0.5), 0.5))
        h_exact = (lambda x: ml.ml_horzcat(ml.ml_add(0.5, ml.ml_mtimes(0, x)), ml.ml_add(ml.ml_neg(0.5), ml.ml_mtimes(0, x)), ml.exp(x)))
        err = ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), k, 7)
        h = ml.ml_dispatch('assignColumns', ml.ml_transpose(f), ml.ml_horzcat(2, 1), ml.ml_vertcat(ml.ml_neg(0.5), 0.5))
        h_exact = (lambda x: ml.ml_transpose(ml.ml_horzcat(ml.ml_add(0.5, ml.ml_mtimes(0, x)), ml.ml_add(ml.ml_neg(0.5), ml.ml_mtimes(0, x)), ml.exp(x))))
        err = ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), k, 8)
        try:
            h = ml.ml_dispatch('assignColumns', f, ml.ml_horzcat(1, 2, 3), ml.ml_transpose(g))
            pass_ = ml.ml_set(pass_, ml.false, k, 9)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:assignColumns:numCols'), k, 9)
        try:
            h = ml.ml_dispatch('assignColumns', f, ml.ml_horzcat(1, 2), g)
            pass_ = ml.ml_set(pass_, ml.false, k, 10)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:assignColumns:numCols'), k, 10)
        try:
            g2 = ml.ml_get(myfun, (lambda x: ml.ml_horzcat(x, ml.ml_power(x, 2), ml.ml_power(x, 3))), ml.ml_horzcat(0, 1), pref)
            h = ml.ml_dispatch('assignColumns', f, ml.ml_horzcat(1, 2, 3), g2)
            pass_ = ml.ml_set(pass_, ml.false, k, 11)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:assignColumns:domain'), k, 11)
        h = ml.ml_dispatch('assignColumns', f, ml.ml_horzcat(1, 2, 4), g)
        h_exact = (lambda x: ml.ml_horzcat(x, ml.ml_power(x, 2), ml.exp(x), ml.ml_power(x, 3)))
        err = ml.ml_sub(ml.feval(h, x), ml.ml_get(h_exact, x))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), k, 12)
        dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
        domCheck = ml.ml_horzcat(ml.ml_neg(1e6), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
        x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
        op = (lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)))
        opg = (lambda x: ml.exp(ml.ml_neg(ml.ml_power(x, 2))))
        oph = (lambda x: ml.ml_horzcat(ml.exp(x), ml.exp(ml.ml_neg(ml.ml_power(x, 2))), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)))
        f = ml.ml_get(myfun, op, dom)
        g = ml.ml_get(myfun, opg, dom)
        h = ml.ml_dispatch('assignColumns', f, 2, g)
        err = ml.ml_sub(ml.feval(h, x), ml.ml_get(oph, x))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', h)), ml.eps)), k, 13)
        x = chebfun('x')
        xx = ml.ml_horzcat(x, ml.ml_mtimes(2, x))
        if ml.ml_bool(ml.ml_eq(k, 2)):
            xx = ml.ml_dispatch('cheb2quasi', xx)
        xx = ml.ml_set(xx, ml.ml_empty(), ml.ML_COLON, 2)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.ml_dispatch('numColumns', xx), 1)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(x, xx)), ml.eps))), k, 14)
        x = chebfun('x')
        xx = ml.ml_horzcat(x, ml.ml_mtimes(2, ml.abs(x)))
        if ml.ml_bool(ml.ml_eq(k, 1)):
            xx = ml.ml_dispatch('quasi2cheb', xx)
        xx = ml.ml_set(xx, ml.ml_empty(), ml.ML_COLON, 2)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.ml_dispatch('numColumns', xx), 1)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(x, xx)), ml.eps))), k, 15)
    return pass_
