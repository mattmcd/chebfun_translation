"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
separableApprox = LazySymbol('chebfun_nd.translated.separableApprox._class', 'separableApprox')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(f: Any = _UNSET, x: Any = _UNSET, y: Any = _UNSET, z: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, x, y, z) if _a is not _UNSET])
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        lambda_ = x
        theta = y
        y = separableApprox.feval(f, lambda_, theta)
    elif ml.ml_bool(ml.ml_eq(_nargin, 4)):
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(x)) and ml.ml_bool(ml.isnumeric(y)))) and ml.ml_bool(ml.isnumeric(z)))):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.cart2sph, x, y, z)
            lambda_ = _out_0
            theta = _out_1
            rad = _out_2
            if ml.ml_bool(ml.any(ml.ml_gt(rad, ml.ml_add(1, 1e-8)))):
                ml.error('CHEBFUN:SPHEREFUN:FEVAL:pointsNotOnSphere', ml.ml_horzcat('The specified points to evaluate the function do not ', 'lie sufficiently close to the surface of the ', 'unit sphere.'))
            if ml.ml_bool(ml.ml_dispatch('iscolat', f)):
                theta = ml.ml_sub(ml.ml_mrdivide(ml.pi, 2), theta)
            y = separableApprox.feval(f, lambda_, theta)
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmp(x, ':')) and ml.ml_bool(ml.strcmp(y, ':')))) and ml.ml_bool(ml.strcmp(z, ':')))):
            y = f
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmp(x, ':')) and ml.ml_bool(ml.isnumeric(y)))) and ml.ml_bool(ml.isnumeric(z)))):
            y = ml.ml_vertcat(ml.feval(f, ml.sqrt(ml.ml_sub(ml.ml_sub(1, ml.ml_power(y, 2)), ml.ml_power(z, 2))), y, z), ml.feval(f, ml.ml_neg(ml.sqrt(ml.ml_sub(ml.ml_sub(1, ml.ml_power(y, 2)), ml.ml_power(z, 2)))), y, z))
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmp(y, ':')) and ml.ml_bool(ml.isnumeric(x)))) and ml.ml_bool(ml.isnumeric(z)))):
            y = ml.ml_vertcat(ml.feval(f, x, ml.sqrt(ml.ml_sub(ml.ml_sub(1, ml.ml_power(x, 2)), ml.ml_power(z, 2))), z), ml.feval(f, x, ml.ml_neg(ml.sqrt(ml.ml_sub(ml.ml_sub(1, ml.ml_power(x, 2)), ml.ml_power(z, 2)))), z))
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmp(z, ':')) and ml.ml_bool(ml.isnumeric(x)))) and ml.ml_bool(ml.isnumeric(y)))):
            y = ml.ml_vertcat(ml.feval(f, x, y, ml.sqrt(ml.ml_sub(ml.ml_sub(1, ml.ml_power(x, 2)), ml.ml_power(y, 2)))), ml.feval(f, x, y, ml.ml_neg(ml.sqrt(ml.ml_sub(ml.ml_sub(1, ml.ml_power(x, 2)), ml.ml_power(y, 2))))))
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmp(x, ':')) and ml.ml_bool(ml.strcmp(y, ':')))) and ml.ml_bool(ml.isnumeric(z)))):
            y = chebfun((lambda f=f, z=z: ml.ml_anon((lambda t: ml.feval(f, ml.ml_times(ml.sqrt(ml.ml_sub(1, ml.ml_power(z, 2))), ml.cos(t)), ml.ml_times(ml.sqrt(ml.ml_sub(1, ml.ml_power(z, 2))), ml.sin(t)), z)), '@(t)feval(f,sqrt(1-z.^2).*cos(t),sqrt(1-z.^2).*sin(t),z)'))(), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmp(x, ':')) and ml.ml_bool(ml.strcmp(z, ':')))) and ml.ml_bool(ml.isnumeric(y)))):
            y = chebfun((lambda f=f, y=y: ml.ml_anon((lambda t: ml.feval(f, ml.ml_times(ml.sqrt(ml.ml_sub(1, ml.ml_power(y, 2))), ml.cos(t)), y, ml.ml_times(ml.sqrt(ml.ml_sub(1, ml.ml_power(y, 2))), ml.sin(t)))), '@(t)feval(f,sqrt(1-y.^2).*cos(t),y,sqrt(1-y.^2).*sin(t))'))(), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmp(y, ':')) and ml.ml_bool(ml.strcmp(z, ':')))) and ml.ml_bool(ml.isnumeric(x)))):
            y = chebfun((lambda f=f, x=x: ml.ml_anon((lambda t: ml.feval(f, x, ml.ml_times(ml.sqrt(ml.ml_sub(1, ml.ml_power(x, 2))), ml.cos(t)), ml.ml_times(ml.sqrt(ml.ml_sub(1, ml.ml_power(x, 2))), ml.sin(t)))), '@(t)feval(f,x,sqrt(1-x.^2).*cos(t),sqrt(1-x.^2).*sin(t))'))(), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
        else:
            ml.error('CHEBFUN:SPHEREFUN:feval:argin', ml.ml_horzcat('Unkown input ', 'feval(%s,%s,%s)', x, y, z))
    return y
