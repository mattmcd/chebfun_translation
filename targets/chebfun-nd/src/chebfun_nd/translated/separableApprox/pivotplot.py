"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/pivotplot.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def pivotplot(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            ml.error('CHEBFUN:SEPARABLEAPPROX:pivotplot:empty', 'Empty SEPARABLEAPPROX has no pivots to plot')
        scaleTypeLog = ml.false
        if ml.ml_bool(ml.ml_gt(_nargin, 1)):
            for j in ml.ml_iter(ml.ml_colon(1, ml.length(varargin))):
                if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, j), 'loglog')):
                    scaleTypeLog = ml.true
                    varargin = ml.ml_set_cow(varargin, ml.ml_empty(), j)
                    break
        plotData = ml.abs(ml.ml_dispatch('pivots', f))
        holdState = ml.ishold()
        if ml.ml_bool(ml.ml_not(scaleTypeLog)):
            h = ml.semilogy(plotData, *(varargin[0] if varargin else ()))
        else:
            h = ml.loglog(plotData, *(varargin[0] if varargin else ()))
        if ml.ml_bool(ml.ml_not(holdState)):
            # command: hold off
            pass
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            varargout = ml.ml_cell((h,))
        return ml.ml_unpack_varargout(varargout, _nargout)
