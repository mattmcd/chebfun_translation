"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_complex.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_complex(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    pref = ml.ml_setfield(pref, 'splitting', 1)
    seedRNG(7681)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(1000, 1)), 1)
    f = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(1), 1), pref)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.complex(chebfun(), chebfun())), 1)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.complex(f, chebfun())), 2)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.complex(chebfun(), f)), 3)
    ref = chebfun(ml.cos, ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    imf = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    f = ml.complex(ref, imf)
    f_exact = (lambda x: ml.exp(ml.ml_mtimes(1j, x)))
    err = ml.ml_sub(ml.feval(f, xr), ml.ml_get(f_exact, xr))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', f)), ml.eps)), 4)
    ref = chebfun((lambda x: ml.ml_horzcat(ml.cos(x), ml.ml_neg(ml.sin(x)))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    imf = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    f = ml.complex(ref, imf)
    f_exact = (lambda x: ml.ml_horzcat(ml.exp(ml.ml_mtimes(1j, x)), ml.ml_mtimes(1j, ml.exp(ml.ml_mtimes(1j, x)))))
    err = ml.ml_sub(ml.feval(f, xr), ml.ml_get(f_exact, xr))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', f)), ml.eps)), 5)
    pass_ = ml.ml_set(pass_, ml.isequal(ref, ml.complex(ref)), 6)
    alpha = ml.ml_neg(0.194758928283640)
    f = ml.complex(ref, alpha)
    f_exact = (lambda alpha=alpha: (lambda x: ml.ml_add(ml.ml_horzcat(ml.cos(x), ml.ml_neg(ml.sin(x))), ml.ml_mtimes(alpha, 1j))))()
    err = ml.ml_sub(ml.feval(f, xr), ml.ml_get(f_exact, xr))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 7)
    f = ml.complex(alpha, imf)
    f_exact = (lambda alpha=alpha: (lambda x: ml.ml_add(alpha, ml.ml_mtimes(1j, ml.ml_horzcat(ml.sin(x), ml.cos(x))))))()
    err = ml.ml_sub(ml.feval(f, xr), ml.ml_get(f_exact, xr))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', f)), ml.eps)), 8)
    f = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(1), 1))
    g = chebfun((lambda x: ml.exp(ml.ml_mtimes(1j, x))), ml.ml_horzcat(ml.ml_neg(1), 1))
    try:
        h = ml.complex(g, f)
        pass_ = ml.ml_set(pass_, ml.false, 9)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:complex:AisNotReal'), 9)
    try:
        h = ml.complex(f, g)
        pass_ = ml.ml_set(pass_, ml.false, 10)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:complex:BisNotReal'), 10)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    pow = ml.ml_neg(1.64)
    f = chebfun((lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.cos(x), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow))))(), dom, 'exps', ml.ml_horzcat(pow, 0), 'splitting', 'on')
    g = chebfun((lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.sin(x), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow))))(), dom, 'exps', ml.ml_horzcat(pow, 0), 'splitting', 'on')
    h = ml.complex(f, g)
    op = (lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.exp(ml.ml_mtimes(1j, x)), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow))))()
    domCheck = ml.ml_horzcat(ml.ml_add(ml.ml_get(dom, 1), 0.1), ml.ml_sub(ml.ml_get(dom, 2), 0.1))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    vals_h = ml.feval(h, x)
    vals_exact = ml.feval(op, x)
    err = ml.ml_sub(vals_h, vals_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.norm(vals_exact, ml.inf))), 11)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    domCheck = ml.ml_horzcat(ml.ml_neg(1e6), ml.ml_mtimes(ml.ml_neg(3), ml.pi))
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    opf = (lambda x: ml.ml_times(x, ml.exp(x)))
    opg = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(x)), x))
    oph = (lambda x: ml.ml_add(ml.ml_times(x, ml.exp(x)), ml.ml_rdivide(ml.ml_mtimes(1j, ml.ml_sub(1, ml.exp(x))), x)))
    f = chebfun(opf, dom)
    g = chebfun(opg, dom)
    h = ml.complex(f, g)
    hVals = ml.feval(h, x)
    hExact = ml.ml_get(oph, x)
    err = ml.ml_sub(hVals, hExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', h))), 12)
    return pass_
