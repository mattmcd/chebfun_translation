"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_inv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_inv(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    algoList = ml.ml_cell(('roots', 'newton', 'bisection', 'regulafalsi', 'illinois', 'brent'))
    for k in ml.ml_iter(ml.ml_colon(1, 6)):
        x = chebfun('x')
        f = ml.sin(x)
        g = chebfun((lambda x: ml.asin(x)), ml.ml_horzcat(ml.sin(ml.ml_neg(1)), ml.sin(1)))
        f_inv = ml.inv(f, pref, 'algorithm', ml.ml_cell_get(algoList, k))
        tol = ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.ml_dispatch('vscale', f_inv))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, f_inv), ml.inf), tol), k, 1)
        g = ml.inv(f_inv, 'algorithm', ml.ml_cell_get(algoList, k))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'tweakDomain', f, g, 2e-15)
        f = _out_0
        g = _out_1
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g), ml.inf), tol), k, 2)
        x = chebfun('x')
        f = chebfun((lambda x: sausagemap(x)))
        f_inv = ml.inv(f, pref, 'algorithm', ml.ml_cell_get(algoList, k))
        tol = ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.ml_dispatch('vscale', f_inv))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.norm(ml.ml_sub(ml.ml_get(f, f_inv), x), ml.inf), ml.norm(ml.ml_sub(ml.ml_get(f_inv, f), x), ml.inf)), tol), k, 3)
        f = chebfun(ml.exp)
        f_inv = ml.inv(f, pref, 'algorithm', ml.ml_cell_get(algoList, k), 'monocheck', 'on', 'rangecheck', 'on')
        tol = ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.ml_dispatch('vscale', f_inv))
        xx = ml.linspace(ml.ml_get(ml.ml_getfield(f_inv, 'domain', False), 1), ml.ml_get(ml.ml_getfield(f_inv, 'domain', False), ml.ml_end(ml.ml_getfield(f_inv, 'domain', False), 0, 1)), 20)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, ml.ml_get(f_inv, xx)), xx), ml.inf), tol), k, 4)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(ml.ml_getfield(f_inv, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f_inv, 'domain', False), 0, 1))), ml.exp(ml.ml_horzcat(ml.ml_neg(1), 1)))), ml.ml_mtimes(10, ml.eps))), k, 5)
    try:
        f = chebfun((lambda x: ml.ml_power(x, 2)))
        f_inv = ml.inv(f, pref, 'splitting', 'on', 'monocheck', 'on')
        pass_ = ml.ml_set(pass_, ml.false, ml.ML_COLON, 6)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        if ml.ml_bool(ml.strcmpi(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:inv:doMonoCheck:notMonotonic')):
            pass_ = ml.ml_set(pass_, ml.true, ml.ML_COLON, 6)
        else:
            pass_ = ml.ml_set(pass_, ml.false, ml.ML_COLON, 6)
    x = chebfun('x')
    f = ml.ml_add(ml.ml_add(x, ml.ml_mtimes(0.5, ml.abs(x))), ml.ml_mtimes(0.6, ml.sign(ml.ml_sub(x, 0.5))))
    g = ml.inv(f)
    xx = ml.linspace(ml.ml_get(ml.ml_getfield(f, 'domain', False), 1), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)), 10)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, ml.ml_get(f, xx)), xx), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), ml.ML_COLON, 7)
    x = chebfun('x')
    f = ml.ml_neg(ml.sin(x))
    g = ml.inv(f)
    xx = ml.linspace(ml.ml_get(ml.ml_getfield(f, 'domain', False), 1), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)), 10)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, ml.ml_get(f, xx)), xx), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', g)), ml.eps)), ml.ML_COLON, 8)
    return pass_

def sausagemap(s: Any = _UNSET, d: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (s, d) if _a is not _UNSET])
    g = ml.ml_empty()
    c = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        d = 9
    c = ml.zeros(1, ml.ml_add(d, 1))
    c = ml.ml_set(c, ml.ml_rdivide(ml.ml_horzcat(1, ml.ml_rdivide(ml.cumprod(ml.ml_colon(1, ml.ml_sub(d, 2), 2)), ml.cumprod(ml.ml_colon(2, ml.ml_sub(d, 1), 2)))), ml.ml_colon(1, d, 2)), ml.ml_colon(d, 1, ml.ml_neg(2)))
    c = ml.ml_mrdivide(c, ml.sum(c))
    g = ml.polyval(c, s)
    cp = ml.ml_times(ml.ml_get(c, ml.ml_colon(1, d)), ml.ml_colon(d, 1, ml.ml_neg(1)))
    return g
