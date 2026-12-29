"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/null.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def null(A: Any = _UNSET, prefs: Any = _UNSET, nullity: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (A, prefs, nullity) if _a is not _UNSET])
        v = ml.ml_empty()
        S = ml.ml_empty()
        discA = ml.ml_empty()
        discType = ml.ml_getfield(prefs, 'discretization')
        tol = ml.ml_getfield(prefs, 'bvpTol')
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            nullity = ml.ml_empty()
        elif ml.ml_bool(ml.ml_eq(nullity, 0)):
            nullity = ml.ml_empty()
        m = ml.size(A, 2)
        if ml.ml_bool(ml.ml_ne(m, ml.size(A, 1))):
            ml.error('CHEBFUN:LINOP:eigs:notSquare', 'Block size must be square.')
        if ml.ml_bool(ml.isa(discType, 'function_handle')):
            discA = ml.ml_get(discType, A)
            dimVals = discA.dimensionValues(prefs)
            discA = ml.ml_setfield(discA, 'dimension', ml.repmat(ml.ml_get(dimVals, 1), 1, ml.ml_sub(ml.numel(ml.ml_getfield(discA, 'domain')), 1)))
        else:
            discA = discType
            dimVals = ml.max(ml.ml_getfield(discA, 'dimension'))
        if ml.ml_bool(ml.isempty(ml.ml_getfield(A, 'continuity'))):
            discA = ml.ml_setfield(discA, 'source', ml.ml_dispatch('deriveContinuity', ml.ml_getfield(discA, 'source')))
        if ml.ml_bool(ml.isempty(nullity)):
            nullity = ml.ml_sub(ml.sum(ml.ml_getfield(discA, 'projOrder')), ml.ml_add(ml.size(ml.ml_getfield(ml.ml_getfield(ml.ml_getfield(discA, 'source'), 'continuity'), 'values'), 1), ml.size(ml.ml_getfield(ml.ml_getfield(ml.ml_getfield(discA, 'source'), 'constraint'), 'values'), 1)))
        discA = ml.ml_setfield(discA, 'dimAdjust', ml.ml_mtimes(0, ml.ml_getfield(discA, 'dimAdjust')))
        discA = ml.ml_setfield(discA, 'projOrder', ml.ml_mtimes(0, ml.ml_getfield(discA, 'projOrder')))
        isFun = ml.ml_dispatch('isFunVariable', A)
        coeff = (lambda n: ml.ml_rdivide(1, ml.ml_mtimes(2, ml.ml_transpose(ml.ml_colon(1, n)))))
        for dim in ml.ml_iter(dimVals):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, getNullVectors, discA, tol, nullity)
            V = _out_0
            P = _out_1
            S = _out_2
            v = ml.ml_mtimes(V, ml.ml_get(coeff, ml.size(V, 2)))
            v = ml.ml_dispatch('partition', discA, ml.ml_mtimes(P, v))
            vscale = ml.zeros(1, ml.sum(isFun))
            isDone = ml.ml_dispatch('testConvergence', discA, ml.ml_get(v, isFun), vscale, prefs)
            if ml.ml_bool(ml.all(isDone)):
                break
            else:
                _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(discA, 'dimension'), dim, ml.ml_not(isDone))
                discA = ml.ml_setfield(discA, 'dimension', _nested_tmp)
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(nullity))) and ml.ml_bool(ml.ml_gt(ml.max(S), tol)))):
            ml.warning('CHEBFUN:linop:null:nullity', ml.ml_horzcat('Number of requested null-vectors exceeds computed ', 'nullity of the operator.\\n', '(Relative) singular value of ', ml.num2str(ml.norm(S, ml.inf)), ' encountered.'))
            V = ml.ml_get(V, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(ml.sum(ml.ml_lt(S, tol)), 1)))
        if ml.ml_bool(ml.isempty(V)):
            v = ml.ml_empty()
            return ml.ml_return_n(_nargout, v, S)
        v = ml.ml_dispatch('mat2fun', discA, ml.ml_mtimes(P, V))
        if ml.ml_bool(ml.ml_eq(m, 1)):
            v = ml.ml_cell_set(v, ml.qr(ml.ml_cell_get(v, 1)), 1)
            v = ml.ml_cell_set(v, ml.ml_dispatch('simplify', ml.ml_cell_get(v, 1)), 1)
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.join(*ml.ml_cell_expand(v)))
            R = _out_1
            for j in ml.ml_iter(ml.ml_colon(1, ml.numel(v))):
                v = ml.ml_cell_set(v, ml.ml_mrdivide(ml.ml_cell_get(v, j), R, 'least-squares'), j)
                v = ml.ml_cell_set(v, ml.ml_dispatch('simplify', ml.ml_cell_get(v, j)), j)
        for j in ml.ml_iter(ml.ml_colon(1, ml.numel(v))):
            v = ml.ml_cell_set(v, ml.num2cell(ml.ml_cell_get(v, j)), j)
        v = chebmatrix(ml.ml_vertcat(*ml.ml_cell_expand(v)))
        return ml.ml_return_n(_nargout, v, S)

def getNullVectors(discA: Any = _UNSET, tol: Any = _UNSET, nullity: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        V = ml.ml_empty()
        P = ml.ml_empty()
        S = ml.ml_empty()
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'matrix', discA)
        P = _out_1
        B = _out_2
        A = _out_3
        A = ml.cell2mat(A)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ml.full(A), 0)
        S = _out_1
        V = _out_2
        S = ml.ml_mrdivide(ml.diag(S), ml.ml_get(S, 1))
        if ml.ml_bool(ml.isempty(nullity)):
            idx = ml.sum(ml.ml_lt(S, tol))
            S = ml.ml_get(S, ml.ml_colon(ml.ml_add(ml.ml_sub(ml.ml_end(S, 0, 1), idx), 1), ml.ml_end(S, 0, 1)))
        else:
            idx = ml.ml_add(nullity, ml.size(B, 1))
            S = ml.ml_get(S, ml.ml_colon(ml.ml_add(ml.ml_sub(ml.ml_end(S, 0, 1), idx), 1), ml.ml_end(S, 0, 1)))
        if ml.ml_bool(ml.ml_ne(idx, 0)):
            V = ml.ml_get(V, ml.ML_COLON, ml.ml_colon(ml.ml_sub(ml.ml_add(ml.ml_end(V, 1, 2), 1), idx), ml.ml_end(V, 1, 2)))
            if ml.ml_bool(ml.ml_not(ml.isempty(B))):
                V = ml.ml_mtimes(V, ml.null(ml.ml_mtimes(B, V)))
        else:
            V = ml.ml_get(V, ml.ML_COLON, ml.ml_end(V, 1, 2))
        return ml.ml_return_n(_nargout, V, P, S)
