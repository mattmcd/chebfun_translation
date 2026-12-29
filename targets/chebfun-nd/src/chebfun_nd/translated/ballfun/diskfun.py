"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/diskfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')
_cls_diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diskfun(f: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    g = ml.ml_empty()
    G = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = _cls_diskfun()
        return g
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, parseInputs, *(varargin[0] if varargin else ()))
    phi = _out_0
    theta = _out_1
    psi = _out_2
    c = _out_3
    if ml.ml_bool(ml.ml_gt(ml.abs(c), 1)):
        ml.error('CHEBFUN:BALLFUN:diskfun:sliceNotInBall', ml.ml_array('The specified slice does not lie in unit ball.'))
    f = ml.ml_dispatch('rotate', f, phi, theta, psi)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, f)
    m = _out_0
    n = _out_1
    m = ml.ml_sub(ml.ml_add(m, 1), ml.mod(m, 2))
    n = ml.ml_add(n, ml.mod(n, 2))
    rho = ml.ml_mtimes(chebpts(m), ml.sqrt(ml.ml_sub(1, ml.ml_mpower(c, 2))))
    rho = ml.ml_get(rho, ml.ml_colon(ml.ceil(ml.ml_mrdivide(m, 2)), ml.ml_end(rho, 0, 1)))
    lambda_ = ml.ml_mtimes(ml.pi, trigpts(n))
    r = ml.sqrt(ml.ml_add(ml.ml_power(rho, 2), ml.ml_mpower(c, 2)))
    theta = ml.atan2(rho, c)
    G = ml.zeros(ml.length(r), n)
    for i in ml.ml_iter(ml.ml_colon(1, ml.length(r))):
        G = ml.ml_set_cow(G, ml.ml_dispatch('fevalm', f, ml.ml_get(r, i), lambda_, ml.ml_get(theta, i)), i, ml.ML_COLON)
    g = _cls_diskfun(ml.real(G))
    return g

def parseInputs(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        phi = ml.ml_empty()
        theta = ml.ml_empty()
        psi = ml.ml_empty()
        c = ml.ml_empty()
        c = 0
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            phi = 0
            theta = 0
            psi = 0
        elif ml.ml_bool(ml.ischar(ml.ml_cell_get(varargin, 1))):
            phi = 0
            if ml.ml_bool(ml.strcmp(ml.ml_cell_get(varargin, 1), 'x')):
                theta = ml.ml_mrdivide(ml.ml_neg(ml.pi), 2)
                psi = ml.ml_mrdivide(ml.pi, 2)
            elif ml.ml_bool(ml.strcmp(ml.ml_cell_get(varargin, 1), 'y')):
                theta = ml.ml_mrdivide(ml.ml_neg(ml.pi), 2)
                psi = 0
            elif ml.ml_bool(ml.strcmp(ml.ml_cell_get(varargin, 1), 'z')):
                theta = 0
                psi = 0
            if ml.ml_bool(ml.ml_ge(_nargin, 2)):
                c = ml.ml_cell_get(varargin, 2)
        else:
            phi = ml.ml_cell_get(varargin, 1)
            theta = 0
            psi = 0
            if ml.ml_bool(ml.ml_ge(_nargin, 2)):
                theta = ml.ml_cell_get(varargin, 2)
            if ml.ml_bool(ml.ml_ge(_nargin, 3)):
                psi = ml.ml_cell_get(varargin, 3)
            if ml.ml_bool(ml.ml_ge(_nargin, 4)):
                c = ml.ml_cell_get(varargin, 4)
        return ml.ml_return_n(_nargout, phi, theta, psi, c)
