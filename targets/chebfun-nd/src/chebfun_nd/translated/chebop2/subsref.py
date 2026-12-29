"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/subsref.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def subsref(N: Any = _UNSET, ref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if ref is not _UNSET:
            ref = ml.ml_copy(ref)
        varargout = ml.ml_cell()
        indx = ml.ml_getfield(ml.ml_get(ref, 1), 'subs')
        _switch_val = ml.ml_getfield(ml.ml_get(ref, 1), 'type')
        if ml.ml_switch_match(_switch_val, '.'):
            if ml.ml_bool(ml.ml_eq(ml.numel(ref), 1)):
                varargout = ml.ml_cell((ml.get(N, indx),))
        elif ml.ml_switch_match(_switch_val, '()'):
            if ml.ml_bool(ml.ml_eq(ml.length(indx), 2)):
                n = ml.ml_cell_get(indx, 1)
                m = ml.ml_cell_get(indx, 2)
                CC = chebop2.discretize(N, chebfun2(0), ml.ml_add(m, 2), ml.ml_add(n, 2))
                sz = ml.ml_mtimes(ml.size(ml.ml_cell_get(CC, 1, 1), 1), ml.size(ml.ml_cell_get(CC, 1, 2), 2))
                A = ml.spalloc(sz, sz, ml.ml_add(ml.ml_mtimes(m, sz), sz))
                for jj in ml.ml_iter(ml.ml_colon(1, ml.size(CC, 1))):
                    A = ml.ml_add(A, ml.kron(ml.ml_cell_get(CC, jj, 1), ml.ml_cell_get(CC, jj, 2)))
                if ml.ml_bool(ml.ml_gt(ml.max(ml.size(A)), 100)):
                    varargout = ml.ml_cell((A,))
                else:
                    varargout = ml.ml_cell((ml.full(A),))
            elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(indx), 1)) and ml.ml_bool(ml.isa(ml.ml_cell_get(indx, 1), 'double')))):
                ref = ml.ml_setfield(ref, 'type', '()')
                ref = ml.ml_setfield(ref, 'subs', ml.ml_cell((ml.ml_cell_get(indx, 1), ml.ml_cell_get(indx, 1))))
                varargout = ml.ml_cell((ml.subsref(N, ref),))
            elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(indx), 1)) and ml.ml_bool(ml.isa(ml.ml_cell_get(indx, 1), 'chebfun2')))):
                op = ml.ml_getfield(N, 'op')
                if ml.ml_bool(ml.ml_eq(ml.nargin(op), 1)):
                    varargout = ml.ml_cell((ml.ml_get(op, ml.ml_cell_get(indx, 1)),))
                elif ml.ml_bool(ml.ml_eq(ml.nargin(op), 3)):
                    x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_getfield(N, 'domain'))
                    y = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'), ml.ml_getfield(N, 'domain'))
                    varargout = ml.ml_cell((ml.ml_get(op, x, y, ml.ml_cell_get(indx, 1)),))
                else:
                    ml.error('CHEBFUN:CHEBOP2:subsref:oparguments', 'Unknown number of arguments to differential operator.')
            else:
                ml.error('CHEBFUN:CHEBOP2:subsref:nonnumeric', 'Only numeric values and chebfun2 are recognised.')
        else:
            ml.error('CHEBFUN:CHEBOP2:subsref:unexpectedType', ml.ml_horzcat('??? Unexpected index.type of ', ml.ml_getfield(index(1), 'type')))
        return ml.ml_unpack_varargout(varargout, _nargout)
