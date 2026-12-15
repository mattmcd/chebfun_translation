"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.chebtech.prolong import prolong
def vscale(obj: Any) -> Any:
    return obj.vscale()

_UNSET: Any = object()

def plus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        f = ml.ml_empty()
    elif ml.ml_bool(ml.isa(g, 'double')):
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.size(g, 2), 1)) and ml.ml_bool(ml.ml_eq(ml.size(f.coeffs, 2), 1)))):
            f.coeffs = ml.repmat(f.coeffs, 1, ml.size(g, 2))
        f.coeffs = ml.ml_set(f.coeffs, ml.ml_add(ml.ml_get(f.coeffs, 1, ml.ML_COLON), g), 1, ml.ML_COLON)
    elif ml.ml_bool(ml.isa(f, 'double')):
        f = plus(g, f)
    elif ml.ml_bool((ml.ml_bool(ml.isa(f, 'chebtech')) and ml.ml_bool(ml.isa(g, 'chebtech')))):
        nf = ml.size(f.coeffs, 1)
        ng = ml.size(g.coeffs, 1)
        if ml.ml_bool(ml.ml_gt(nf, ng)):
            g = prolong(g, nf)
        elif ml.ml_bool(ml.ml_lt(nf, ng)):
            f = prolong(f, ng)
        tol = ml.ml_mtimes(ml.eps, ml.max(vscale(f), vscale(g)))
        f.coeffs = ml.ml_add(f.coeffs, g.coeffs)
        absCoeffs = ml.abs(f.coeffs)
        isz = ml.bsxfun(ml.ml_lt, absCoeffs, ml.ml_mtimes(0.2, tol))
        if ml.ml_bool(ml.all(ml.ml_get(isz, ml.ML_COLON))):
            ishappy = (ml.ml_bool(f.ishappy) and ml.ml_bool(g.ishappy))
            z = ml.zeros(1, ml.size(f.coeffs, 2))
            data = ml.MatlabStruct()
            data.vscale = z
            f = f.make(z, data)
            f.ishappy = ishappy
        else:
            f.ishappy = (ml.ml_bool(f.ishappy) and ml.ml_bool(g.ishappy))
    else:
        ml.error('CHEBFUN:CHEBTECH:plus:typeMismatch', ml.ml_horzcat('Incompatible operation between objects.\\n', 'Make sure functions are of the same type.'))
    return f
