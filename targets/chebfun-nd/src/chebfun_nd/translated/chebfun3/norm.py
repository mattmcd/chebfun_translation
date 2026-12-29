"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/norm.m via matlab-backends (NumPy)."""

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
                ml.error('CHEBFUN:CHEBFUN3:norm:norm', 'CHEBFUN3 does not support L1-norm')
            elif ml.ml_bool(ml.ml_eq(_switch_val, 2)):
                ml.error('CHEBFUN:CHEBFUN3:norm:norm', 'Not implemented')
            elif ml.ml_bool(ml.ml_eq(_switch_val, 'fro')):
                sv = ml.ml_dispatch('hosvd', f)
                normF = ml.norm(ml.ml_cell_get(sv, 1), 'fro')
            elif ml.ml_bool(ml.ml_eq(_switch_val, ml.inf)) or ml.ml_bool(ml.ml_eq(_switch_val, 'inf')) or ml.ml_bool(ml.ml_eq(_switch_val, 'max')):
                if ml.ml_bool(ml.isreal(f)):
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'minandmax3', f)
                    vals = _out_0
                    locs = _out_1
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(vals))
                    normF = _out_0
                    idx = _out_1
                    normloc = ml.ml_get(locs, idx, ml.ML_COLON)
                else:
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'minandmax3', ml.ml_times(ml.conj(f), f))
                    vals = _out_0
                    locs = _out_1
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.sqrt(ml.abs(vals)))
                    normF = _out_0
                    idx = _out_1
                    normloc = ml.ml_get(locs, idx, ml.ML_COLON)
            elif ml.ml_bool(ml.ml_eq(_switch_val, ml.ml_neg(ml.inf))) or ml.ml_bool(ml.ml_eq(_switch_val, '-inf')) or ml.ml_bool(ml.ml_eq(_switch_val, 'min')):
                ml.error('CHEBFUN:CHEBFUN3:norm:norm', 'Not implemented.')
            elif ml.ml_bool(ml.ml_eq(_switch_val, 'op')) or ml.ml_bool(ml.ml_eq(_switch_val, 'operator')):
                ml.error('CHEBFUN:CHEBFUN3:norm:norm', 'Not implemented.')
            else:
                if ml.ml_bool((ml.ml_bool(ml.isnumeric(p)) and ml.ml_bool(ml.isreal(p)))):
                    if ml.ml_bool(ml.ml_eq(ml.mod(p, 2), 0)):
                        normF = ml.ml_mpower(ml.ml_dispatch('sum3', ml.ml_power(ml.ml_times(ml.conj(f), f), ml.ml_mrdivide(p, 2))), ml.ml_mrdivide(1, p))
                    else:
                        ml.error('CHEBFUN:CHEBFUN3:norm:norm', 'Not implemented.')
                else:
                    ml.error('CHEBFUN:CHEBFUN3:norm:unknown', 'Unknown norm.')
        return ml.ml_return_n(_nargout, normF, normloc)
