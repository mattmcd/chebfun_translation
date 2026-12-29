"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/sampleTest.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sampleTest(f: Any = _UNSET, sampleOP: Any = _UNSET, tol: Any = _UNSET, flag: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    dom = ml.ml_getfield(f, 'domain')
    n = 30
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, halton, n, dom)
    xeval = _out_0
    yeval = _out_1
    zeval = _out_2
    vFun = ml.feval(f, xeval, yeval, zeval)
    vOp = ml.feval(sampleOP, xeval, yeval, zeval)
    if ml.ml_bool(ml.any(ml.ml_gt(ml.max(ml.abs(ml.ml_sub(vOp, vFun))), ml.ml_mtimes(100, tol)))):
        pass_ = ml.false
    else:
        pass_ = ml.true
    return pass_

def halton(numpts: Any = _UNSET, domain: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        y = ml.ml_empty()
        z = ml.ml_empty()
        H = ml.ml_empty()
        ndims = 3
        p = ml.ml_horzcat(2, 3, 5, 7, 11, 13)
        H = ml.zeros(numpts, ndims)
        for k in ml.ml_iter(ml.ml_colon(1, ndims)):
            N = ml.ml_get(p, k)
            v1 = 0
            v2 = ml.ml_colon(0, ml.ml_sub(N, 1))
            lv1 = 1
            while ml.ml_bool(ml.ml_le(lv1, numpts)):
                v2 = ml.ml_mrdivide(ml.ml_get(v2, ml.ml_colon(1, ml.max(2, ml.min(N, ml.ceil(ml.ml_mrdivide(ml.ml_add(numpts, 1), lv1)))))), N)
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, v2, v1)
                x1 = _out_0
                x2 = _out_1
                v1 = ml.ml_add(x1, x2)
                v1 = ml.ml_get(v1, ml.ML_COLON)
                lv1 = ml.length(v1)
            H = ml.ml_set_cow(H, ml.ml_get(v1, ml.ml_colon(2, ml.ml_add(numpts, 1))), ml.ML_COLON, k)
        x = ml.ml_get(H, ml.ML_COLON, 1)
        x = ml.ml_add(ml.ml_mtimes(ml.ml_sub(ml.ml_get(domain, 2), ml.ml_get(domain, 1)), x), ml.ml_get(domain, 1))
        y = ml.ml_get(H, ml.ML_COLON, 2)
        y = ml.ml_add(ml.ml_mtimes(ml.ml_sub(ml.ml_get(domain, 4), ml.ml_get(domain, 3)), y), ml.ml_get(domain, 3))
        z = ml.ml_get(H, ml.ML_COLON, 3)
        z = ml.ml_add(ml.ml_mtimes(ml.ml_sub(ml.ml_get(domain, 6), ml.ml_get(domain, 5)), z), ml.ml_get(domain, 5))
        return ml.ml_return_n(_nargout, x, y, z)
