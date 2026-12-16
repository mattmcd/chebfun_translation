"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/overlap.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def overlap(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', f, g))):
            ml.error('CHEBFUN:CHEBFUN:overlap:domains', 'Inconsistent domains; domain(f) ~= domain(g).')
        fDom = domain(f)
        gDom = domain(g)
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(f), 1)) and ml.ml_bool(ml.ml_eq(ml.numel(g), 1)))):
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(fDom), ml.numel(gDom))) and ml.ml_bool(ml.all(ml.ml_eq(fDom, gDom))))):
                return ml.ml_return_n(_nargout, f, g)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'tweakDomain', f, g)
            f = _out_0
            g = _out_1
            fDom = domain(f)
            gDom = domain(g)
        else:
            g = ml.ml_dispatch('tweakDomain', g, fDom)
            gDom = domain(g)
            f = ml.ml_dispatch('tweakDomain', f, gDom)
            fDom = domain(f)
        newDom = ml.union(fDom, gDom)
        f = ml.ml_dispatch('restrict', f, newDom)
        g = ml.ml_dispatch('restrict', g, newDom)
        return ml.ml_return_n(_nargout, f, g)
