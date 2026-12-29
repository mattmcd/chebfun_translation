"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/sample.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sample(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        X = ml.ml_empty()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell((ml.ml_empty(),))
            return X
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, f)
            m = _out_0
            n = _out_1
            p = _out_2
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) or ml.ml_bool(ml.ml_eq(_nargin, 3)))):
            ml.error('CHEBFUN:BALLFUN:sample:inputs', 'Dimension not specified.')
        else:
            m = ml.ml_cell_get(varargin, 1)
            n = ml.ml_cell_get(varargin, 2)
            p = ml.ml_cell_get(varargin, 3)
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_le(m, 0)) or ml.ml_bool(ml.ml_le(n, 0)))) or ml.ml_bool(ml.ml_le(p, 0)))):
                ml.error('CHEBFUN:BALLFUN:sample:inputs', ml.ml_horzcat('Number of sample ', 'points must be positive.'))
        r = chebpts(ml.ml_sub(ml.ml_mtimes(2, m), 1))
        r = ml.ml_get(r, ml.ml_colon(m, ml.ml_end(r, 0, 1)))
        l = ml.ml_mtimes(ml.pi, trigpts(n))
        t = ml.ml_mtimes(ml.pi, ml.linspace(0, 1, p))
        X = ml.ml_dispatch('fevalm', f, r, l, t)
        return X
