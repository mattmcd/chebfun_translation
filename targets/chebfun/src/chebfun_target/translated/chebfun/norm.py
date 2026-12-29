"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/norm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def norm(f: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, n) if _a is not _UNSET])
        if f is not _UNSET:
            f = ml.ml_copy(f)
        normF = ml.ml_empty()
        normLoc = ml.ml_empty()
        if ml.ml_bool(ml.isempty(f)):
            normF = 0
            return ml.ml_return_n(_nargout, normF, normLoc)
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            n = 'fro'
        normLoc = ml.ml_empty()
        if ml.ml_bool(ml.ml_gt(ml.numel(f), 1)):
            numCols = ml.numel(f)
        else:
            numCols = ml.size(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 2)
        if ml.ml_bool(ml.ml_eq(numCols, 1)):
            _switch_val = n
            if ml.ml_switch_match(_switch_val, 1):
                if ml.ml_bool(ml.ml_eq(_nargout, 2)):
                    ml.error('CHEBFUN:CHEBFUN:norm:argout', 'Cannot return two outputs for 1-norms')
                normF = ml.sum(ml.abs(f))
            elif ml.ml_bool(ml.ml_eq(_switch_val, 2)) or ml.ml_bool(ml.ml_eq(_switch_val, 'fro')):
                if ml.ml_bool(ml.ml_eq(_nargout, 2)):
                    ml.error('CHEBFUN:CHEBFUN:norm:argout', "Cannot return two outputs for 'fro'-norms")
                f = ml.ml_setfield(f, 'isTransposed', 0)
                normF = ml.sqrt(ml.abs(ml.ml_dispatch('innerProduct', f, f)))
            elif ml.ml_bool(ml.ml_eq(_switch_val, ml.inf)) or ml.ml_bool(ml.ml_eq(_switch_val, 'inf')):
                if ml.ml_bool(ml.isreal(f)):
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
                    normF = _out_0
                    normLoc = _out_1
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(normF))
                    normF = _out_0
                    idx = _out_1
                    normLoc = ml.ml_get(normLoc, idx)
                else:
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.ml_times(ml.conj(f), f))
                    normF = _out_0
                    normLoc = _out_1
                    normF = ml.sqrt(normF)
            elif ml.ml_bool(ml.ml_eq(_switch_val, ml.ml_neg(ml.inf))) or ml.ml_bool(ml.ml_eq(_switch_val, '-inf')):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.ml_times(ml.conj(f), f))
                normF = _out_0
                normLoc = _out_1
                normF = ml.sqrt(normF)
            else:
                if ml.ml_bool((ml.ml_bool(ml.isnumeric(n)) and ml.ml_bool(ml.isreal(n)))):
                    if ml.ml_bool(ml.ml_eq(_nargout, 2)):
                        ml.error('CHEBFUN:CHEBFUN:norm:argout', 'Cannot return two outputs for p-norms.')
                    if ml.ml_bool(ml.ml_eq(ml.mod(n, 2), 0)):
                        normF = ml.ml_mpower(ml.sum(ml.ml_power(ml.ml_times(ml.conj(f), f), ml.ml_mrdivide(n, 2))), ml.ml_mrdivide(1, n))
                    else:
                        normF = ml.ml_mpower(ml.sum(ml.ml_power(ml.abs(f), n)), ml.ml_mrdivide(1, n))
                else:
                    ml.error('CHEBFUN:CHEBFUN:norm:unknownNorm', "The only matrix norms available are 1, 2, inf, and 'fro'.")
        else:
            if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
                f = ml.ml_transpose(f)
            _switch_val = n
            if ml.ml_switch_match(_switch_val, 1):
                f = ml.mat2cell(f)
                normF = ml.zeros(1, ml.numel(f))
                for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
                    normF = ml.ml_set_cow(normF, ml.norm(ml.ml_cell_get(f, k), 1), k)
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, normF)
                normF = _out_0
                normLoc = _out_1
            elif ml.ml_switch_match(_switch_val, 2):
                if ml.ml_bool(ml.ml_eq(_nargout, 2)):
                    ml.error('CHEBFUN:CHEBFUN:norm:argout', ml.ml_horzcat('Cannot return two outputs for 2-norms of ', 'array-valued CHEBFUNs.'))
                s = ml.svd(f, 0)
                normF = ml.ml_get(s, 1)
            elif ml.ml_switch_match(_switch_val, 'fro'):
                if ml.ml_bool(ml.ml_eq(_nargout, 2)):
                    ml.error('CHEBFUN:CHEBFUN:norm:argout', ml.ml_horzcat("Cannot return two outputs for 'fro'-norms of ", 'array-valued CHEBFUNs.'))
                normF = ml.sqrt(ml.sum(ml.sum(ml.ml_times(f, ml.conj(f)))))
            elif ml.ml_bool(ml.ml_eq(_switch_val, 'inf')) or ml.ml_bool(ml.ml_eq(_switch_val, ml.inf)):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.sum(ml.abs(f), 2))
                normF = _out_0
                normLoc = _out_1
            elif ml.ml_bool(ml.ml_eq(_switch_val, '-inf')) or ml.ml_bool(ml.ml_eq(_switch_val, ml.ml_neg(ml.inf))):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.sum(ml.abs(f), 2))
                normF = _out_0
                normLoc = _out_1
            else:
                if ml.ml_bool((ml.ml_bool(ml.isnumeric(n)) and ml.ml_bool(ml.isreal(n)))):
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.sum(ml.ml_power(ml.abs(f), n), 2))
                    normF = _out_0
                    normLoc = _out_1
                    normF = ml.ml_mpower(normF, ml.ml_mrdivide(1, n))
                else:
                    ml.error('CHEBFUN:CHEBFUN:norm:unknownNorm', "The only matrix norms available are 1, 2, inf, and 'fro'.")
        normF = ml.real(normF)
        return ml.ml_return_n(_nargout, normF, normLoc)
