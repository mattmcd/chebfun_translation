"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/sumdisk.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sumdisk(f: Any = _UNSET) -> Any:
    I = ml.ml_empty()
    Diag0Int = ml.ml_empty()
    Diag2Int = ml.ml_empty()
    Diagm2Int = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        I = 0
        return I
    Domainf = ml.ml_getfield(f, 'domain')
    colsTechf = ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f, 'cols'), 'funs', False), 1), 'tech')
    if ml.ml_bool(ml.isequal(colsTechf, trigtech)):
        f = chebfun2((lambda f=f: ml.ml_anon((lambda x, y: ml.feval(f, x, y)), '@(x,y)feval(f,x,y)'))(), Domainf, 'vectorize')
    coeffs = ml.ml_dispatch('chebcoeffs2', f)
    coeffs = ml.ml_get(coeffs, ml.ml_colon(1, ml.ml_end(coeffs, 0, 2), 2), ml.ml_colon(1, ml.ml_end(coeffs, 1, 2), 2))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, coeffs)
    nRow = _out_0
    nCol = _out_1
    if ml.ml_bool(ml.ml_eq(nRow, 1)):
        CoeffsDiag0 = ml.ml_get(coeffs, 1, 1)
        Diag0Int = ml.pi
    elif ml.ml_bool(ml.ml_eq(nCol, 1)):
        CoeffsDiag0 = ml.ml_get(coeffs, 1, 1)
        Diag0Int = ml.pi
    else:
        CoeffsDiag0 = ml.diag(coeffs, 0)
        Diag0Length = ml.length(CoeffsDiag0)
        kVec = ml.ml_mtimes(2, ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(Diag0Length, 1))))
        Diag0Int = ml.ml_rdivide(ml.ml_mtimes(ml.pi, ml.ml_power(ml.ml_neg(1), ml.ml_mrdivide(kVec, 2))), ml.ml_sub(2, ml.ml_mtimes(2, ml.ml_power(kVec, 2))))
        Diag0Int = ml.ml_set_cow(Diag0Int, ml.pi, 1, 1)
    if ml.ml_bool(ml.ml_eq(nCol, 1)):
        CoeffsDiag2 = 0
        Diag2Int = 0
    else:
        if ml.ml_bool(ml.ml_eq(nRow, 1)):
            CoeffsDiag2 = ml.ml_get(coeffs, 1, 2)
            Diag2Int = ml.ml_mrdivide(ml.ml_neg(ml.pi), 2)
        else:
            CoeffsDiag2 = ml.diag(coeffs, 1)
            Diag2Length = ml.length(CoeffsDiag2)
            kVec = ml.ml_mtimes(2, ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(Diag2Length, 1))))
            Diag2Int = ml.ml_rdivide(ml.ml_mtimes(ml.pi, ml.ml_power(ml.ml_neg(1), ml.ml_add(1, ml.ml_mrdivide(kVec, 2)))), ml.ml_add(ml.ml_mtimes(4, kVec), 4))
            Diag2Int = ml.ml_set_cow(Diag2Int, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), 1, 1)
    if ml.ml_bool(ml.ml_eq(nRow, 1)):
        CoeffsDiagm2 = 0
        Diagm2Int = 0
    else:
        if ml.ml_bool(ml.ml_eq(nCol, 1)):
            CoeffsDiag2 = ml.ml_get(coeffs, 3, 1)
            Diagm2Int = ml.ml_mrdivide(ml.ml_neg(ml.pi), 2)
        else:
            CoeffsDiagm2 = ml.diag(coeffs, ml.ml_neg(1))
            Diagm2Length = ml.length(CoeffsDiagm2)
            kVec = ml.ml_mtimes(2, ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(Diagm2Length, 1))))
            Diagm2Int = ml.ml_rdivide(ml.ml_mtimes(ml.pi, ml.ml_power(ml.ml_neg(1), ml.ml_add(1, ml.ml_mrdivide(kVec, 2)))), ml.ml_add(ml.ml_mtimes(4, kVec), 4))
            Diagm2Int = ml.ml_set_cow(Diagm2Int, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), 1, 1)
    I = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_ctranspose(Diag0Int), CoeffsDiag0), ml.ml_mtimes(ml.ml_ctranspose(Diag2Int), CoeffsDiag2)), ml.ml_mtimes(ml.ml_ctranspose(Diagm2Int), CoeffsDiagm2))
    if ml.ml_bool(ml.any(ml.ml_ne(Domainf, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)))):
        I = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(I, ml.ml_sub(ml.ml_get(Domainf, 2), ml.ml_get(Domainf, 1))), ml.ml_sub(ml.ml_get(Domainf, 4), ml.ml_get(Domainf, 3))), 4)
    return I
