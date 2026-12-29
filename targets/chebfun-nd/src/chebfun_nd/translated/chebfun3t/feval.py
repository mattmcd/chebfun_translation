"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfun3t = LazySymbol('chebfun_nd.translated.chebfun3t._class', 'chebfun3t')
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(f: Any = _UNSET, xx: Any = _UNSET, yy: Any = _UNSET, zz: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    fevalNew = ml.ml_empty()
    vals3D = ml.ml_empty()
    dom = ml.ml_getfield(f, 'domain')
    if ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(ml.ml_get(dom, ml.ml_colon(1, 2)), ml.ml_horzcat(ml.ml_neg(1), 1))))):
        linMap1 = bndfun.createMap(ml.ml_get(dom, ml.ml_colon(1, 2)))
        xx = ml.ml_get(ml.ml_getfield(linMap1, 'Inv', False), xx)
    if ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(ml.ml_get(dom, ml.ml_colon(3, 4)), ml.ml_horzcat(ml.ml_neg(1), 1))))):
        linMap2 = bndfun.createMap(ml.ml_get(dom, ml.ml_colon(3, 4)))
        yy = ml.ml_get(ml.ml_getfield(linMap2, 'Inv', False), yy)
    if ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(ml.ml_get(dom, ml.ml_colon(5, 6)), ml.ml_horzcat(ml.ml_neg(1), 1))))):
        linMap3 = bndfun.createMap(ml.ml_get(dom, ml.ml_colon(5, 6)))
        zz = ml.ml_get(ml.ml_getfield(linMap3, 'Inv', False), zz)
    n = ml.size(xx)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, ml.ml_getfield(f, 'coeffs'))
    M = _out_0
    N = _out_1
    P = _out_2
    if ml.ml_bool(ml.ml_eq(ml.length(n), 2)):
        Vmx = chebtech.clenshaw(xx, ml.eye(M))
        Vny = chebtech.clenshaw(yy, ml.eye(N))
        Vpz = chebtech.clenshaw(zz, ml.eye(P))
        vals3D = ml.zeros(ml.ml_get(n, 1), 1)
        for i in ml.ml_iter(ml.ml_colon(1, ml.ml_get(n, 1))):
            vals3D = ml.ml_set_cow(vals3D, ml.ml_mtimes(ml.ml_get(Vmx, i, ml.ML_COLON), ml.ml_mtimes(chebfun3t.txm(ml.ml_getfield(f, 'coeffs'), ml.ml_get(Vpz, i, ml.ML_COLON), 3), ml.ml_ctranspose(ml.ml_get(Vny, i, ml.ML_COLON)))), i)
    elif ml.ml_bool(ml.ml_eq(ml.length(n), 3)):
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, xx, ml.ml_get(xx, ml.ML_COLON, 1, 1)))))), 0)) and ml.ml_bool(ml.max(ml.ml_eq(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, yy, ml.ml_get(yy, 1, ml.ML_COLON, 1))))), 0))))) and ml.ml_bool(ml.max(ml.ml_eq(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, zz, ml.ml_get(zz, 1, 1, ml.ML_COLON))))), 0))))):
            xx = ml.ml_get(xx, ml.ML_COLON, 1, 1)
            yy = ml.ml_transpose(ml.ml_get(yy, 1, ml.ML_COLON, 1))
            zz = ml.squeeze(ml.ml_get(zz, 1, 1, ml.ML_COLON))
            Vmx = chebtech.clenshaw(xx, ml.eye(M))
            Vny = chebtech.clenshaw(yy, ml.eye(N))
            Vpz = chebtech.clenshaw(zz, ml.eye(P))
            vals3D = chebfun3t.txm(chebfun3t.txm(chebfun3t.txm(ml.ml_getfield(f, 'coeffs'), Vpz, 3), Vny, 2), Vmx, 1)
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, xx, ml.ml_get(xx, 1, ml.ML_COLON, 1)))))), 0)) and ml.ml_bool(ml.max(ml.ml_eq(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, yy, ml.ml_get(yy, ml.ML_COLON, 1, 1))))), 0))))) and ml.ml_bool(ml.max(ml.ml_eq(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, zz, ml.ml_get(zz, 1, 1, ml.ML_COLON))))), 0))))):
            xx = ml.ml_transpose(ml.ml_get(xx, 1, ml.ML_COLON, 1))
            yy = ml.ml_get(yy, ml.ML_COLON, 1, 1)
            zz = ml.squeeze(ml.ml_get(zz, 1, 1, ml.ML_COLON))
            Vmx = chebtech.clenshaw(xx, ml.eye(M))
            Vny = chebtech.clenshaw(yy, ml.eye(N))
            Vpz = chebtech.clenshaw(zz, ml.eye(P))
            vals3D = chebfun3t.txm(chebfun3t.txm(chebfun3t.txm(ml.ml_getfield(f, 'coeffs'), Vpz, 3), Vny, 2), Vmx, 1)
            vals3D = ml.permute(vals3D, ml.ml_horzcat(2, 1, 3))
        else:
            xx1 = ml.ml_ctranspose(chebfun3t.unfold(xx, 1))
            yy1 = ml.ml_ctranspose(chebfun3t.unfold(yy, 1))
            zz1 = ml.ml_ctranspose(chebfun3t.unfold(zz, 1))
            fevalNew = ml.zeros(ml.ml_mtimes(ml.ml_get(n, 2), ml.ml_get(n, 3)), ml.ml_get(n, 1))
            for i in ml.ml_iter(ml.ml_colon(1, ml.ml_get(n, 1))):
                fevalNew = ml.ml_set_cow(fevalNew, ml.feval(f, ml.ml_get(xx1, ml.ML_COLON, i), ml.ml_get(yy1, ml.ML_COLON, i), ml.ml_get(zz1, ml.ML_COLON, i)), ml.ML_COLON, i)
            vals3D = ml.reshape(ml.ml_ctranspose(fevalNew), ml.ml_get(n, 1), ml.ml_get(n, 2), ml.ml_get(n, 3))
    out = vals3D
    return out
