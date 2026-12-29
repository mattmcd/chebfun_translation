"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
separableApprox = LazySymbol('chebfun_nd.translated.separableApprox._class', 'separableApprox')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(*_varargin: Any) -> Any:
    _nargin = 0 + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    y = ml.ml_empty()
    iscart = 1
    isPolar = ml.find(ml.strcmp(varargin, 'polar'))
    if ml.ml_bool(ml.any(isPolar)):
        iscart = 0
    f = ml.ml_cell_get(varargin, 1)
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        c1 = ml.ml_cell_get(varargin, 2)
        y = chebfun((lambda c1=c1, f=f: ml.ml_anon((lambda t: ml.feval(f, ml.real(ml.ml_get(c1, t)), ml.imag(ml.ml_get(c1, t)))), '@(t)feval(f,real(c1(t)),imag(c1(t)))'))(), ml.ml_getfield(c1, 'domain'), 'vectorize')
    else:
        c1 = ml.ml_cell_get(varargin, 2)
        c2 = ml.ml_cell_get(varargin, 3)
        if ml.ml_bool((ml.ml_bool(ml.isnumeric(c1)) and ml.ml_bool(ml.isnumeric(c2)))):
            tns = 0
            if ml.ml_bool((ml.ml_bool(ml.ml_ge(ml.ndims(c1), 3)) and ml.ml_bool(ml.isequal(ml.size(c1), ml.size(c2))))):
                sizec1 = ml.size(c1)
                c1 = ml.ml_get(c1, ml.ML_COLON)
                c2 = ml.ml_get(c2, ml.ML_COLON)
                tns = 1
            if ml.ml_bool(iscart):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.cart2pol, c1, c2)
                theta = _out_0
                r = _out_1
                if ml.ml_bool(ml.any(ml.ml_gt(r, ml.ml_add(1, 1e-8)))):
                    ml.error('CHEBFUN:DISKFUN:FEVAL:pointsNotOnDisk', ml.ml_horzcat('The specified points to evaluate the function do not ', 'lie sufficiently close to the unit disk.'))
                y = separableApprox.feval(f, theta, r)
            else:
                theta = c1
                r = c2
                if ml.ml_bool(ml.any(ml.ml_gt(r, ml.ml_add(1, 1e-8)))):
                    ml.error('CHEBFUN:DISKFUN:FEVAL:pointsNotOnDisk', ml.ml_horzcat('The specified points to evaluate the function do not ', 'lie sufficiently close to the unit disk.'))
                y = separableApprox.feval(f, theta, r)
            if ml.ml_bool(ml.ml_eq(tns, 1)):
                y = ml.reshape(y, sizec1)
        elif ml.ml_bool((ml.ml_bool(ml.strcmp(c1, ':')) and ml.ml_bool(ml.strcmp(c2, ':')))):
            y = f
        elif ml.ml_bool((ml.ml_bool(ml.strcmp(c1, ':')) and ml.ml_bool(ml.isnumeric(c2)))):
            y = chebfun((lambda c2=c2, f=f: ml.ml_anon((lambda t: ml.feval(f, ml.bsxfun(ml.ml_times, c2, ml.cos(t)), ml.bsxfun(ml.ml_times, c2, ml.sin(t)), 'cart')), "@(t)feval(f,bsxfun(@times,c2,cos(t)),bsxfun(@times,c2,sin(t)),'cart')"))(), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
        elif ml.ml_bool((ml.ml_bool(ml.isnumeric(c1)) and ml.ml_bool(ml.strcmp(c2, ':')))):
            y = chebfun((lambda c1=c1, f=f: ml.ml_anon((lambda t: ml.feval(f, ml.bsxfun(ml.ml_times, ml.cos(c1), t), ml.bsxfun(ml.ml_times, ml.sin(c1), t), 'cart')), "@(t)feval(f,bsxfun(@times,cos(c1),t),bsxfun(@times,sin(c1),t),'cart')"))())
        else:
            ml.error('CHEBFUN:DISKFUN:feval:argin', ml.ml_horzcat('Unknown input ', 'feval(%s,%s)', c1, c2))
    return y
