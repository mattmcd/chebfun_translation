"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plus(A: Any = _UNSET, B: Any = _UNSET, p: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (A, B, p) if _a is not _UNSET])
    if A is not _UNSET:
        A = ml.ml_copy(A)
    if B is not _UNSET:
        B = ml.ml_copy(B)
    C = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isa(A, 'chebop')) and ml.ml_bool(ml.isa(B, 'chebop')))):
        if ml.ml_bool((ml.ml_bool(ml.ml_dispatch('hasbc', A)) and ml.ml_bool(ml.ml_dispatch('hasbc', B)))):
            ml.error('CHEBFUN:CHEBOP:plus:bcs', 'Only one input may have boundary conditions in CHEBOP + CHEBOP.')
        if ml.ml_bool(ml.ml_dispatch('hasbc', A)):
            C = A
            A = B
            flip = ml.true
        else:
            C = B
            flip = ml.false
        funArgs1 = ml.ml_dispatch('getFunArgs', C)
        funArgs2 = ml.ml_dispatch('getFunArgs', A)
        argStr1 = ml.ml_horzcat('@(', funArgs1, ')')
        argStr2 = ml.ml_horzcat('@(', funArgs2, ')')
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(C, 'opShow')))):
            op = ml.ml_getfield(C, 'opShow')
        else:
            op = ml.func2str(ml.ml_getfield(C, 'op'))
        op = ml.strrep(op, argStr1, '')
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(A, 'opShow')))):
            op2 = ml.ml_getfield(A, 'opShow')
        else:
            op2 = ml.func2str(ml.ml_getfield(A, 'op'))
        op2 = ml.strrep(op2, argStr2, '')
        if ml.ml_bool(ml.ml_eq(_nargin, 2)):
            p = '+'
        if ml.ml_bool(flip):
            C = ml.ml_setfield(C, 'opShow', ml.ml_horzcat('@(', funArgs1, ')', op, p, op2))
        else:
            C = ml.ml_setfield(C, 'opShow', ml.ml_horzcat('@(', funArgs1, ')', op2, p, op))
        C = ml.ml_setfield(C, 'op', ml.eval(ml.ml_horzcat('@(', funArgs1, ') C.op(', funArgs1, ') + A.op(', funArgs1, ')')))
    else:
        ml.error('CHEBFUN:CHEBOP:plus:notSupported', '%s + %s addition is not supported.', ml.class_(A), ml.class_(B))
    return C
