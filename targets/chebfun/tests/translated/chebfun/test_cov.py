"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_cov.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cov(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    pass_ = ml.ml_set(pass_, ml.isnan(ml.ml_dispatch('cov', chebfun())), 1)
    f = chebfun(ml.ml_cell(((lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), 1j), x))), ml.exp, ml.exp)), ml.ml_horzcat(ml.ml_neg(1), 0, 0.5, 1), pref)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.ml_dispatch('cov', f), ml.var(f)), 2)
    ft = ml.ml_transpose(f)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.ml_dispatch('cov', ft), ml.var(ft)), 3)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    css = ml.ml_mrdivide(ml.ml_sub(1, ml.ml_mrdivide(ml.sin(2), 2)), 2)
    csc = 0
    cse = ml.ml_mrdivide(ml.ml_add(ml.ml_add(ml.sin(1), ml.cos(1)), ml.ml_mtimes(ml.exp(2), ml.ml_sub(ml.sin(1), ml.cos(1)))), ml.ml_mtimes(4, ml.exp(1)))
    ccc = ml.ml_sub(ml.ml_mrdivide(ml.ml_add(1, ml.ml_mtimes(ml.sin(1), ml.cos(1))), 2), ml.ml_mpower(ml.sin(1), 2))
    cce = ml.ml_sub(ml.ml_mrdivide(ml.ml_add(ml.ml_sub(ml.sin(1), ml.cos(1)), ml.ml_mtimes(ml.exp(2), ml.ml_add(ml.sin(1), ml.cos(1)))), ml.ml_mtimes(4, ml.exp(1))), ml.ml_mrdivide(ml.ml_mtimes(ml.sin(1), ml.ml_sub(ml.exp(1), ml.exp(ml.ml_neg(1)))), 2))
    cee = ml.ml_mrdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(2))), 2)
    covf_exact = ml.ml_vertcat(ml.ml_horzcat(css, csc, cse), ml.ml_horzcat(csc, ccc, cce), ml.ml_horzcat(cse, cce, cee))
    covf = ml.ml_dispatch('cov', f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(covf, ml.ML_COLON), ml.ml_get(covf_exact, ml.ML_COLON))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 4)
    ft = ml.ml_transpose(f)
    covft = ml.ml_dispatch('cov', ft)
    covft_exact = ml.ml_transpose(covf_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(covft, ml.ML_COLON), ml.ml_get(covft_exact, ml.ML_COLON))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ft)), ml.eps)), 5)
    covff = ml.ml_dispatch('cov', f, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(covff, ml.ML_COLON), ml.ml_get(covf_exact, ml.ML_COLON))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 6)
    f = chebfun((lambda x: ml.ml_horzcat(x, ml.sin(x))), pref)
    g = chebfun((lambda x: ml.ml_horzcat(ml.exp(x), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j), x)))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    covfg_exact = ml.ml_vertcat(ml.ml_horzcat(ml.ml_mrdivide(1, ml.exp(1)), ml.ml_mrdivide(ml.ml_neg(1), ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), 1j))), ml.ml_horzcat(cse, ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(2), ml.pi), 1j), ml.sin(1)), ml.ml_sub(1, ml.ml_mtimes(4, ml.ml_mpower(ml.pi, 2))))))
    covfg = ml.ml_dispatch('cov', f, g)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(covfg, ml.ML_COLON), ml.ml_get(covfg_exact, ml.ML_COLON))), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps), ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), 7)
    ft = ml.ml_transpose(f)
    gt = ml.ml_transpose(g)
    covfgt_exact = ml.ml_transpose(covfg_exact)
    covfgt = ml.ml_dispatch('cov', ft, gt)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(covfgt, ml.ML_COLON), ml.ml_get(covfgt_exact, ml.ML_COLON))), ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps), ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))), 8)
    try:
        f = chebfun(ml.sin, pref)
        g = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), pref)
        C = ml.ml_dispatch('cov', f, g)
        pass_ = ml.ml_set(pass_, ml.false, 9)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:cov:size'), 9)
    try:
        C = ml.ml_dispatch('cov', f, g, 1)
        pass_ = ml.ml_set(pass_, ml.false, 10)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:cov:nargin'), 10)
    return pass_
