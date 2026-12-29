"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/fred.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fred(k: Any = _UNSET, v: Any = _UNSET, onevar: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (k, v, onevar) if _a is not _UNSET])
    F = ml.ml_empty()
    if ml.ml_bool(ml.isa(k, 'chebfun')):
        tmp = v
        v = k
        k = tmp
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        onevar = ml.false
    for j in ml.ml_iter(ml.ml_colon(ml.numel(v), 1, ml.ml_neg(1))):
        F = ml.ml_set_cow(F, fred_col(k, ml.ml_get(v, j), onevar), j)
    return F

def fred_col(k: Any = _UNSET, v: Any = _UNSET, onevar: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    normv = ml.norm(v)
    d = domain(v)
    opt1 = ml.ml_cell(('resampling', 'on', 'splitting', 'on', 'blowup', 'off', 'vscale', normv))
    int = (lambda d=d, k=k, opt1=opt1, v=v: (lambda x: ml.sum(chebfun((lambda k=k, v=v, x=x: (lambda y: ml.ml_times(ml.feval(v, y), ml.ml_get(k, x, y))))(), d, *ml.ml_cell_expand(opt1)))))()
    opt2 = ml.ml_cell(('sampleTest', ml.false, 'resampling', 'on', 'blowup', 'off', 'vectorize', 'vscale', normv))
    F = chebfun(int, d, *ml.ml_cell_expand(opt2))
    return F
