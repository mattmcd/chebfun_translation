"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebmatrix/test_matrixOutput.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_matrixOutput(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    dom = ml.ml_horzcat(ml.ml_neg(3), 1)
    T = chebpoly(ml.ml_colon(1, 5), dom)
    T = chebmatrix(T)
    C = ml.ml_mtimes(ml.ml_ctranspose(T), T)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isnumeric(C)) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(C), ml.ml_horzcat(5, 5))))), 1)
    TT = ml.ml_vertcat(T, T)
    CC = ml.ml_mtimes(ml.ml_ctranspose(TT), TT)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isnumeric(CC)) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(CC), ml.ml_horzcat(5, 5))))), 2)
    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, linop.primitiveOperators, dom)
    Z = _out_0
    I = _out_1
    D = _out_2
    C = _out_3
    M = _out_4
    A = ml.ml_vertcat(ml.ml_horzcat(I, D), ml.ml_horzcat(Z, C))
    f = ml.ml_vertcat(chebpoly(1, dom), chebpoly(5, dom))
    Af = ml.ml_mtimes(A, f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isa(Af, 'chebmatrix')) and ml.ml_bool(ml.all(ml.cellfun(ml.isa, ml.ml_getfield(Af, 'blocks'), ml.ml_cell(('chebfun',), ('chebfun',))))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(Af), ml.ml_horzcat(2, 1))))), 3)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, linop.primitiveFunctionals, dom)
    Z = _out_0
    E = _out_1
    S = _out_2
    D = _out_3
    J = ml.ml_horzcat(ml.ml_sub(Z, ml.ml_get(E, 1)), S)
    Jf = ml.ml_mtimes(J, f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isnumeric(Jf)) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(Jf), ml.ml_horzcat(1, 1))))), 4)
    K = ml.ml_horzcat(ml.ml_ctranspose(J), ml.ml_ctranspose(J))
    Kf = ml.ml_mtimes(K, f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isnumeric(Kf)) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(Kf), ml.ml_horzcat(2, 1))))), 5)
    return pass_
