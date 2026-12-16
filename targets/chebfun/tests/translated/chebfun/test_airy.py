"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_airy.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_airy(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    a = ml.ml_neg(1)
    b = 5
    x = chebfun((lambda x: x), ml.ml_horzcat(a, b), pref)
    xx = ml.linspace(a, b, 100)
    for im in ml.ml_iter(ml.ml_horzcat(0, 1)):
        k = 1
        for K in ml.ml_iter(ml.ml_colon(0, 3)):
            for scale in ml.ml_iter(0):
                if ml.ml_bool(ml.verLessThan('matlab', '8.1')):
                    F = (lambda K=K, im=im: (lambda x: ml.airy(K, ml.ml_mtimes(ml.ml_add(1, ml.ml_mtimes(im, 1j)), x))))()
                else:
                    F = (lambda K=K, im=im, scale=scale: (lambda x: ml.airy(K, ml.ml_mtimes(ml.ml_add(1, ml.ml_mtimes(im, 1j)), x), scale)))()
                f = ml.ml_get(F, x)
                pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, xx), ml.ml_get(F, xx)), ml.inf), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', f))))), ml.ml_add(im, 1), k)
                k = ml.ml_add(k, 1)
    return pass_
