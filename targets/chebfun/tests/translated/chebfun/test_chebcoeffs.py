"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_chebcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebcoeffs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun((lambda x: ml.cos(x)))
    n = 5
    c = ml.chebcoeffs(f, n)
    c_exact = ml.ml_vertcat(ml.besselj(0, 1), 0, ml.ml_mtimes(ml.ml_neg(2), ml.besselj(2, 1)), 0, ml.ml_mtimes(2, ml.ml_add(ml.ml_mtimes(ml.ml_neg(23), ml.besselj(0, 1)), ml.ml_mtimes(40, ml.besselj(1, 1)))))
    err = ml.ml_sub(c, c_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', f)), ml.eps)), 1)
    g = ml.ml_horzcat(f, f)
    c = ml.chebcoeffs(g, n)
    c_exact = ml.ml_horzcat(c_exact, c_exact)
    err = ml.ml_sub(c, c_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', f)), ml.eps)), 2)
    c = ml.chebcoeffs(f, n, 'kind', 2)
    c_exact = ml.ml_vertcat(ml.ml_mtimes(2, ml.besselj(1, 1)), 0, ml.ml_mtimes(ml.ml_neg(6), ml.besselj(3, 1)), 0, ml.ml_mtimes(2, ml.ml_add(ml.ml_mtimes(ml.ml_neg(235), ml.besselj(1, 1)), ml.ml_mtimes(900, ml.besselj(2, 1)))))
    err = ml.ml_sub(c, c_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.ml_dispatch('vscale', f)), ml.eps)), 3)
    c = ml.chebcoeffs(g, n, 'kind', 2)
    c_exact = ml.ml_horzcat(c_exact, c_exact)
    err = ml.ml_sub(c, c_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.ml_dispatch('vscale', f)), ml.eps)), 4)
    f = chebfun((lambda x: ml.abs(x)), ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    n = 7
    c = ml.chebcoeffs(f, n)
    c_exact = ml.ml_vertcat(ml.ml_mrdivide(2, ml.pi), 0, ml.ml_mrdivide(4, ml.ml_mtimes(3, ml.pi)), 0, ml.ml_mrdivide(ml.ml_neg(4), ml.ml_mtimes(15, ml.pi)), 0, ml.ml_mrdivide(4, ml.ml_mtimes(35, ml.pi)))
    err = ml.ml_sub(c, c_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 5)
    g = ml.ml_horzcat(f, f)
    c = ml.chebcoeffs(g, n)
    c_exact = ml.ml_horzcat(c_exact, c_exact)
    err = ml.ml_sub(c, c_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 6)
    c = ml.chebcoeffs(f, n, 'kind', 2)
    c_exact = ml.ml_vertcat(ml.ml_mrdivide(4, ml.ml_mtimes(3, ml.pi)), 0, ml.ml_mrdivide(4, ml.ml_mtimes(5, ml.pi)), 0, ml.ml_mrdivide(ml.ml_neg(4), ml.ml_mtimes(21, ml.pi)), 0, ml.ml_mrdivide(4, ml.ml_mtimes(45, ml.pi)))
    err = ml.ml_sub(c, c_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', f)), ml.eps)), 7)
    c = ml.chebcoeffs(g, n, 'kind', 2)
    c_exact = ml.ml_horzcat(c_exact, c_exact)
    err = ml.ml_sub(c, c_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', f)), ml.eps)), 8)
    err = ml.ml_sub(ml.chebcoeffs(chebpoly(5, 2), 'kind', 2), ml.ml_vertcat(ml.zeros(5, 1), 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), 1e-14), 9)
    return pass_
