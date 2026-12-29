"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/chebfun2eps.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebfun2eps(val: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (val,) if _a is not _UNSET])
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            varargout = ml.ml_cell_set(varargout, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'), 1)
        else:
            if ml.ml_bool(ml.strcmpi(val, 'factory')):
                chebfunpref.setDefaults(ml.ml_cell(('cheb2Prefs', 'chebfun2eps')), 'factory')
            else:
                val = ml.eval(ml.ml_horzcat('val=', val, ';'))
                if ml.ml_bool(ml.isnumeric(val)):
                    chebfunpref.setDefaults(ml.ml_cell(('cheb2Prefs', 'chebfun2eps')), val)
                else:
                    ml.error('CHEBFUN:chebfun2eps:unknownOption', 'Unknown CHEBFUN2EPS option.')
        return ml.ml_unpack_varargout(varargout, _nargout)
