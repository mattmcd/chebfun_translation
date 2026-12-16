"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_norm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_norm(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(chebfun()), 0), 1)
    f = chebfun(ml.ml_cell(((lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), 1j), x))), ml.exp, ml.exp)), ml.ml_horzcat(ml.ml_neg(1), 0, 0.5, 1), pref)
    normf_2 = ml.sqrt(ml.ml_add(1, ml.ml_mrdivide(ml.ml_sub(ml.exp(2), 1), 2)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f), normf_2)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f, 2), normf_2)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f, 'fro'), normf_2)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f, 1), ml.exp(1))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 5)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, f, ml.inf)
    maxVal = _out_0
    maxLoc = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(maxVal, ml.exp(1))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(f, maxLoc), ml.exp(1))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), 6)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, f, ml.ml_neg(ml.inf))
    minVal = _out_0
    minLoc = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(minVal, 1)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.abs(ml.feval(f, minLoc)), 1)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), 7)
    g = chebfun((lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(ml.ml_sub(x, 0.1), 2)))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, g, ml.inf)
    maxVal = _out_0
    maxLoc = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(maxVal, 1)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(g, maxLoc), 1)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)))), 8)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, f, 1)
    normVal = _out_0
    col = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(col, 3)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(normVal, ml.ml_sub(ml.exp(1), ml.exp(ml.ml_neg(1))))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), 9)
    U = chebfun((lambda x: ml.ml_horzcat(ml.ml_add(1, ml.ml_mtimes(0, x)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), x)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), 2), x)))), ml.ml_horzcat(0, 1), pref)
    S = ml.diag(ml.ml_vertcat(ml.pi, ml.exp(1), 1))
    V = ml.ml_vertcat(ml.ml_horzcat(ml.ml_mrdivide(1, ml.sqrt(2)), ml.ml_mrdivide(ml.ml_neg(1), ml.sqrt(2)), 0), ml.ml_horzcat(ml.ml_mrdivide(1, ml.sqrt(2)), ml.ml_mrdivide(1, ml.sqrt(2)), 0), ml.ml_horzcat(0, 0, 1))
    h = ml.ml_mtimes(ml.ml_mtimes(U, S), ml.ml_ctranspose(V))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(h, 2), ml.pi)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', h)), ml.eps)), 10)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f), 2.372100421113536830)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 11)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f, 'fro'), 2.372100421113536830)), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 12)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, f, ml.inf)
    normVal = _out_0
    loc = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(loc, 1)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(normVal, ml.ml_add(ml.ml_add(ml.exp(1), ml.sin(1)), ml.cos(1)))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), 13)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, f, ml.ml_neg(ml.inf))
    normVal = _out_0
    loc = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(loc, ml.ml_neg(1))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(normVal, ml.ml_add(ml.ml_add(ml.exp(ml.ml_neg(1)), ml.sin(1)), ml.cos(1)))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), 14)
    try:
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, g, 1)
        x = _out_0
        y = _out_1
        pass_ = ml.ml_set(pass_, ml.false, 15)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:norm:argout'), 15)
    try:
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, g, 2)
        x = _out_0
        y = _out_1
        pass_ = ml.ml_set(pass_, ml.false, 16)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:norm:argout'), 16)
    try:
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, g, 0.4)
        x = _out_0
        y = _out_1
        pass_ = ml.ml_set(pass_, ml.false, 17)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:norm:argout'), 17)
    try:
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, g, 'bad')
        x = _out_0
        y = _out_1
        pass_ = ml.ml_set(pass_, ml.false, 18)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:norm:unknownNorm'), 18)
    try:
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, f, 2)
        x = _out_0
        y = _out_1
        pass_ = ml.ml_set(pass_, ml.false, 19)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:norm:argout'), 19)
    try:
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, f, 'fro')
        x = _out_0
        y = _out_1
        pass_ = ml.ml_set(pass_, ml.false, 20)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:norm:argout'), 20)
    try:
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, f, 'bad')
        x = _out_0
        y = _out_1
        pass_ = ml.ml_set(pass_, ml.false, 21)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:norm:unknownNorm'), 21)
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(50, x))), 'splitting', 'on')
    p = ml.norm(f, 3)
    p_exact = 0.9484869030456855
    err = ml.ml_sub(p, p_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.ml_dispatch('vscale', f)), ml.eps)), 22)
    f = chebfun((lambda x: ml.ml_times(ml.sin(ml.ml_mtimes(100, x)), ml.ml_power(ml.ml_add(x, 1), 0.6))), 'exps', ml.ml_horzcat(0.6, 0), 'splitting', 'on')
    p2 = ml.norm(f, 2)
    p2_exact = 1.02434346249849423
    err = ml.ml_sub(p2, p2_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.ml_dispatch('vscale', f)), ml.eps)), 23)
    p1 = ml.norm(f, 1)
    p1_exact = 1.20927413792339491
    err = ml.ml_sub(p1, p1_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e7, ml.ml_dispatch('vscale', f)), ml.eps)), 24)
    f = chebfun((lambda x: ml.ml_times(ml.sin(x), ml.ml_power(ml.ml_sub(1, x), 0.6))), 'exps', ml.ml_horzcat(0, 0.6), 'splitting', 'on')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, f, ml.Inf)
    normF = _out_0
    normLoc = _out_1
    p_exact = ml.ml_horzcat(1.275431511911148, ml.ml_neg(1))
    err = ml.ml_sub(ml.ml_horzcat(normF, normLoc), p_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.ml_dispatch('vscale', f)), ml.eps)), 25)
    f = chebfun((lambda x: ml.ml_times(ml.sin(ml.ml_add(x, 1.1)), ml.ml_power(ml.ml_add(x, 1), 0.8))), 'exps', ml.ml_horzcat(0.8, 0), 'splitting', 'on')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, f, ml.ml_neg(ml.Inf))
    normF = _out_0
    normLoc = _out_1
    p_exact = ml.ml_horzcat(0, ml.ml_neg(1))
    err = ml.ml_sub(ml.ml_horzcat(normF, normLoc), p_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.ml_dispatch('vscale', f)), ml.eps)), 26)
    dom = ml.ml_horzcat(1, ml.Inf)
    op = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(x))), x))
    f = chebfun(op, dom)
    p = ml.norm(f)
    pExact = 0.860548225417173
    err = ml.ml_sub(p, pExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(err), ml.ml_mtimes(ml.ml_mtimes(1e7, ml.eps), ml.ml_dispatch('vscale', f))), 27)
    op = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(x))), ml.ml_power(x, 2)))
    f = chebfun(op, dom)
    p = ml.norm(f, 1)
    pExact = 0.851504493224078
    err = ml.ml_sub(p, pExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(err), ml.ml_mtimes(ml.ml_mtimes(1e6, ml.eps), ml.ml_dispatch('vscale', f))), 28)
    op = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(x))), x))
    f = chebfun(op, dom)
    p = ml.norm(f, 3)
    pExact = 0.631964633132246
    err = ml.ml_sub(p, pExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(err), ml.ml_mtimes(ml.ml_mtimes(1e6, ml.eps), ml.ml_dispatch('vscale', f))), 29)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, f, ml.Inf)
    normF = _out_0
    normLoc = _out_1
    p_exact = ml.ml_horzcat(ml.ml_get(op, 1), 1)
    err = ml.ml_sub(ml.ml_horzcat(normF, normLoc), p_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)), 30)
    op = (lambda x: ml.ml_rdivide(1, x))
    f = chebfun(op, dom)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.norm, f, ml.ml_neg(ml.Inf))
    normF = _out_0
    normLoc = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(normF), ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps))) and ml.ml_bool(ml.ml_eq(normLoc, ml.Inf))), 31)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_neg(1))
    op = (lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), ml.ml_power(x, 2))))
    f = chebfun(op, dom)
    p = ml.norm(ml.ml_cell_get(f, ml.ml_neg(1000), ml.ml_neg(1)), 1)
    pExact = 0.851504493224078
    err = ml.ml_sub(p, pExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(err), 1e-2), 32)
    f = chebfun((lambda x: ml.ml_rdivide(ml.cos(x), ml.ml_add(1e5, ml.ml_power(ml.ml_sub(x, 30), 6)))), ml.ml_horzcat(0, ml.inf))
    ml.warning('off', 'CHEBFUN:UNBNDFUN:sum:slowdecay')
    I = ml.norm(f)
    ml.warning('on', 'CHEBFUN:UNBNDFUN:sum:slowdecay')
    Iexact = 2.4419616835794597e-5
    err = ml.abs(ml.ml_sub(I, Iexact))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(1e9, ml.ml_dispatch('vscale', f)), ml.eps)), 33)
    f = chebfun((lambda x: ml.exp(ml.ml_neg(ml.ml_power(ml.ml_horzcat(x, x), 2)))), ml.ml_horzcat(0, ml.Inf))
    I = ml.norm(f)
    I_exact = 1.119515134920248
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(I, I_exact), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.eps), ml.get(f, 'vscale'))), 34)
    return pass_
