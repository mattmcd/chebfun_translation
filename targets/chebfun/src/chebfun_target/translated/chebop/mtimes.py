"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mtimes(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    if B is not _UNSET:
        B = ml.ml_copy(B)
    C = ml.ml_empty()
    if ml.ml_bool(ml.isa(A, 'chebfun')):
        ml.error('CHEBFUN:CHEBOP:mtimes:invalid', 'Operation is undefined.')
    elif ml.ml_bool((ml.ml_bool(ml.isa(B, 'chebfun')) or ml.ml_bool(ml.isa(B, 'chebmatrix')))):
        C = ml.feval(A, B)
    elif ml.ml_bool(ml.isnumeric(B)):
        C = ml.ml_mtimes(B, A)
    elif ml.ml_bool(ml.isnumeric(A)):
        if ml.ml_bool(ml.ml_not(ml.isscalar(A))):
            ml.error('CHEBFUN:CHEBOP:mtimes:nonScalar', 'CHEBOP * DOUBLE multiplication is defined only for scalars.')
        C = B
        funArgs = ml.ml_dispatch('getFunArgs', C)
        argStr = ml.ml_horzcat('@(', funArgs, ')')
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(C, 'opShow')))):
            op = ml.ml_getfield(C, 'opShow')
        else:
            op = ml.func2str(ml.ml_getfield(C, 'op'))
        C = ml.ml_setfield(C, 'opShow', ml.strrep(op, argStr, ml.ml_horzcat(argStr, ml.num2str(A), '*')))
        C = ml.ml_setfield(C, 'op', ml.eval(ml.ml_horzcat('@(', funArgs, ') A*C.op(', funArgs, ')')))
    elif ml.ml_bool((ml.ml_bool(ml.isa(A, 'chebop')) and ml.ml_bool(ml.isa(B, 'chebop')))):
        ml.error('CHEBFUN:CHEBOP:mtimes:notSupported1', 'CHEBOP composition is not supported.')
    else:
        ml.error('CHEBFUN:CHEBOP:mtimes:notSupported2', '%s * %s multiplication is not supported.', ml.class_(A), ml.class_(B))
    return C
