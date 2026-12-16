"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_mat2cell.m via matlab-backends (NumPy)."""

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

def test_mat2cell(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    FF = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(7681)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(1000, 1)), 1)
    C = ml.mat2cell(chebfun())
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(ml.size(C), ml.ml_horzcat(1, 1))) and ml.ml_bool(ml.isempty(ml.ml_cell_get(C, 1)))), 1, 1)
    pass_ = ml.ml_set(pass_, 1, 2, 1)
    FF = ml.ml_cell_set(FF, chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref), 1)
    FF = ml.ml_cell_set(FF, quasimatrix((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref), 2)
    for k in ml.ml_iter(ml.ml_colon(1, 2)):
        F = ml.ml_cell_get(FF, k)
        f = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(1), 1), pref)
        g = chebfun(ml.cos, ml.ml_horzcat(ml.ml_neg(1), 1), pref)
        h = chebfun(ml.exp, ml.ml_horzcat(ml.ml_neg(1), 1), pref)
        fg = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), pref)
        C = ml.mat2cell(F)
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isequal(ml.size(C), ml.ml_horzcat(1, 3))) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(C, 1), 2), 1)))) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(C, 2), 2), 1)))) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(C, 3), 2), 1))), k, 2)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(ml.ml_cell_get(C, 1), xr), ml.feval(f, xr)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ml.ml_cell_get(C, 1))), ml.eps)), k, 3)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(ml.ml_cell_get(C, 2), xr), ml.feval(g, xr)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ml.ml_cell_get(C, 2))), ml.eps)), k, 4)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(ml.ml_cell_get(C, 3), xr), ml.feval(h, xr)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ml.ml_cell_get(C, 3))), ml.eps)), k, 5)
        C = ml.mat2cell(F, ml.ml_horzcat(2, 1))
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isequal(ml.size(C), ml.ml_horzcat(1, 2))) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(C, 1), 2), 2)))) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(C, 2), 2), 1))), k, 6)
        err = ml.ml_sub(ml.feval(ml.ml_cell_get(C, 1), xr), ml.feval(fg, xr))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ml.ml_cell_get(C, 1))), ml.eps))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(ml.ml_cell_get(C, 2), xr), ml.feval(h, xr)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ml.ml_cell_get(C, 2))), ml.eps)))), k, 7)
        C = ml.mat2cell(F, 1, ml.ml_horzcat(2, 1))
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isequal(ml.size(C), ml.ml_horzcat(1, 2))) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(C, 1), 2), 2)))) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(C, 2), 2), 1))), k, 8)
        err = ml.ml_sub(ml.feval(ml.ml_cell_get(C, 1), xr), ml.feval(fg, xr))
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ml.ml_cell_get(C, 1))), ml.eps))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(ml.ml_cell_get(C, 2), xr), ml.feval(h, xr)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ml.ml_cell_get(C, 2))), ml.eps)))), k, 9)
        Ft = ml.ml_transpose(F)
        ft = ml.ml_transpose(f)
        gt = ml.ml_transpose(g)
        ht = ml.ml_transpose(h)
        fgt = ml.ml_transpose(fg)
        C = ml.mat2cell(Ft)
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isequal(ml.size(C), ml.ml_horzcat(3, 1))) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(C, 1), 1), 1)))) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(C, 2), 1), 1)))) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(C, 3), 1), 1))), k, 10)
        C = ml.mat2cell(Ft, ml.ml_horzcat(2, 1))
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isequal(ml.size(C), ml.ml_horzcat(2, 1))) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(C, 1), 1), 2)))) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(C, 2), 1), 1))), k, 11)
        C = ml.mat2cell(Ft, ml.ml_horzcat(2, 1), 1)
        pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isequal(ml.size(C), ml.ml_horzcat(2, 1))) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(C, 1), 1), 2)))) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(C, 2), 1), 1))), k, 12)
        try:
            C = ml.mat2cell(F, 'bad', ml.ml_horzcat(2, 1))
            pass_ = ml.ml_set(pass_, ml.false, k, 13)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:mat2cell:size'), k, 13)
        try:
            C = ml.mat2cell(F, 2, ml.ml_horzcat(2, 1))
            pass_ = ml.ml_set(pass_, ml.false, k, 14)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:mat2cell:size'), k, 14)
        try:
            C = ml.mat2cell(F, 1, ml.ml_horzcat(2, 2))
            pass_ = ml.ml_set(pass_, ml.false, k, 15)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:mat2cell:size'), k, 15)
        try:
            C = ml.mat2cell(Ft, ml.ml_horzcat(2, 1), 2)
            pass_ = ml.ml_set(pass_, ml.false, k, 16)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:mat2cell:size'), k, 16)
        try:
            C = ml.mat2cell(Ft, ml.ml_horzcat(2, 2), 1)
            pass_ = ml.ml_set(pass_, ml.false, k, 17)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:mat2cell:size'), k, 17)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    domCheck = ml.ml_horzcat(ml.ml_neg(1e6), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)))
    opg = (lambda x: ml.exp(x))
    oph = (lambda x: ml.ml_horzcat(ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x)))
    myfun = ml.ml_cell((chebfun, quasimatrix))
    for k in ml.ml_iter(ml.ml_colon(1, 2)):
        f = ml.ml_get(ml.ml_cell_get(myfun, k), op, dom)
        F = ml.mat2cell(f, 1, ml.ml_horzcat(1, 2))
        F1Vals = ml.feval(ml.ml_cell_get(F, 1), x)
        F2Vals = ml.feval(ml.ml_cell_get(F, 2), x)
        F1Exact = ml.ml_get(opg, x)
        F2Exact = ml.ml_get(oph, x)
        err1 = ml.ml_sub(F1Vals, F1Exact)
        err2 = ml.ml_sub(F2Vals, F2Exact)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_vertcat(err1, ml.ml_get(err2, ml.ML_COLON)), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.eps, ml.get(f, 'vscale'))))), k, 18)
    return pass_
