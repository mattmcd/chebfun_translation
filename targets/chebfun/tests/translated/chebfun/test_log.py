"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_log.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_log(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    pref = ml.ml_setfield(pref, 'splitting', 1)
    seedRNG(7681)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(1000, 1)), 1)
    logFunctions = ml.ml_cell((ml.log, ml.log10, ml.log1p, ml.log2, (lambda *_a: ml.ml_dispatch('reallog', *_a))))
    base_op = (lambda x: ml.ml_add(2, ml.ml_times(ml.ml_times(ml.sign(ml.ml_sub(x, 0.1)), ml.abs(ml.ml_add(x, 0.2))), ml.sin(ml.ml_mtimes(3, x)))))
    f = chebfun(base_op, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.2), 0.1, 1), pref)
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(logFunctions), 1)):
        log_op = ml.ml_cell_get(logFunctions, k)
        g_exact = (lambda base_op=base_op, log_op=log_op: (lambda x: ml.ml_get(log_op, base_op(x))))()
        g = ml.ml_get(log_op, f, pref)
        err = ml.ml_sub(ml.feval(g, xr), g_exact(xr))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', g)), ml.eps)), k)
    return pass_
