"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/rotate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rotate(f: Any = _UNSET, phi: Any = _UNSET, theta: Any = _UNSET, psi: Any = _UNSET, method: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, phi, theta, psi, method) if _a is not _UNSET])
    lam = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        return f
    elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
        theta = 0
        psi = 0
    elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
        psi = 0
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_eq(_nargin, 4)):
        method = 'nufft'
    n = ml.max(m, n)
    m = ml.ml_add(n, ml.mod(n, 2))
    n = ml.ml_add(ml.ceil(ml.ml_mrdivide(n, 2)), 2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, trigpts(m, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)), ml.linspace(0, ml.pi, n))
    lam = _out_0
    th = _out_1
    lam = ml.ml_set_cow(lam, 0, 1, ml.ML_COLON)
    lam = ml.ml_set_cow(lam, 0, n, ml.ML_COLON)
    x = ml.ml_times(ml.cos(lam), ml.sin(th))
    y = ml.ml_times(ml.sin(lam), ml.sin(th))
    z = ml.cos(th)
    D = ml.ml_vertcat(ml.ml_horzcat(ml.cos(phi), ml.sin(phi), 0), ml.ml_horzcat(ml.ml_neg(ml.sin(phi)), ml.cos(phi), 0), ml.ml_horzcat(0, 0, 1))
    C = ml.ml_vertcat(ml.ml_horzcat(1, 0, 0), ml.ml_horzcat(0, ml.cos(theta), ml.sin(theta)), ml.ml_horzcat(0, ml.ml_neg(ml.sin(theta)), ml.cos(theta)))
    B = ml.ml_vertcat(ml.ml_horzcat(ml.cos(psi), ml.sin(psi), 0), ml.ml_horzcat(ml.ml_neg(ml.sin(psi)), ml.cos(psi), 0), ml.ml_horzcat(0, 0, 1))
    R = ml.ml_mtimes(ml.ml_mtimes(B, C), D)
    u = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_get(R, 1, 1), x), ml.ml_mtimes(ml.ml_get(R, 1, 2), y)), ml.ml_mtimes(ml.ml_get(R, 1, 3), z))
    v = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_get(R, 2, 1), x), ml.ml_mtimes(ml.ml_get(R, 2, 2), y)), ml.ml_mtimes(ml.ml_get(R, 2, 3), z))
    w = ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_get(R, 3, 1), x), ml.ml_mtimes(ml.ml_get(R, 3, 2), y)), ml.ml_mtimes(ml.ml_get(R, 3, 3), z))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.cart2sph, u, v, w)
    lam = _out_0
    th = _out_1
    th = ml.ml_sub(ml.ml_mrdivide(ml.pi, 2), th)
    if ml.ml_bool(ml.strcmpi(method, 'nufft')):
        g = ml.real(ml.ml_dispatch('fastSphereEval', f, lam, th))
        f = spherefun(g)
    elif ml.ml_bool(ml.strcmpi(method, 'feval')):
        g = ml.feval(f, lam, th)
        f = spherefun(g)
    else:
        ml.error('Unrecognized algorithm.')
    f = ml.ml_dispatch('simplify', f)
    return f
