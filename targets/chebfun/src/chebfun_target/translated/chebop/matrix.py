"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/matrix.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def matrix(L: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (L,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    if varargin is not _UNSET:
        varargin = ml.ml_copy(varargin)
    out = ml.ml_empty()
    isPrefGiven = 0
    for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(_nargin, 1))):
        item = ml.ml_cell_get(varargin, j)
        if ml.ml_bool(ml.isa(item, 'cheboppref')):
            prefs = item
            isPrefGiven = 1
    if ml.ml_bool(ml.ml_not(isPrefGiven)):
        prefs = cheboppref()
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, linop, L)
    L_linop = _out_0
    fail = _out_2
    if ml.ml_bool(fail):
        ml.error('CHEBFUN:CHEBOP:matrix:nonlinear', 'Matrix expansion is only allowed for linear CHEBOP objects.')
    prefs = ml.ml_dispatch('determineDiscretization', L, L_linop, prefs)
    L_linop = ml.ml_dispatch('deriveContinuity', L_linop)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.numel(varargin), 1)) and ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 2), 'oldschool')))):
        warnState = ml.warning('off', 'CHEBFUN:LINOP:feval:deprecated')
        out = ml.feval(L_linop, *(varargin[0] if varargin else ()))
        ml.warning(warnState)
    else:
        if ml.ml_bool(isPrefGiven):
            varargin = ml.ml_cell_set(varargin, prefs, ml.ml_sub(_nargin, 1))
        else:
            varargin = ml.ml_cell_set(varargin, prefs, _nargin)
        out = ml.ml_dispatch('matrix', L_linop, *(varargin[0] if varargin else ()))
    return out
