"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@adchebfun/valueTesting.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def valueTesting(f: Any = _UNSET, numOut: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, numOut) if _a is not _UNSET])
        err = ml.ml_empty()
        lin = ml.ml_empty()
        fu = ml.ml_empty()
        fv = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            numOut = 1
        seedRNG(6179)
        N = 8
        u = ml.ml_add(ml.ml_mtimes(0.1, chebfun(ml.rand(N, 1))), 0.5)
        v = adchebfun(u)
        _cell_idx = ml.ml_colon(1, numOut)
        fu = ml.ml_cell_set(fu, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_get, f, u), _cell_idx)
        _cell_idx = ml.ml_colon(1, numOut)
        fv = ml.ml_cell_set(fv, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_get, f, v), _cell_idx)
        err = ml.max(ml.cellfun((lambda fu, fv: ml.norm(ml.ml_sub(fu, ml.ml_getfield(fv, 'func')), 'inf')), fu, fv))
        lin = ml.cellfun((lambda fv: ml.ml_dispatch('isLinear', fv)), fv)
        return ml.ml_return_n(_nargout, err, lin)
