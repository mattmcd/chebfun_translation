"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_constructor_inputs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor_inputs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    p = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(6178)
    xx = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    try:
        f = chebfun((lambda x: ml.ml_mpower(x, 2)), pref, 'vectorize')
        pass_ = ml.ml_set(pass_, ml.true, 1)
    except Exception:
        pass_ = ml.ml_set(pass_, ml.false, 1)
    f = chebfun((lambda x: ml.sin(x)), pref, 5)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1)), 5), 2)
    f = chebfun((lambda x: ml.abs(x)), 'splitting', 'on')
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(ml.ml_getfield(f, 'funs')), ml.ml_horzcat(1, 2))), 3)
    f = chebfun((lambda x: ml.sign(x)), ml.ml_horzcat(0, 1), 'extrapolate', 'on')
    pass_ = ml.ml_set(pass_, ml.get(f, 'ishappy'), 4)
    f = chebfun(ml.ml_cell((0, 1, 2, 3, 4, 5)), ml.ml_horzcat(0, 1, 2, 3, 4, 5, 6))
    g = chebfun(ml.ml_getfield(f, 'funs'))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(g, 'funs')), ml.ml_horzcat(1, 6)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(g, 'domain'), ml.ml_colon(0, 6))))), 5)
    f = chebfun(ml.ml_cell((ml.ml_horzcat(0, 1), ml.ml_horzcat(2, 3), ml.ml_horzcat(4, 5))), ml.ml_horzcat(0, 1, 2, 3))
    g = chebfun(ml.ml_getfield(f, 'funs'))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(g, 'funs')), ml.ml_horzcat(1, 3)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(g, 'domain'), ml.ml_colon(0, 3))))), 6)
    f = chebfun(ml.sin, 10)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(f, 'funs')), 1)) and ml.ml_bool(ml.ml_eq(ml.size(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 1), 10))), 7)
    f = chebfun(ml.rand(10, 3), 'equi')
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(f, 'funs')), 1)) and ml.ml_bool(ml.ml_gt(ml.size(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 1), 10))), 8)
    f = chebfun(ml.ml_vertcat(1, 2, 3), 'coeffs')
    pass_ = ml.ml_set(pass_, ml.isequal(ml.ml_getfield(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 'onefun'), 'coeffs'), ml.ml_vertcat(1, 2, 3)), 9)
    f1 = chebfun((lambda x: x), 'chebkind', '1st')
    f3 = chebfun((lambda x: x), 'chebkind', 1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isa(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(f1, 'funs', False), 1), 'onefun'), 'chebtech1')) and ml.ml_bool(ml.isa(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(f3, 'funs', False), 1), 'onefun'), 'chebtech1'))), 10)
    f = chebfun('1')
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.feval(f, ml.linspace(ml.ml_neg(1), 1, 10)), 1)), 11)
    f = chebfun(ml.abs, 'trunc', 10, 'splitting', 'on')
    c = ml.get(f, 'coeffs')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_neg(4), 63), ml.pi), ml.ml_get(c, 9))), ml.ml_mtimes(10, ml.eps)), 12)
    f = chebfun(ml.ml_cell(('x', 'x-1')), ml.ml_horzcat(0, 1, 2))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, ml.ml_horzcat(0.5, 1.5)), 0.5)), ml.eps), 13)
    x = chebfun('x', ml.ml_horzcat(0, 5))
    f = chebfun(x)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(domain(f), ml.ml_horzcat(0, 5))), 13)
    f = chebfun(x, ml.ml_horzcat(0, 2))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(domain(f), ml.ml_horzcat(0, 2))), 14)
    f = chebfun(chebfun(ml.ml_cell(('x', 'x')), ml.ml_horzcat(ml.ml_neg(1), 0, 1)))
    x = ml.ml_horzcat(ml.ml_neg(0.5), 0.5)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(f, 'funs')), 1)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), x)), ml.eps))), 15)
    f_op = (lambda x: ml.ml_add(ml.ml_sub(ml.ml_neg(x), ml.ml_power(x, 2)), ml.exp(ml.ml_neg(ml.ml_power(ml.ml_mtimes(50, ml.ml_sub(x, 0.5)), 4)))))
    f1 = chebfun(f_op, 'minSamples', 17)
    err1 = ml.norm(ml.ml_sub(ml.feval(f1, xx), ml.ml_get(f_op, xx)), ml.inf)
    f2 = chebfun(f_op, 'minSamples', 33)
    err2 = ml.norm(ml.ml_sub(ml.feval(f2, xx), ml.ml_get(f_op, xx)), ml.inf)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_gt(err1, 1e-3)) and ml.ml_bool(ml.ml_lt(err2, ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', f2)), ml.eps)))), 16)
    f_op = (lambda x: ml.sin(ml.ml_mtimes(200, x)))
    f = chebfun(f_op, 'resampling', 'on')
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('ishappy', f), 17)
    warnstate = ml.warning('off', 'CHEBFUN:CHEBFUN:constructor:notResolved')
    f = chebfun(f_op, 'maxdegree', 129, 'tech', chebtech2)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ml.ml_dispatch('ishappy', f))) and ml.ml_bool(ml.ml_eq(ml.length(f), 129))), 18)
    ml.warning(warnstate)
    f = chebfun(f_op, 'splitting', 'on', 'splitdegree', 65)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_dispatch('ishappy', f)) and ml.ml_bool(ml.all(ml.cellfun((lambda fk: ml.ml_le(ml.length(fk), 65)), ml.ml_getfield(f, 'funs'))))), 19)
    warnstate = ml.warning('off', 'CHEBFUN:CHEBFUN:constructor:funNotResolved')
    f = chebfun(f_op, 'splitting', 'on', 'splitLength', 65, 'splitMaxLength', 200)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ml.ml_dispatch('ishappy', f))) and ml.ml_bool(ml.ml_le(ml.length(f), ml.ml_mtimes(65, 4)))), 20)
    ml.warning(warnstate)
    p = pref
    p = ml.ml_setfield(p, 'tech', chebtech1)
    f = chebfun((lambda x: ml.ml_rdivide(1, x)), ml.ml_horzcat(0, 1), 'exps', ml.ml_horzcat(ml.ml_neg(1), 0), p)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.get(f, 'ishappy')) and ml.ml_bool(ml.isa(ml.ml_getfield(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 'onefun'), 'smoothPart'), 'chebtech1'))), 21)
    f = chebfun((lambda x: ml.ml_rdivide(1, x)), ml.ml_horzcat(0, 1), p, 'exps', ml.ml_horzcat(ml.ml_neg(1), 0))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.get(f, 'ishappy')) and ml.ml_bool(ml.isa(ml.ml_getfield(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 'onefun'), 'smoothPart'), 'chebtech1'))), 22)
    p = ml.struct()
    p = ml.ml_setfield(p, 'tech', chebtech1)
    f = chebfun((lambda x: ml.ml_rdivide(1, x)), ml.ml_horzcat(0, 1), 'exps', ml.ml_horzcat(ml.ml_neg(1), 0), p)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.get(f, 'ishappy')) and ml.ml_bool(ml.isa(ml.ml_getfield(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 'onefun'), 'smoothPart'), 'chebtech1'))), 23)
    f = chebfun((lambda x: ml.ml_rdivide(1, x)), ml.ml_horzcat(0, 1), p, 'exps', ml.ml_horzcat(ml.ml_neg(1), 0))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.get(f, 'ishappy')) and ml.ml_bool(ml.isa(ml.ml_getfield(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 'onefun'), 'smoothPart'), 'chebtech1'))), 24)
    try:
        f = chebfun((lambda x: ml.ml_horzcat(ml.ml_mpower(x, 2), ml.ml_mtimes(ml.sin(x), ml.cos(x)))), pref, 'vectorize')
        pass_ = ml.ml_set(pass_, ml.true, 25)
    except Exception:
        pass_ = ml.ml_set(pass_, ml.false, 25)
    f = chebfun(ml.sin)
    g = chebfun(ml.sin, 'eps', 1e-6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.length(g), ml.length(f)), 26)
    c = ml.ml_transpose(ml.ml_colon(1, 5))
    try:
        chebfun(c, 'coeffs', 'chebkind', 1)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmpi(ml.ml_getfield(ME, 'message'), ml.ml_horzcat(" 'coeffs' and 'chebkind' ", 'should not be specified simultaneously.')), 27)
    try:
        chebfun(c, 'chebkind', 2, 'coeffs')
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmpi(ml.ml_getfield(ME, 'message'), ml.ml_horzcat(" 'coeffs' and 'chebkind' ", 'should not be specified simultaneously.')), 28)
    f = ml.ml_ctranspose(chebfun((lambda x: ml.cos(ml.ml_mtimes(ml.pi, x)))))
    g = chebfun(f)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(g, 'isTransposed'), 0), 29)
    return pass_
