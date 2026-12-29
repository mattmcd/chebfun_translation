"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/root.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def root(f: Any = _UNSET, g: Any = _UNSET, h: Any = _UNSET) -> Any:
    r = ml.ml_empty()
    pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps')
    m = 161
    n = m
    p = m
    dom = ml.ml_getfield(f, 'domain')
    xx = chebpts(m, ml.ml_get(dom, ml.ml_colon(1, 2)))
    yy = chebpts(n, ml.ml_get(dom, ml.ml_colon(3, 4)))
    zz = chebpts(p, ml.ml_get(dom, ml.ml_colon(5, 6)))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, xx, yy, zz)
    xx = _out_0
    yy = _out_1
    zz = _out_2
    f = ml.ml_rdivide(f, ml.ml_getfield(f, 'vscale'))
    g = ml.ml_rdivide(g, ml.ml_getfield(g, 'vscale'))
    h = ml.ml_rdivide(h, ml.ml_getfield(h, 'vscale'))
    T = ml.ml_add(ml.ml_add(ml.ml_power(ml.ml_dispatch('chebpolyval3', f, m, n, p), 2), ml.ml_power(ml.ml_dispatch('chebpolyval3', g, m, n, p), 2)), ml.ml_power(ml.ml_dispatch('chebpolyval3', h, m, n, p), 2))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.abs(ml.ml_get(T, ml.ML_COLON)))
    ind = _out_1
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ind2sub, ml.size(T), ind)
    indX = _out_0
    indY = _out_1
    indZ = _out_2
    r = ml.ml_horzcat(ml.ml_get(xx, indX, indY, indZ), ml.ml_get(yy, indX, indY, indZ), ml.ml_get(zz, indX, indY, indZ))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'grad', f)
    diffF1 = _out_0
    diffF2 = _out_1
    diffF3 = _out_2
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'grad', g)
    diffG1 = _out_0
    diffG2 = _out_1
    diffG3 = _out_2
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'grad', h)
    diffH1 = _out_0
    diffH2 = _out_1
    diffH3 = _out_2
    Jac = (lambda diffF1=diffF1, diffF2=diffF2, diffF3=diffF3, diffG1=diffG1, diffG2=diffG2, diffG3=diffG3, diffH1=diffH1, diffH2=diffH2, diffH3=diffH3: ml.ml_anon((lambda x, y, z: ml.ml_vertcat(ml.ml_horzcat(ml.feval(diffF1, x, y, z), ml.feval(diffF2, x, y, z), ml.feval(diffF3, x, y, z)), ml.ml_horzcat(ml.feval(diffG1, x, y, z), ml.feval(diffG2, x, y, z), ml.feval(diffG3, x, y, z)), ml.ml_horzcat(ml.feval(diffH1, x, y, z), ml.feval(diffH2, x, y, z), ml.feval(diffH3, x, y, z)))), '@(x,y,z)[feval(diffF1,x,y,z),feval(diffF2,x,y,z),feval(diffF3,x,y,z)feval(diffG1,x,y,z),feval(diffG2,x,y,z),feval(diffG3,x,y,z)feval(diffH1,x,y,z),feval(diffH2,x,y,z),feval(diffH3,x,y,z)]'))()
    update = 1
    iter = 1
    while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.norm(update), ml.ml_mtimes(10, tol))) and ml.ml_bool(ml.ml_lt(iter, 10)))):
        update = ml.ml_mldivide(ml.ml_get(Jac, ml.ml_get(r, 1), ml.ml_get(r, 2), ml.ml_get(r, 3)), ml.ml_vertcat(ml.feval(f, ml.ml_get(r, 1), ml.ml_get(r, 2), ml.ml_get(r, 3)), ml.feval(g, ml.ml_get(r, 1), ml.ml_get(r, 2), ml.ml_get(r, 3)), ml.feval(h, ml.ml_get(r, 1), ml.ml_get(r, 2), ml.ml_get(r, 3))))
        r = ml.ml_sub(r, ml.ml_transpose(update))
        iter = ml.ml_add(iter, 1)
    return r
