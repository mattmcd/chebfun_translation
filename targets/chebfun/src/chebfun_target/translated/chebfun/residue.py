"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/residue.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def residue(u: Any = _UNSET, v: Any = _UNSET, k: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (u, v, k) if _a is not _UNSET])
        coeffs = ml.ml_empty()
        poles = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.min(ml.size(u)), 1)) or ml.ml_bool(ml.ml_gt(ml.min(ml.size(v)), 1)))):
            ml.error('CHEBFUN:CHEBFUN:residue:quasi', 'Residue does not support CHEBFUN objects with multiple columns.')
        if ml.ml_bool(ml.ml_eq(_nargin, 2)):
            if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_getfield(u, 'funs')), 1)) or ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_getfield(v, 'funs')), 1)))):
                ml.error('CHEBFUN:CHEBFUN:residue:multipleFuns', 'Residue does not support CHEBFUNs consisting of multiple FUNs.')
            if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfinite(u))) or ml.ml_bool(ml.ml_not(ml.isfinite(v))))):
                ml.error('CHEBFUN:CHEBFUN:residue:inf', 'Residue does not support functions with nonzero exponents.')
            b = ml.ml_dispatch('poly', u)
            a = ml.ml_dispatch('poly', v)
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'residue', b, a)
            coeffs = _out_0
            poles = _out_1
            k = _out_2
            k = chebfun((lambda k=k: (lambda x: ml.polyval(k, x)))(), ml.max(ml.length(k), 1), 'vectorize')
        elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
            if ml.ml_bool(ml.isempty(k)):
                k = 0
            else:
                if ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_getfield(k, 'funs')), 1)):
                    ml.error('CHEBFUN:CHEBFUN:residue:multipleFuns', 'RESIDUE does not support CHEBFUNs with multiple FUNS.')
                if ml.ml_bool(ml.ml_not(ml.isfinite(k))):
                    ml.error('CHEBFUN:CHEBFUN:residue:inf', 'RESIDUE does not support functions which are unbounded.')
                k = ml.ml_dispatch('poly', k)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'residue', u, v, k)
            b = _out_0
            a = _out_1
            coeffs = chebfun((lambda b=b: (lambda x: ml.polyval(b, x)))(), ml.max(ml.length(b), 1), 'vectorize')
            poles = chebfun((lambda a=a: (lambda x: ml.polyval(a, x)))(), ml.max(ml.length(a), 1), 'vectorize')
        else:
            ml.error('CHEBFUN:CHEBFUN:residue:args', 'Residue requires either 2 or 3 arguments.')
        return ml.ml_return_n(_nargout, coeffs, poles, k)
