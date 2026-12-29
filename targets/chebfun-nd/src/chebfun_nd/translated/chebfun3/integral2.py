"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/integral2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def integral2(f: Any = _UNSET, S: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, S) if _a is not _UNSET])
    I = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        I = ml.ml_empty()
        return I
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        I = ml.ml_dispatch('sum2', f)
    elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
        if ml.ml_bool(ml.isa(S, 'chebfun2v')):
            S_compon = ml.ml_getfield(S, 'components')
            S1 = ml.ml_cell_get(S_compon, 1)
            S2 = ml.ml_cell_get(S_compon, 2)
            S3 = ml.ml_cell_get(S_compon, 3)
            diffCu = ml.diff(S, 1, 2)
            diffCv = ml.diff(S, 1, 1)
            ds = cross(diffCu, diffCv)
            op = (lambda S1=S1, S2=S2, S3=S3, f=f: ml.ml_anon((lambda u, v: ml.feval(f, ml.feval(S1, u, v), ml.feval(S2, u, v), ml.feval(S3, u, v))), '@(u,v)feval(f,feval(S1,u,v),feval(S2,u,v),feval(S3,u,v))'))()
            I = ml.ml_dispatch('sum2', ml.ml_times(chebfun2(op, ml.ml_getfield(S1, 'domain')), ds))
        elif ml.ml_bool((ml.ml_bool(ml.isvector(S)) and ml.ml_bool(ml.ml_eq(ml.numel(S), 2)))):
            I = ml.ml_dispatch('sum2', f, S)
    else:
        ml.error('CHEBFUN:CHEBFUN3:integral2:nargin', ml.ml_horzcat('Incorrect number of ', 'input arguments.'))
    return I

def cross(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    ds = ml.ml_empty()
    H = ml.ml_vertcat(ml.ml_sub(ml.ml_times(ml.ml_get(F, 2), ml.ml_get(G, 3)), ml.ml_times(ml.ml_get(F, 3), ml.ml_get(G, 2))), ml.ml_sub(ml.ml_times(ml.ml_get(F, 3), ml.ml_get(G, 1)), ml.ml_times(ml.ml_get(F, 1), ml.ml_get(G, 3))), ml.ml_sub(ml.ml_times(ml.ml_get(F, 1), ml.ml_get(G, 2)), ml.ml_times(ml.ml_get(F, 2), ml.ml_get(G, 1))))
    ds = chebfun2((lambda H=H: ml.ml_anon((lambda u, v: ml.sqrt(ml.abs(ml.ml_add(ml.ml_add(ml.ml_power(ml.feval(ml.ml_get(H, 1), u, v), 2), ml.ml_power(ml.feval(ml.ml_get(H, 2), u, v), 2)), ml.ml_power(ml.feval(ml.ml_get(H, 3), u, v), 2))))), '@(u,v)sqrt(abs(feval(H(1),u,v).^2+feval(H(2),u,v).^2+feval(H(3),u,v).^2))'))(), ml.ml_getfield(ml.ml_get(H, 1), 'domain'))
    return ds
