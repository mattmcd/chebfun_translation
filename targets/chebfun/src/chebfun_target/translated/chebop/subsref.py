"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/subsref.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def subsref(N: Any = _UNSET, index: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if N is not _UNSET:
            N = ml.ml_copy(N)
        varargout = ml.ml_cell()
        idx = ml.ml_getfield(ml.ml_get(index, 1), 'subs')
        _switch_val = ml.ml_getfield(ml.ml_get(index, 1), 'type')
        if ml.ml_switch_match(_switch_val, '.'):
            if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.length(index), 1)) and ml.ml_bool(ml.any(ml.strcmp(idx, ml.ml_cell(('lbc', 'rbc', 'bc', 'op', 'init'))))))):
                N = ml.ml_setfield(N, 'op', ml.ml_getfield(N, str(idx)))
                varargout = ml.ml_cell((ml.feval(N, *ml.ml_cell_expand(ml.ml_getfield(ml.ml_get(index, 2), 'subs'))),))
                return ml.ml_unpack_varargout(varargout, _nargout)
            varargout = ml.ml_cell((ml.ml_getfield(N, str(idx)),))
            if ml.ml_bool(ml.ml_gt(ml.length(index), 1)):
                fun = (lambda index=index: (lambda v: ml.ml_dispatch('subsref', v, ml.ml_get(index, ml.ml_colon(2, ml.ml_end(index, 0, 1))))))()
                varargout = ml.cellfun(fun, varargout, 'uniform', ml.false)
        elif ml.ml_switch_match(_switch_val, '()'):
            varargout = ml.ml_cell_set(varargout, ml.feval(N, *ml.ml_cell_expand(idx)), 1)
        else:
            ml.error('CHEBFUN:CHEBOP:subsref:indexType', ml.ml_horzcat('Unexpected index type encountered: ', ml.ml_getfield(ml.ml_get(index, 1), 'type')))
        return ml.ml_unpack_varargout(varargout, _nargout)
