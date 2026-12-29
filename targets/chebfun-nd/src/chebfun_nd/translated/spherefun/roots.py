"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
separableApprox = LazySymbol('chebfun_nd.translated.separableApprox._class', 'separableApprox')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def roots(f: Any = _UNSET) -> Any:
    r = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        r = ml.ml_empty()
        return r
    rts = separableApprox.roots(chebfun2(f, ml.ml_horzcat(ml.ml_sub(ml.ml_neg(ml.pi), ml.ml_mrdivide(ml.ml_mtimes(2, ml.pi), 100)), ml.pi, 0, ml.pi)))
    if ml.ml_bool(ml.isempty(rts)):
        r = ml.ml_empty()
        return r
    x = chebpts(ml.ml_add(ml.max(ml.length(rts), 17), 1))
    vals = ml.feval(rts, x)
    r = ml.cell(ml.size(vals, 2), 1)
    cnt = 1
    for k in ml.ml_iter(ml.ml_colon(1, ml.size(vals, 2))):
        comp = ml.feval(ml.ml_get(rts, ml.ML_COLON, k), x)
        lam = ml.real(comp)
        th = ml.imag(comp)
        idlam = ml.ml_and(ml.ml_le(lam, ml.pi), ml.ml_ge(lam, ml.ml_neg(ml.pi)))
        idth = ml.ml_and(ml.ml_le(th, ml.pi), ml.ml_ge(th, 0))
        id = ml.ml_and(idlam, idth)
        if ml.ml_bool(ml.any(id)):
            AX = ml.ml_times(ml.cos(lam), ml.sin(th))
            AY = ml.ml_times(ml.sin(lam), ml.sin(th))
            AZ = ml.cos(th)
            if ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_sub(ml.abs(AZ), 1), ml.inf), ml.ml_mtimes(1e4, ml.eps))):
                r = ml.ml_cell_set(r, chebfun(ml.ml_horzcat(AX, AY, AZ)), cnt)
                cnt = ml.ml_add(cnt, 1)
    r = ml.ml_get(r, ml.ml_colon(1, ml.ml_sub(cnt, 1)))
    return r
