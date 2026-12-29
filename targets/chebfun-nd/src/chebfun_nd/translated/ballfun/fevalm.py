"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/fevalm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fevalm(f: Any = _UNSET, r: Any = _UNSET, lam: Any = _UNSET, th: Any = _UNSET) -> Any:
    vals = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        vals = ml.ml_empty()
        return vals
    F = ml.ml_getfield(f, 'coeffs')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, f)
    m = _out_0
    n = _out_1
    p = _out_2
    Nr = ml.length(r)
    Nlam = ml.length(lam)
    Nth = ml.length(th)
    r = ml.reshape(r, Nr, 1)
    lam = ml.reshape(lam, Nlam, 1)
    th = ml.reshape(th, Nth, 1)
    F1 = ml.reshape(F, m, ml.ml_mtimes(n, p))
    G = ml.reshape(clenshaw_vec(r, F1), Nr, n, p)
    G = ml.permute(G, ml.ml_horzcat(2, 1, 3))
    G = ml.reshape(G, n, ml.ml_mtimes(Nr, p))
    H = ml.reshape(horner_vec_cmplx(ml.ml_mrdivide(lam, ml.pi), G), Nlam, Nr, p)
    H = ml.permute(H, ml.ml_horzcat(3, 2, 1))
    H = ml.reshape(H, p, ml.ml_mtimes(Nr, Nlam))
    vals = ml.reshape(horner_vec_cmplx(ml.ml_mrdivide(th, ml.pi), H), Nth, Nr, Nlam)
    vals = ml.permute(vals, ml.ml_horzcat(2, 3, 1))
    if ml.ml_bool(ml.ml_getfield(f, 'isReal')):
        vals = ml.real(vals)
    return vals

def clenshaw_vec(x: Any = _UNSET, c: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    x = ml.repmat(ml.ml_get(x, ml.ML_COLON), 1, ml.size(c, 2))
    bk1 = ml.zeros(ml.size(x, 1), ml.size(c, 2))
    bk2 = bk1
    e = ml.ones(ml.size(x, 1), 1)
    x = ml.ml_mtimes(2, x)
    n = ml.ml_sub(ml.size(c, 1), 1)
    for k in ml.ml_iter(ml.ml_colon(ml.ml_add(n, 1), 3, ml.ml_neg(2))):
        bk2 = ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, k, ml.ML_COLON)), ml.ml_times(x, bk1)), bk2)
        bk1 = ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, ml.ml_sub(k, 1), ml.ML_COLON)), ml.ml_times(x, bk2)), bk1)
    if ml.ml_bool(ml.mod(n, 2)):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.deal, ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, 2, ml.ML_COLON)), ml.ml_times(x, bk1)), bk2), bk1)
        bk1 = _out_0
        bk2 = _out_1
    y = ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, 1, ml.ML_COLON)), ml.ml_times(ml.ml_mtimes(0.5, x), bk1)), bk2)
    return y

def horner_vec_cmplx(x: Any = _UNSET, c: Any = _UNSET) -> Any:
    q = ml.ml_empty()
    nValsX = ml.size(x, 1)
    N = ml.size(c, 1)
    if ml.ml_bool(ml.ml_eq(N, 1)):
        q = ml.repmat(ml.ml_get(c, N, ml.ML_COLON), ml.ml_horzcat(nValsX, 1))
        return q
    z = ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))
    numCols = ml.size(c, 2)
    if ml.ml_bool(ml.ml_gt(nValsX, 1)):
        z = ml.repmat(z, ml.ml_horzcat(1, numCols))
        e = ml.ones(nValsX, 1)
        q = ml.repmat(ml.ml_get(c, N, ml.ML_COLON), ml.ml_horzcat(nValsX, 1))
        for j in ml.ml_iter(ml.ml_colon(ml.ml_sub(N, 1), 2, ml.ml_neg(1))):
            q = ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, j, ml.ML_COLON)), ml.ml_times(z, q))
        if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 1)):
            q = ml.bsxfun(ml.ml_times, ml.exp(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), ml.ml_sub(N, 1)), 2), x)), ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, 1, ml.ML_COLON)), ml.ml_times(z, q)))
        else:
            q = ml.ml_add(ml.bsxfun(ml.ml_times, ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), ml.ml_sub(ml.ml_mrdivide(N, 2), 1)), x)), q), ml.ml_mtimes(ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(N, 2), ml.pi), x)), ml.ml_get(c, 1, ml.ML_COLON)))
    else:
        q = ml.ml_get(c, N, ml.ML_COLON)
        for j in ml.ml_iter(ml.ml_colon(ml.ml_sub(N, 1), 2, ml.ml_neg(1))):
            q = ml.ml_add(ml.ml_mtimes(z, q), ml.ml_get(c, j, ml.ML_COLON))
        if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 1)):
            q = ml.ml_mtimes(ml.exp(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), ml.ml_sub(N, 1)), 2), x)), ml.ml_add(ml.ml_times(z, q), ml.ml_get(c, 1, ml.ML_COLON)))
        else:
            q = ml.ml_add(ml.ml_mtimes(ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), ml.ml_sub(ml.ml_mrdivide(N, 2), 1)), x)), q), ml.ml_mtimes(ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(N, 2), ml.pi), x)), ml.ml_get(c, 1, ml.ML_COLON)))
    return q
