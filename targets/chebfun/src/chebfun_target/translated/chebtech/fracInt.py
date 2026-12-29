"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/fracInt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
cheb2jac = LazySymbol('chebfun_target.translated.cheb2jac', 'cheb2jac')
cheb2leg = LazySymbol('chebfun_target.translated.cheb2leg', 'cheb2leg')
jac2cheb = LazySymbol('chebfun_target.translated.jac2cheb', 'jac2cheb')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fracInt(f: Any = _UNSET, mu: Any = _UNSET, b: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, mu, b) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    g = ml.ml_empty()
    D = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, f)
    n = _out_0
    m = _out_1
    if ml.ml_bool(ml.ml_gt(m, 1)):
        ml.error('CHEFBFUN:CHEBTECH:fracInt:arrayvalued', 'Array-valued CHEBTECH objects are not supported.')
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        b = 0
    if ml.ml_bool(ml.ml_eq(b, 0)):
        c_leg = cheb2leg(ml.ml_getfield(f, 'coeffs'))
        if ml.ml_bool(ml.ml_ne(mu, 0.5)):
            c_jac = ml.ml_mrdivide(ml.ml_times(c_leg, ml.beta(ml.ml_add(ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(n, 1))), 1), mu)), ml.gamma(mu))
            c_new = jac2cheb(c_jac, ml.ml_neg(mu), mu)
        else:
            z = ml.zeros(1, m)
            scl = ml.ml_add(ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(n, 1))), 0.5)
            c_scl = ml.ml_rdivide(c_leg, ml.ml_mtimes(scl, ml.gamma(0.5)))
            c_new = ml.ml_add(ml.ml_vertcat(c_scl, z), ml.ml_vertcat(z, c_scl))
            e = ml.ones(n, 1)
            D = ml.spdiags(ml.ml_horzcat(ml.ml_mtimes(0.5, e), e, ml.ml_mtimes(0.5, e)), ml.ml_colon(0, 2), n, n)
            D = ml.ml_set_cow(D, 1, 1)
            c_new = ml.ml_vertcat(ml.ml_mldivide(D, ml.ml_get(c_new, ml.ml_colon(2, ml.ml_end(c_new, 0, 2)), ml.ML_COLON)), z)
    else:
        c_jac1 = cheb2jac(ml.ml_getfield(f, 'coeffs'), 0, b)
        c_jac2 = ml.ml_mrdivide(ml.ml_times(c_jac1, ml.beta(ml.ml_add(ml.ml_add(ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(n, 1))), b), 1), mu)), ml.gamma(mu))
        c_new = jac2cheb(c_jac2, ml.ml_neg(mu), ml.ml_add(b, mu))
    g = f
    g = ml.ml_setfield(g, 'coeffs', c_new)
    return g
