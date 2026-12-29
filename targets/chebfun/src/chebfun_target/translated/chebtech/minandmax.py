"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/minandmax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def minandmax(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        vals = ml.ml_empty()
        pos = ml.ml_empty()
        if ml.ml_bool(ml.ml_not(ml.isreal(f))):
            realf = ml.real(f)
            imagf = ml.imag(f)
            h = ml.ml_add(ml.ml_times(realf, realf), ml.ml_times(imagf, imagf))
            h = ml.ml_dispatch('simplify', h)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, h)
            ignored = _out_0
            pos = _out_1
            vals = ml.feval(f, pos)
            vals = ml.ml_get(vals, ml.ML_COLON, ml.ml_colon(1, ml.ml_end(vals, 1, 2), ml.ml_add(ml.size(pos, 2), 1)))
            return ml.ml_return_n(_nargout, vals, pos)
        fp = ml.diff(f)
        xpts = f.points()
        sizef2 = ml.size(f, 2)
        if ml.ml_bool(ml.ml_eq(sizef2, 1)):
            _out_0, _out_1 = ml.ml_call_nargout(2, minandmaxColumn, f, fp, xpts)
            vals = _out_0
            pos = _out_1
        else:
            pos = ml.zeros(2, sizef2)
            vals = ml.zeros(2, sizef2)
            g = ml.mat2cell(f)
            gp = ml.mat2cell(fp)
            for k in ml.ml_iter(ml.ml_colon(1, sizef2)):
                _out_0, _out_1 = ml.ml_call_nargout(2, minandmaxColumn, ml.ml_cell_get(g, k), ml.ml_cell_get(gp, k), xpts)
                vals = ml.ml_set_cow(vals, _out_0, ml.ML_COLON, k)
                pos = ml.ml_set_cow(pos, _out_1, ml.ML_COLON, k)
        return ml.ml_return_n(_nargout, vals, pos)

def minandmaxColumn(f: Any = _UNSET, fp: Any = _UNSET, xpts: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        vals = ml.ml_empty()
        pos = ml.ml_empty()
        pos = ml.ml_vertcat(0, 0)
        vals = ml.ml_vertcat(0, 0)
        if ml.ml_bool(ml.ml_eq(ml.length(f), 1)):
            vals = ml.feval(f, pos)
            return ml.ml_return_n(_nargout, vals, pos)
        r = ml.roots(fp)
        r = ml.ml_vertcat(ml.ml_neg(1), r, 1)
        v = ml.feval(f, r)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, v)
        vals = ml.ml_set_cow(vals, _out_0, 1)
        index = _out_1
        pos = ml.ml_set_cow(pos, ml.ml_get(r, index), 1)
        values = f.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.ml_vertcat(ml.ml_get(vals, 1), values))
        vmin = _out_0
        vindex = _out_1
        if ml.ml_bool(ml.ml_lt(vmin, ml.ml_get(vals, 1))):
            vals = ml.ml_set_cow(vals, vmin, 1)
            pos = ml.ml_set_cow(pos, ml.ml_get(xpts, ml.ml_sub(vindex, 1)), 1)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, v)
        vals = ml.ml_set_cow(vals, _out_0, 2)
        index = _out_1
        pos = ml.ml_set_cow(pos, ml.ml_get(r, index), 2)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.ml_vertcat(ml.ml_get(vals, 2), values))
        vmax = _out_0
        vindex = _out_1
        if ml.ml_bool(ml.ml_gt(vmax, ml.ml_get(vals, 2))):
            vals = ml.ml_set_cow(vals, vmax, 2)
            pos = ml.ml_set_cow(pos, ml.ml_get(xpts, ml.ml_sub(vindex, 1)), 2)
        return ml.ml_return_n(_nargout, vals, pos)
