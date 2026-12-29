"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/norm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def norm(f: Any = _UNSET, p: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, p) if _a is not _UNSET])
        normF = ml.ml_empty()
        normloc = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            p = 'fro'
        if ml.ml_bool(ml.isempty(f)):
            normF = ml.ml_empty()
        else:
            _switch_val = p
            if ml.ml_switch_match(_switch_val, 1):
                ml.error('CHEBFUN:SEPARABLEAPPROX:norm:norm', 'SEPARABLEAPPROX does not support L1-norm, yet.')
            elif ml.ml_bool(ml.ml_eq(_switch_val, 'fro')):
                normF = ml.sqrt(ml.sum(ml.ml_power(ml.svd(f), 2)))
            elif ml.ml_bool(ml.ml_eq(_switch_val, ml.inf)) or ml.ml_bool(ml.ml_eq(_switch_val, 'inf')) or ml.ml_bool(ml.ml_eq(_switch_val, 'max')):
                if ml.ml_bool(ml.isreal(f)):
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'minandmax2', f)
                    Y = _out_0
                    X = _out_1
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(Y))
                    normF = _out_0
                    idx = _out_1
                    normloc = ml.ml_get(X, idx, ml.ML_COLON)
                else:
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'minandmax2', ml.ml_times(ml.conj(f), f))
                    Y = _out_0
                    X = _out_1
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.sqrt(ml.abs(Y)))
                    normF = _out_0
                    idx = _out_1
                    normloc = ml.ml_get(X, idx, ml.ML_COLON)
            elif ml.ml_bool(ml.ml_eq(_switch_val, ml.ml_neg(ml.inf))) or ml.ml_bool(ml.ml_eq(_switch_val, '-inf')) or ml.ml_bool(ml.ml_eq(_switch_val, 'min')):
                ml.error('CHEBFUN:SEPARABLEAPPROX:norm:norm', 'SEPARABLEAPPROX does not support this norm.')
            elif ml.ml_bool(ml.ml_eq(_switch_val, 2)) or ml.ml_bool(ml.ml_eq(_switch_val, 'op')) or ml.ml_bool(ml.ml_eq(_switch_val, 'operator')):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
                C = _out_0
                D = _out_1
                R = _out_2
                L = ml.ml_mtimes(ml.ml_mtimes(C, D), ml.ml_ctranspose(R))
                s = ml.svd(L)
                normF = ml.ml_get(s, 1)
            elif ml.ml_bool(ml.ml_eq(_switch_val, 'nuc')) or ml.ml_bool(ml.ml_eq(_switch_val, 'nuclear')):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
                C = _out_0
                D = _out_1
                R = _out_2
                L = ml.ml_mtimes(ml.ml_mtimes(C, D), ml.ml_ctranspose(R))
                normF = ml.sum(ml.svd(L))
            else:
                if ml.ml_bool((ml.ml_bool(ml.isnumeric(p)) and ml.ml_bool(ml.isreal(p)))):
                    if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.round(p), p)), ml.eps)):
                        p = ml.round(p)
                        fp = ml.ml_power(f, p)
                        if ml.ml_bool(ml.ml_not(ml.mod(p, 2))):
                            normF = ml.ml_power(ml.ml_dispatch('sum2', fp), ml.ml_mrdivide(1, p))
                        else:
                            ml.error('CHEBFUN:SEPARABLEAPPROX:norm:norm', 'p-norm must have p even for now.')
                    else:
                        ml.error('CHEBFUN:SEPARABLEAPPROX:norm:norm', 'SEPARABLEAPPROX does not support this norm.')
                else:
                    ml.error('CHEBFUN:SEPARABLEAPPROX:norm:unknown', 'Unknown norm.')
        return ml.ml_return_n(_nargout, normF, normloc)
