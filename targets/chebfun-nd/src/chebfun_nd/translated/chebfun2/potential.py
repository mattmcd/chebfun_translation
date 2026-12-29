"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/potential.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def potential(f: Any = _UNSET) -> Any:
    G = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        G = chebfun2v()
        return G
    dom = ml.ml_getfield(f, 'domain')
    x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), dom)
    y = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'), dom)
    S = (lambda f=f: ml.ml_anon((lambda x, y: ml.sum(chebfun((lambda f=f, x=x, y=y: ml.ml_anon((lambda s: ml.ml_times(ml.feval(f, ml.ml_times(s, x), ml.ml_times(s, y)), s)), '@(s)feval(f,s.*x,s.*y).*s'))(), ml.ml_horzcat(0, 1)))), '@(x,y)sum(chebfun(@(s)feval(f,s.*x,s.*y).*s,[0 1]))'))()
    S = chebfun2(S, dom, 'vectorize')
    Q = ml.ml_times(x, S)
    P = ml.ml_times(ml.ml_neg(y), S)
    G = ml.ml_vertcat(P, Q)
    return G
