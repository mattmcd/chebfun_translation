"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_var.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_var(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun(ml.ml_cell(((lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), 1j), x))), ml.exp, ml.exp)), ml.ml_horzcat(ml.ml_neg(1), 0, 0.5, 1), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.var(f), ml.ml_mrdivide(ml.exp(1), 2))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 1)
    ft = ml.ml_transpose(f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.var(ft), ml.ml_mrdivide(ml.exp(1), 2))), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', ft)), ml.eps)), 2)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    varf_exact = ml.ml_horzcat(ml.ml_mrdivide(ml.ml_sub(1, ml.ml_mrdivide(ml.sin(2), 2)), 2), ml.ml_sub(ml.ml_mrdivide(ml.ml_add(1, ml.ml_mtimes(ml.sin(1), ml.cos(1))), 2), ml.ml_mpower(ml.sin(1), 2)), ml.ml_mrdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(2))), 2))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.var(f), varf_exact), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 3)
    return pass_
