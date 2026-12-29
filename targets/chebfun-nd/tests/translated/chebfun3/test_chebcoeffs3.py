"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_chebcoeffs3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')
outerProd = LazySymbol('chebfun_nd.translated.outerProd', 'outerProd')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebcoeffs3(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    coeffsExact = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    m = 8
    n = 10
    p = 5
    Tm = chebpoly(m)
    Tn = chebpoly(n)
    Tp = chebpoly(p)
    f = ml.ml_add(ml.ml_add(outerProd(Tm, Tm, Tm), outerProd(Tn, Tn, Tn)), outerProd(Tp, Tp, Tp))
    fCoeffs = ml.ml_dispatch('chebcoeffs3', f)
    coeffsExact = ml.zeros(ml.ml_add(m, 1), ml.ml_add(n, 1), ml.ml_add(p, 1))
    coeffsExact = ml.ml_set_cow(coeffsExact, 1, ml.ml_add(m, 1), ml.ml_add(m, 1), ml.ml_add(m, 1))
    coeffsExact = ml.ml_set_cow(coeffsExact, 1, ml.ml_add(n, 1), ml.ml_add(n, 1), ml.ml_add(n, 1))
    coeffsExact = ml.ml_set_cow(coeffsExact, 1, ml.ml_add(p, 1), ml.ml_add(p, 1), ml.ml_add(p, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(fCoeffs, ml.ML_COLON), ml.ml_get(coeffsExact, ml.ML_COLON))), tol), 1)
    fCoeffs = ml.ml_dispatch('coeffs3', f)
    coeffsExact = ml.zeros(ml.ml_add(m, 1), ml.ml_add(n, 1), ml.ml_add(p, 1))
    coeffsExact = ml.ml_set_cow(coeffsExact, 1, ml.ml_add(m, 1), ml.ml_add(m, 1), ml.ml_add(m, 1))
    coeffsExact = ml.ml_set_cow(coeffsExact, 1, ml.ml_add(n, 1), ml.ml_add(n, 1), ml.ml_add(n, 1))
    coeffsExact = ml.ml_set_cow(coeffsExact, 1, ml.ml_add(p, 1), ml.ml_add(p, 1), ml.ml_add(p, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(fCoeffs, ml.ML_COLON), ml.ml_get(coeffsExact, ml.ML_COLON))), tol), 2)
    C = chebfun3.vals2coeffs(ml.ml_dispatch('chebpolyval3', f))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(C, ml.ML_COLON), ml.ml_get(coeffsExact, ml.ML_COLON))), tol), 3)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'chebcoeffs3', f)
    core = _out_0
    cols_coeffs = _out_1
    rows_coeffs = _out_2
    tubes_coeffs = _out_3
    fCoeffs = chebfun3.txm(chebfun3.txm(chebfun3.txm(core, cols_coeffs, 1), rows_coeffs, 2), tubes_coeffs, 3)
    coeffsExact = ml.zeros(ml.ml_add(m, 1), ml.ml_add(n, 1), ml.ml_add(p, 1))
    coeffsExact = ml.ml_set_cow(coeffsExact, 1, ml.ml_add(m, 1), ml.ml_add(m, 1), ml.ml_add(m, 1))
    coeffsExact = ml.ml_set_cow(coeffsExact, 1, ml.ml_add(n, 1), ml.ml_add(n, 1), ml.ml_add(n, 1))
    coeffsExact = ml.ml_set_cow(coeffsExact, 1, ml.ml_add(p, 1), ml.ml_add(p, 1), ml.ml_add(p, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(fCoeffs, ml.ML_COLON), ml.ml_get(coeffsExact, ml.ML_COLON))), tol), 4)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'coeffs3', f)
    core = _out_0
    cols_coeffs = _out_1
    rows_coeffs = _out_2
    tubes_coeffs = _out_3
    fCoeffs = chebfun3.txm(chebfun3.txm(chebfun3.txm(core, cols_coeffs, 1), rows_coeffs, 2), tubes_coeffs, 3)
    coeffsExact = ml.zeros(ml.ml_add(m, 1), ml.ml_add(n, 1), ml.ml_add(p, 1))
    coeffsExact = ml.ml_set_cow(coeffsExact, 1, ml.ml_add(m, 1), ml.ml_add(m, 1), ml.ml_add(m, 1))
    coeffsExact = ml.ml_set_cow(coeffsExact, 1, ml.ml_add(n, 1), ml.ml_add(n, 1), ml.ml_add(n, 1))
    coeffsExact = ml.ml_set_cow(coeffsExact, 1, ml.ml_add(p, 1), ml.ml_add(p, 1), ml.ml_add(p, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(fCoeffs, ml.ML_COLON), ml.ml_get(coeffsExact, ml.ML_COLON))), tol), 5)
    return pass_
