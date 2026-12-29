"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(L: Any = _UNSET, n: Any = _UNSET, flag: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (L, n, flag) if _a is not _UNSET])
    M = ml.ml_empty()
    A = ml.ml_empty()
    disc = ml.ml_empty()
    ml.warning('CHEBFUN:LINOP:feval:deprecated', ml.ml_horzcat('This function is provided only for limited backward compatibility.', ' Use MATRIX instead.'))
    ml.warning('off', 'CHEBFUN:LINOP:feval:deprecated')
    if ml.ml_bool(ml.ml_gt(ml.prod(ml.size(L)), 1)):
        ml.error('CHEBFUN:LINOP:feval:multivariable', 'This syntax is not available for multivariable systems.')
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        flag = 'bc'
    discType = chebcolloc2
    if ml.ml_bool(ml.isa(n, 'chebfun')):
        M = ml.ml_mtimes(L, n)
    else:
        disc = ml.ml_get(discType, L)
        disc = ml.ml_setfield(disc, 'dimension', n)
        if ml.ml_bool(ml.strcmp(flag, 'oldschool')):
            disc = ml.ml_setfield(disc, 'dimAdjust', 0)
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'matrix', disc)
        PA = _out_0
        ignored = _out_1
        B = _out_2
        A = _out_3
        _switch_val = flag
        if ml.ml_switch_match(_switch_val, 'nobc'):
            M = A
        elif ml.ml_switch_match(_switch_val, 'bc'):
            M = ml.ml_vertcat(B, PA)
        else:
            k = ml.size(B, 1)
            k2 = ml.ceil(ml.ml_mrdivide(k, 2))
            try:
                A = ml.cell2mat(A)
            except Exception:
                ml.error('CHEBFUN:LINOP:feval:oldschool', 'oldschool does not support this problem')
            if ml.ml_bool(ml.ml_gt(k2, 0)):
                A = ml.ml_set_cow(A, ml.ml_get(B, ml.ml_colon(1, k2), ml.ML_COLON), ml.ml_colon(1, k2), ml.ML_COLON)
                krem = ml.ml_sub(k, k2)
                A = ml.ml_set_cow(A, ml.ml_get(B, ml.ml_colon(ml.ml_add(k2, 1), ml.ml_end(B, 0, 2)), ml.ML_COLON), ml.ml_colon(ml.ml_add(ml.ml_sub(ml.ml_end(A, 0, 2), krem), 1), ml.ml_end(A, 0, 2)), ml.ML_COLON)
            M = A
    return M
