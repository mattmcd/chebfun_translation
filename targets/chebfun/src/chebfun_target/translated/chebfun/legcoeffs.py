"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/legcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
legpoly = LazySymbol('chebfun_target.translated.legpoly', 'legpoly')
legpts = LazySymbol('chebfun_target.translated.legpts', 'legpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def legcoeffs(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    out = ml.ml_empty()
    if ml.ml_bool(ml.ml_gt(ml.numel(f), 1)):
        ml.error('CHEBFUN:CHEBFUN:legcoeffs:quasi', 'LEGCOEFFS does not support quasimatrices.')
    if ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(f, 'funs')), 1)):
        out = ml.ml_dispatch('legcoeffs', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), *(varargin[0] if varargin else ()))
    else:
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            ml.error('CHEBFUN:CHEBFUN:legcoeffs:n', 'Input is piecewise, so LEGCOEFFS() expects a second input argument.')
        out = legcoeffsPiecewise(f, *(varargin[0] if varargin else ()))
    return out

def legcoeffsPiecewise(f: Any = _UNSET, n: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    a = ml.ml_get(ml.ml_getfield(f, 'domain', False), 1)
    b = ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))
    scl = ml.ml_rdivide(2, ml.ml_add(ml.ml_mtimes(2, ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(n, 1)))), 1))
    isSimple = ml.all(ml.cellfun((lambda f: ml.isa(ml.ml_getfield(f, 'onefun'), 'chebtech')), ml.ml_getfield(f, 'funs')))
    if ml.ml_bool(isSimple):
        out = ml.zeros(n, ml.ml_dispatch('numColumns', f))
        for j in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
            yfun = ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), j)
            xdom = ml.ml_getfield(yfun, 'domain')
            zdom = ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(2, ml.ml_sub(xdom, a)), ml.ml_sub(b, a)), 1)
            _out_0, _out_1 = ml.ml_call_nargout(2, legpts, ml.max(ml.length(yfun), n), zdom)
            z = _out_0
            w = _out_1
            x = ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_add(z, 1), ml.ml_sub(b, a)), 2), a)
            vals = ml.feval(yfun, x)
            out = ml.ml_set_cow(out, ml.ml_add(ml.ml_get(out, 1, ml.ML_COLON), ml.sum(ml.ml_mtimes(ml.diag(w), vals))), 1, ml.ML_COLON)
            if ml.ml_bool(ml.ml_gt(n, 1)):
                out = ml.ml_set_cow(out, ml.ml_add(ml.ml_get(out, 2, ml.ML_COLON), ml.sum(ml.ml_mtimes(ml.diag(ml.ml_times(w, ml.ml_transpose(z))), vals))), 2, ml.ML_COLON)
            Pm2 = 1
            Pm1 = z
            for kk in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(n, 2))):
                P = ml.ml_sub(ml.ml_times(ml.ml_mtimes(ml.ml_sub(2, ml.ml_mrdivide(1, ml.ml_add(kk, 1))), Pm1), z), ml.ml_mtimes(ml.ml_sub(1, ml.ml_mrdivide(1, ml.ml_add(kk, 1))), Pm2))
                Pm2 = Pm1
                Pm1 = P
                if ml.ml_bool(ml.ml_gt(ml.size(vals, 2), 1)):
                    out = ml.ml_set_cow(out, ml.ml_add(ml.ml_get(out, ml.ml_add(kk, 2), ml.ML_COLON), ml.sum(ml.ml_transpose(ml.bsxfun((lambda u, v: ml.ml_mtimes(u, v)), ml.ml_times(w, ml.ml_transpose(P)), ml.ml_transpose(vals))))), ml.ml_add(kk, 2), ml.ML_COLON)
                else:
                    out = ml.ml_set_cow(out, ml.ml_add(ml.ml_get(out, ml.ml_add(kk, 2), ml.ML_COLON), ml.ml_mtimes(ml.ml_times(w, ml.ml_transpose(P)), vals)), ml.ml_add(kk, 2), ml.ML_COLON)
    else:
        Enorm = legpoly(ml.ml_colon(0, ml.ml_sub(n, 1)), ml.ml_horzcat(a, b))
        out = ml.ml_mtimes(ml.ml_transpose(Enorm), f)
    out = ml.bsxfun(ml.ml_rdivide, out, scl)
    return out
