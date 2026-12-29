"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/trigcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def trigcoeffs(f: Any = _UNSET, N: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, N) if _a is not _UNSET])
        varargout = ml.ml_cell()
        C = ml.ml_empty()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell()
            return ml.ml_unpack_varargout(varargout, _nargout)
        numFuns = ml.numel(ml.ml_getfield(f, 'funs'))
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            if ml.ml_bool(ml.ml_gt(numFuns, 1)):
                ml.error('CHEBFUN:CHEBFUN:trigcoeffs:inputN', 'Input N is required for piecewise CHEBFUN objects.')
            elif ml.ml_bool(ml.ml_not(ml.ml_dispatch('isPeriodicTech', f))):
                ml.error('CHEBFUN:CHEBFUN:trigcoeffs:chebfun', 'trigcoeffs(<chebfun>,N) is allowed but not trigcoeffs(<chebfun>).')
            else:
                N = ml.length(f)
        if ml.ml_bool(ml.ml_le(N, 0)):
            varargout = ml.ml_cell()
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isscalar(N))) or ml.ml_bool(ml.isnan(N)))):
            ml.error('CHEBFUN:CHEBFUN:trigcoeffs:inputN', 'Input N must be a scalar.')
        if ml.ml_bool(ml.any(ml.isinf(ml.ml_getfield(f, 'domain')))):
            ml.error('CHEBFUN:CHEBFUN:trigcoeffs:infint', 'Infinite intervals are not supported here.')
        numFuns = ml.numel(ml.ml_getfield(f, 'funs'))
        if ml.ml_bool(ml.ml_ne(numFuns, 1)):
            f = ml.ml_dispatch('merge', f)
            numFuns = ml.numel(ml.ml_getfield(f, 'funs'))
        d = ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1)))
        L = ml.diff(d)
        if ml.ml_bool(ml.ml_eq(ml.mod(N, 2), 1)):
            modes = ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(ml.ml_sub(N, 1)), 2), ml.ml_mrdivide(ml.ml_sub(N, 1), 2))
        else:
            modes = ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(N), 2), ml.ml_sub(ml.ml_mrdivide(N, 2), 1))
        if ml.ml_bool(ml.ml_eq(numFuns, 1)):
            C = ml.ml_dispatch('trigcoeffs', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), N)
        else:
            omega = ml.ml_mrdivide(ml.ml_mtimes(2, ml.pi), L)
            x = chebfun('x', d)
            numCols = ml.ml_dispatch('numColumns', f)
            C = ml.zeros(N, numCols)
            f = ml.mat2cell(f)
            for j in ml.ml_iter(ml.ml_colon(1, numCols)):
                coeffsIndex = 1
                for k in ml.ml_iter(modes):
                    F = ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), k), omega), x))
                    I = ml.ml_times(ml.ml_cell_get(f, j), F)
                    C = ml.ml_set_cow(C, ml.ml_mtimes(ml.ml_mrdivide(1, L), ml.sum(I)), coeffsIndex, j)
                    coeffsIndex = ml.ml_add(coeffsIndex, 1)
        change_variables = ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), modes), 2), ml.pi), ml.ml_add(ml.ml_get(d, 1), ml.ml_mrdivide(L, 2))), L))
        C = ml.bsxfun(ml.ml_times, C, ml.ml_transpose(change_variables))
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell_set(varargout, C, 1)
        else:
            fisOdd = ml.mod(N, 2)
            if ml.ml_bool(fisOdd):
                zeroMode = ml.ml_mrdivide(ml.ml_add(N, 1), 2)
                A = ml.ml_vertcat(ml.ml_get(C, zeroMode, ml.ML_COLON), ml.ml_add(ml.ml_get(C, ml.ml_colon(ml.ml_sub(zeroMode, 1), 1, ml.ml_neg(1)), ml.ML_COLON), ml.ml_get(C, ml.ml_colon(ml.ml_add(zeroMode, 1), N), ml.ML_COLON)))
                B = ml.ml_mtimes(1j, ml.ml_sub(ml.ml_get(C, ml.ml_colon(ml.ml_add(zeroMode, 1), N), ml.ML_COLON), ml.ml_get(C, ml.ml_colon(ml.ml_sub(zeroMode, 1), 1, ml.ml_neg(1)), ml.ML_COLON)))
            else:
                zeroMode = ml.ml_add(ml.ml_mrdivide(N, 2), 1)
                A = ml.ml_vertcat(ml.ml_get(C, zeroMode, ml.ML_COLON), ml.ml_add(ml.ml_get(C, ml.ml_colon(ml.ml_sub(zeroMode, 1), 2, ml.ml_neg(1)), ml.ML_COLON), ml.ml_get(C, ml.ml_colon(ml.ml_add(zeroMode, 1), N), ml.ML_COLON)), ml.ml_get(C, 1, ml.ML_COLON))
                B = ml.ml_mtimes(1j, ml.ml_sub(ml.ml_get(C, ml.ml_colon(ml.ml_add(zeroMode, 1), N), ml.ML_COLON), ml.ml_get(C, ml.ml_colon(ml.ml_sub(zeroMode, 1), 2, ml.ml_neg(1)), ml.ML_COLON)))
            if ml.ml_bool(ml.isreal(f)):
                A = ml.real(A)
                B = ml.real(B)
            varargout = ml.ml_cell_set(varargout, A, 1)
            varargout = ml.ml_cell_set(varargout, B, 2)
        return ml.ml_unpack_varargout(varargout, _nargout)
