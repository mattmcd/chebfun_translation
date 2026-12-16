"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@opDiscretization/matrix.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def matrix(disc: Any = _UNSET, dim: Any = _UNSET, domain: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (disc, dim, domain) if _a is not _UNSET])
        if disc is not _UNSET:
            disc = ml.ml_copy(disc)
        M = ml.ml_empty()
        P = ml.ml_empty()
        B = ml.ml_empty()
        A = ml.ml_empty()
        PS = ml.ml_empty()
        if ml.ml_bool(ml.ml_gt(_nargin, 1)):
            disc = ml.ml_setfield(disc, 'dimension', dim)
        if ml.ml_bool(ml.ml_gt(_nargin, 2)):
            disc = ml.ml_setfield(disc, 'domain', domain)
        if ml.ml_bool(ml.ml_ne(ml.ml_sub(ml.length(ml.ml_getfield(disc, 'domain')), 1), ml.length(ml.ml_getfield(disc, 'dimension')))):
            if ml.ml_bool(ml.length(ml.ml_eq(ml.ml_getfield(disc, 'dimension'), 1))):
                dim = ml.ml_getfield(disc, 'dimension')
                dom = ml.ml_getfield(disc, 'domain')
                disc = ml.ml_setfield(disc, 'dimension', ml.repmat(dim, 1, ml.ml_sub(ml.length(dom), 1)))
            else:
                ml.error('CHEBFUN:OPDISCRETIZATION:matrix:subIntDim', 'Must specify one dimension value for each subinterval.')
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargout, 1)) and ml.ml_bool(ml.ml_not(ml.isa(ml.ml_getfield(disc, 'source'), 'linop'))))):
            ml.error('CHEBFUN:OPDISCRETIZATION:matrix:matrix', 'MATRIX() of a %s can only return one output.', ml.class_(ml.ml_getfield(disc, 'source')))
        if ml.ml_bool(ml.any(ml.isinf(ml.ml_getfield(disc, 'domain')))):
            ml.error('CHEBFUN:OPDISCRETIZATION:matrix:isinf', 'Discretization on unbounded domains is not supported.')
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'instantiate', disc)
        A = _out_0
        S = _out_1
        if ml.ml_bool(ml.isa(ml.ml_getfield(disc, 'source'), 'linop')):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'reduce', disc, A, S)
            PA = _out_0
            P = _out_1
            PS = _out_2
            B = ml.ml_dispatch('getConstraints', disc)
            M = ml.ml_vertcat(B, PA)
        else:
            if ml.ml_bool(ml.iscell(A)):
                M = ml.cell2mat(A)
            else:
                M = A
        return ml.ml_return_n(_nargout, M, P, B, A, PS)
