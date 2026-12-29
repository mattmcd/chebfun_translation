"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/harmonic.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def harmonic(L: Any = _UNSET, m: Any = _UNSET, type: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (L, m, type) if _a is not _UNSET])
    Y = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(type)))):
        type = 'dirichlet'
    Lsign = ml.sign(ml.ml_add(L, 1))
    L = ml.abs(L)
    if ml.ml_bool(ml.strcmpi(type, 'dirichlet')):
        Jzero = ml.roots(chebfun((lambda L=L: ml.ml_anon((lambda x: ml.besselj(L, x)), '@(x)besselj(L,x)'))(), ml.ml_horzcat(ml.sqrt(ml.ml_add(ml.ml_mtimes(ml.ml_mpower(ml.ml_mrdivide(3, 4), 2), ml.ml_mpower(ml.pi, 2)), ml.ml_mpower(L, 2))), ml.ml_mtimes(ml.ml_add(m, ml.ml_mrdivide(L, 2)), ml.pi))))
        Jzero = ml.ml_get(Jzero, m)
        nrmlz = ml.ml_mrdivide(ml.sqrt(2), ml.ml_mtimes(ml.sqrt(ml.ml_mtimes(ml.ml_add(1, ml.double(ml.ml_eq(L, 0))), ml.pi)), ml.abs(ml.besselj(ml.ml_add(L, 1), Jzero))))
        if ml.ml_bool(ml.ml_eq(ml.abs(ml.max(0, Lsign)), 1)):
            Y = diskfun((lambda Jzero=Jzero, L=L, nrmlz=nrmlz: ml.ml_anon((lambda theta, r: ml.ml_mtimes(ml.ml_times(ml.cos(ml.ml_mtimes(L, theta)), ml.besselj(L, ml.ml_mtimes(r, Jzero))), nrmlz)), '@(theta,r)cos(L*theta).*besselj(L,r*Jzero)*nrmlz'))(), 'polar')
        else:
            Y = diskfun((lambda Jzero=Jzero, L=L, nrmlz=nrmlz: ml.ml_anon((lambda theta, r: ml.ml_mtimes(ml.ml_times(ml.sin(ml.ml_mtimes(L, theta)), ml.besselj(L, ml.ml_mtimes(r, Jzero))), nrmlz)), '@(theta,r)sin(L*theta).*besselj(L,r*Jzero)*nrmlz'))(), 'polar')
    elif ml.ml_bool(ml.strcmpi(type, 'neumann')):
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(L, 0)) and ml.ml_bool(ml.ml_eq(m, 1)))):
            Y = diskfun(1)
        else:
            Jzero = ml.roots(chebfun((lambda L=L: ml.ml_anon((lambda x: ml.ml_sub(ml.ml_mtimes(L, ml.besselj(L, x)), ml.ml_times(ml.ml_power(x, ml.min(1, L)), ml.besselj(ml.ml_add(L, 1), x)))), '@(x)L*besselj(L,x)-x.^(min(1,L)).*besselj(L+1,x)'))(), ml.ml_horzcat(L, ml.ml_mtimes(ml.ml_add(m, ml.ml_mrdivide(L, 2)), ml.pi))))
            Jzero = ml.ml_get(Jzero, m)
            nrmlz = ml.ml_mrdivide(ml.sqrt(2), ml.ml_mtimes(ml.sqrt(ml.ml_mtimes(ml.ml_mtimes(ml.ml_sub(1, ml.ml_mrdivide(ml.ml_mpower(L, 2), ml.ml_mpower(Jzero, 2))), ml.ml_add(1, ml.double(ml.ml_eq(L, 0)))), ml.pi)), ml.abs(ml.besselj(L, Jzero))))
            if ml.ml_bool(ml.ml_eq(ml.abs(ml.max(0, Lsign)), 1)):
                Y = diskfun((lambda Jzero=Jzero, L=L, nrmlz=nrmlz: ml.ml_anon((lambda theta, r: ml.ml_mtimes(ml.ml_times(ml.cos(ml.ml_mtimes(L, theta)), ml.besselj(L, ml.ml_mtimes(r, Jzero))), nrmlz)), '@(theta,r)cos(L*theta).*besselj(L,r*Jzero)*nrmlz'))(), 'polar')
            else:
                Y = diskfun((lambda Jzero=Jzero, L=L, nrmlz=nrmlz: ml.ml_anon((lambda theta, r: ml.ml_mtimes(ml.ml_times(ml.sin(ml.ml_mtimes(L, theta)), ml.besselj(L, ml.ml_mtimes(r, Jzero))), nrmlz)), '@(theta,r)sin(L*theta).*besselj(L,r*Jzero)*nrmlz'))(), 'polar')
    else:
        ml.error('CHEBFUN:DISKFUN:HARMONIC:TYPE', ml.ml_horzcat('Unrecognized harmonic type.', ' Only dirichlet and neumann are available types.'))
    return Y
