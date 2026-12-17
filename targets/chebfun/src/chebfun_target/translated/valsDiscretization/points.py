"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@valsDiscretization/points.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def points(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        t = ml.ml_empty()
        varargout = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 2)):
            disc = ml.ml_cell_get(varargin, 1)
            pointsFun = ml.ml_cell_get(varargin, 2)
            d = ml.ml_getfield(disc, 'domain')
            n = ml.ml_getfield(disc, 'dimension')
        elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
            d = ml.ml_cell_get(varargin, 1)
            n = ml.ml_cell_get(varargin, 2)
            pointsFun = ml.ml_cell_get(varargin, 3)
        else:
            ml.error('CHEBFUN:VALSDISCRETIZATION:points:nargin', 'Must be called with two or three arguments.')
        numInt = ml.length(n)
        x = ml.cell(numInt, 1)
        w = ml.cell(1, numInt)
        v = ml.cell(numInt, 1)
        t = ml.cell(numInt, 1)
        for k in ml.ml_iter(ml.ml_colon(1, numInt)):
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(k, 1)) or ml.ml_bool(ml.ml_ne(ml.ml_get(n, k), ml.ml_get(n, ml.ml_sub(k, 1)))))):
                _cell_idx = ml.ml_colon(1, _nargout)
                varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_get, pointsFun, ml.ml_get(n, k)), _cell_idx)
                x0 = ml.ml_cell_get(varargout, 1)
            x = ml.ml_cell_set(x, ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(d, ml.ml_add(k, 1)), ml.ml_add(x0, 1)), 2), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(d, k), ml.ml_sub(1, x0)), 2)), k)
            if ml.ml_bool(ml.ml_gt(_nargout, 1)):
                dif = ml.ml_mrdivide(ml.ml_sub(ml.ml_get(d, ml.ml_add(k, 1)), ml.ml_get(d, k)), 2)
                w = ml.ml_cell_set(w, ml.ml_mtimes(ml.ml_cell_get(varargout, 2), dif), k)
                if ml.ml_bool(ml.ml_gt(_nargout, 2)):
                    v = ml.ml_cell_set(v, ml.ml_cell_get(varargout, 3), k)
                    if ml.ml_bool(ml.ml_gt(_nargout, 3)):
                        t = ml.ml_cell_set(t, ml.ml_cell_get(varargout, 4), k)
        x = ml.cell2mat(x)
        if ml.ml_bool(ml.ml_gt(_nargout, 1)):
            w = ml.cell2mat(w)
            if ml.ml_bool(ml.ml_gt(_nargout, 2)):
                v = ml.cell2mat(v)
            if ml.ml_bool(ml.ml_gt(_nargout, 3)):
                t = ml.cell2mat(t)
        return ml.ml_return_n(_nargout, x, w, v, t)
