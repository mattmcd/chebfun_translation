"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@opDiscretization/merge.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def merge(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        varargout = ml.ml_cell()
        dom = ml.ml_empty()
        dimension = 0
        dimAdjust = 0
        projOrder = 0
        varargout = varargin
        for k in ml.ml_iter(ml.ml_colon(1, _nargin)):
            disc = ml.ml_cell_get(varargin, k)
            dom = domain.merge(dom, ml.ml_getfield(disc, 'domain'))
            dimAdjust = mymax(dimAdjust, ml.ml_getfield(disc, 'dimAdjust'))
            projOrder = mymax(projOrder, ml.ml_getfield(disc, 'projOrder'))
            numInt = ml.ml_sub(ml.length(dom), 1)
            ld1 = ml.length(dimension)
            dimension = ml.ml_horzcat(dimension, ml.repmat(ml.ml_get(dimension, ml.ml_end(dimension, 0, 1)), 1, ml.ml_sub(numInt, ld1)))
            ld2 = ml.length(ml.ml_getfield(disc, 'dimension'))
            if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(disc, 'dimension')))):
                temp = ml.ml_horzcat(ml.ml_getfield(disc, 'dimension'), ml.repmat(ml.ml_get(ml.ml_getfield(disc, 'dimension', False), ml.ml_end(ml.ml_getfield(disc, 'dimension', False), 0, 1)), 1, ml.ml_sub(numInt, ld2)))
            dimension = mymax(dimension, temp)
        for k in ml.ml_iter(ml.ml_colon(1, _nargin)):
            _nested_tmp = ml.ml_setfield(ml.ml_cell_get(varargout, k), 'domain', dom)
            varargout = ml.ml_cell_set(varargout, _nested_tmp, k)
            _nested_tmp = ml.ml_setfield(ml.ml_cell_get(varargout, k), 'dimension', dimension)
            varargout = ml.ml_cell_set(varargout, _nested_tmp, k)
            _nested_tmp = ml.ml_setfield(ml.ml_cell_get(varargout, k), 'dimAdjust', dimAdjust)
            varargout = ml.ml_cell_set(varargout, _nested_tmp, k)
            _nested_tmp = ml.ml_setfield(ml.ml_cell_get(varargout, k), 'projOrder', projOrder)
            varargout = ml.ml_cell_set(varargout, _nested_tmp, k)
        return ml.ml_unpack_varargout(varargout, _nargout)

def mymax(a: Any = _UNSET, b: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(a)):
        out = b
    elif ml.ml_bool(ml.isempty(b)):
        out = a
    else:
        out = ml.max(a, b)
    return out
