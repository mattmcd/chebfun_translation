"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/cumsummat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cumsummat(N: Any = _UNSET, dom: Any = _UNSET, disc: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (N, dom, disc) if _a is not _UNSET])
    C = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        if ml.ml_bool((ml.ml_bool(ml.isa(dom, 'function_handle')) or ml.ml_bool(ml.ischar(dom)))):
            disc = dom
            dom = ml.ml_getfield(cheboppref(), 'domain')
        else:
            disc = chebcolloc2()
    elif ml.ml_bool(ml.ml_eq(_nargin, 1)):
        disc = chebcolloc2()
        dom = ml.ml_getfield(cheboppref(), 'domain')
    if ml.ml_bool(ml.ischar(disc)):
        disc = ml.str2func(disc)
    if ml.ml_bool(ml.isa(disc, 'function_handle')):
        disc = disc()
    if ml.ml_bool(ml.ml_gt(ml.numel(dom), 2)):
        dom = ml.ml_get(dom, ml.ml_horzcat(1, ml.ml_end(dom, 0, 1)))
        ml.warning('CHEBFUN:cumsummat:noBreaks', 'CUMSUMMAT does not support domains with breakpoints.')
    scl = ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_get(dom, ml.ml_end(dom, 0, 1)), ml.ml_get(dom, 1)))
    C = ml.ml_mtimes(scl, disc.cumsummat(N))
    return C
