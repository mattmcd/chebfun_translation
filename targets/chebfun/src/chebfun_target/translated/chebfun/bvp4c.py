"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/bvp4c.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def bvp4c(fun1: Any = _UNSET, fun2: Any = _UNSET, y0: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (fun1, fun2, y0) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        opts = ml.ml_empty()
        params = ml.ml_empty()
        params = ml.ml_cell()
        opts = ml.ml_cell()
        for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(_nargin, 3))):
            t = ml.ml_cell_get(varargin, k)
            if ml.ml_bool(ml.isstruct(t)):
                opts = ml.ml_cell_set(opts, t, 1)
            elif ml.ml_bool(ml.isnumeric(t)):
                params = ml.ml_cell_set(params, t, 1)
        if ml.ml_bool(ml.ml_not(ml.isfinite(y0))):
            ml.error('CHEBFUN:CHEBFUN:bvp4c:inf', 'BVP4C() does not currently support functions which diverge to infinity')
        n = ml.max(9, ml.length(y0))
        dom = domain(y0)
        x = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, ml.ml_end(dom, 0, 1)), n)
        f = (lambda y0=y0: (lambda x: ml.feval(y0, x)))()
        init = bvpinit(x, f, *ml.ml_cell_expand(params))
        sol = ml.ml_dispatch('bvp4c', fun1, fun2, init, *ml.ml_cell_expand(opts))
        varargout = ml.ml_cell_set(varargout, chebfun.odesol(sol, dom, *ml.ml_cell_expand(opts)), 1)
        if ml.ml_bool(ml.ml_not(ml.isempty(params))):
            varargout = ml.ml_cell_set(varargout, ml.ml_getfield(sol, 'parameters'), 2)
        return ml.ml_unpack_varargout(varargout, _nargout)
