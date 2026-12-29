"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plus(N1: Any = _UNSET, N2: Any = _UNSET) -> Any:
    if N1 is not _UNSET:
        N1 = ml.ml_copy(N1)
    if N2 is not _UNSET:
        N2 = ml.ml_copy(N2)
    A = ml.ml_empty()
    AA = ml.ml_empty()
    B = ml.ml_empty()
    BB = ml.ml_empty()
    C = ml.ml_empty()
    if ml.ml_bool(ml.all(ml.ml_ne(ml.ml_getfield(N1, 'domain'), ml.ml_getfield(N1, 'domain')))):
        ml.error('CHEBFUN:CHEBOP2:plus:domain', 'Domains of operators must be identical.')
    A = ml.ml_getfield(N1, 'coeffs')
    B = ml.ml_getfield(N2, 'coeffs')
    if ml.ml_bool((ml.ml_bool(ml.iscell(A)) and ml.ml_bool(ml.iscell(B)))):
        C = ml.cell(ml.max(ml.size(A, 1), ml.size(B, 1)), ml.max(ml.size(A, 2), ml.size(B, 2)))
        if ml.ml_bool(ml.ml_lt(ml.size(B, 1), ml.size(C, 1))):
            B = ml.ml_cell_set(B, ml.ml_empty(), ml.size(C, 1), 1)
        if ml.ml_bool(ml.ml_lt(ml.size(B, 2), ml.size(C, 2))):
            B = ml.ml_cell_set(B, ml.ml_empty(), 1, ml.size(C, 2))
        if ml.ml_bool(ml.ml_lt(ml.size(A, 1), ml.size(C, 1))):
            A = ml.ml_cell_set(A, ml.ml_empty(), ml.size(C, 1), 1)
        if ml.ml_bool(ml.ml_lt(ml.size(A, 2), ml.size(C, 2))):
            A = ml.ml_cell_set(A, ml.ml_empty(), 1, ml.size(C, 2))
        for jj in ml.ml_iter(ml.ml_colon(1, ml.size(C, 1))):
            for kk in ml.ml_iter(ml.ml_colon(1, ml.size(C, 2))):
                if ml.ml_bool(ml.isempty(ml.ml_cell_get(B, jj, kk))):
                    C = ml.ml_cell_set(C, ml.ml_cell_get(A, jj, kk), jj, kk)
                elif ml.ml_bool(ml.isempty(ml.ml_cell_get(A, jj, kk))):
                    C = ml.ml_cell_set(C, ml.ml_cell_get(B, jj, kk), jj, kk)
                else:
                    C = ml.ml_cell_set(C, ml.ml_add(ml.ml_cell_get(A, jj, kk), ml.ml_cell_get(B, jj, kk)), jj, kk)
    elif ml.ml_bool(ml.iscell(A)):
        BB = ml.cell(ml.size(B, 2), ml.size(B, 1))
        for jj in ml.ml_iter(ml.ml_colon(1, ml.size(B, 1))):
            for kk in ml.ml_iter(ml.ml_colon(1, ml.size(B, 2))):
                BB = ml.ml_set_cow(BB, ml.ml_cell((ml.ml_get(B, jj, kk),)), kk, jj)
        N2 = ml.ml_setfield(N2, 'coeffs', BB)
        N1 = ml.ml_add(N1, N2)
        return N1
    elif ml.ml_bool(ml.iscell(B)):
        AA = ml.cell(ml.size(A, 2), ml.size(A, 1))
        for jj in ml.ml_iter(ml.ml_colon(1, ml.size(A, 1))):
            for kk in ml.ml_iter(ml.ml_colon(1, ml.size(A, 2))):
                AA = ml.ml_set_cow(AA, ml.ml_cell((ml.ml_get(A, jj, kk),)), kk, jj)
        N1 = ml.ml_setfield(N1, 'coeffs', AA)
        N1 = ml.ml_add(N1, N2)
        return N1
    else:
        C = ml.zeros(ml.max(ml.size(A, 1), ml.size(B, 1)), ml.max(ml.size(A, 2), ml.size(B, 2)))
        if ml.ml_bool(ml.ml_lt(ml.size(B, 1), ml.size(C, 1))):
            B = ml.ml_set_cow(B, 0, ml.ml_colon(ml.ml_add(ml.size(B, 1), 1), ml.size(C, 1)), ml.ML_COLON)
        if ml.ml_bool(ml.ml_lt(ml.size(B, 2), ml.size(C, 2))):
            B = ml.ml_set_cow(B, 0, ml.ML_COLON, ml.ml_colon(ml.ml_add(ml.size(B, 2), 1), ml.size(C, 2)))
        if ml.ml_bool(ml.ml_lt(ml.size(A, 1), ml.size(C, 1))):
            A = ml.ml_set_cow(A, 0, ml.ml_colon(ml.ml_add(ml.size(A, 1), 1), ml.size(C, 1)), ml.ML_COLON)
        if ml.ml_bool(ml.ml_lt(ml.size(A, 2), ml.size(C, 2))):
            A = ml.ml_set_cow(A, 0, ml.ML_COLON, ml.ml_colon(ml.ml_add(ml.size(A, 2), 1), ml.size(C, 2)))
        C = ml.ml_add(A, B)
    for jj in ml.ml_iter(ml.ml_colon(1, ml.size(C, 1))):
        for kk in ml.ml_iter(ml.ml_colon(1, ml.size(C, 2))):
            if ml.ml_bool(ml.isempty(ml.ml_cell_get(C, jj, kk))):
                C = ml.ml_cell_set(C, 0, jj, kk)
    if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N1, 'lbc')))) or ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N1, 'rbc')))))) or ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N1, 'ubc')))))) or ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N1, 'dbc')))))):
        ml.warning('CHEBFUN:CHEBOP2:plus:ignoredBCs', 'BCs were ignored.')
        N1 = ml.ml_setfield(N1, 'lbc', ml.ml_empty())
        N1 = ml.ml_setfield(N1, 'rbc', ml.ml_empty())
        N1 = ml.ml_setfield(N1, 'ubc', ml.ml_empty())
        N1 = ml.ml_setfield(N1, 'dbc', ml.ml_empty())
    if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N2, 'lbc')))) or ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N2, 'rbc')))))) or ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N2, 'ubc')))))) or ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N2, 'dbc')))))):
        ml.warning('CHEBFUN:CHEBOP2:plus:ignoredBCs', 'BCs were ignored.')
        N2 = ml.ml_setfield(N2, 'lbc', ml.ml_empty())
        N2 = ml.ml_setfield(N2, 'rbc', ml.ml_empty())
        N2 = ml.ml_setfield(N2, 'ubc', ml.ml_empty())
        N2 = ml.ml_setfield(N2, 'dbc', ml.ml_empty())
    N1 = ml.ml_setfield(N1, 'coeffs', C)
    N1 = ml.ml_setfield(N1, 'xorder', ml.max(ml.ml_getfield(N1, 'xorder'), ml.ml_getfield(N2, 'xorder')))
    N1 = ml.ml_setfield(N1, 'yorder', ml.max(ml.ml_getfield(N1, 'yorder'), ml.ml_getfield(N2, 'yorder')))
    op1 = ml.ml_getfield(N1, 'op')
    op2 = ml.ml_getfield(N2, 'op')
    N1 = ml.ml_setfield(N1, 'op', (lambda op1=op1, op2=op2: ml.ml_anon((lambda u: ml.ml_add(ml.ml_get(op1, u), ml.ml_get(op2, u))), '@(u)op1(u)+op2(u)'))())
    return N1
