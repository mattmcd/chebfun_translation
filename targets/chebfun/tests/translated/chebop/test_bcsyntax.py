"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_bcsyntax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_bcsyntax() -> Any:
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    warnState = ml.warning('off', 'CHEBFUN:CHEBOP:parseBC:keywordbc')
    N = chebop((lambda u: ml.ml_sub(ml.diff(u, 2), ml.exp(u))))
    N = ml.ml_setfield(N, 'lbc', 1)
    N = ml.ml_setfield(N, 'rbc', (lambda u: ml.ml_sub(ml.diff(u), 2)))
    N = chebop((lambda u: ml.ml_sub(ml.diff(u, 2), ml.exp(u))))
    N = ml.ml_setfield(N, 'bc', (lambda u: ml.ml_horzcat(ml.ml_sub(ml.ml_get(u, 0), 1), ml.sum(u))))
    N = chebop((lambda u: ml.ml_sub(ml.diff(u, 3), ml.exp(u))))
    N = ml.ml_setfield(N, 'lbc', 'dirichlet')
    N = ml.ml_setfield(N, 'rbc', ml.ml_cell((1, 'neumann')))
    N = ml.ml_setfield(N, 'bc', (lambda u: ml.ml_sub(ml.ml_get(u, 0), 1)))
    pass_ = ml.true
    ml.warning(warnState)
    return pass_
