"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@blockFunction/volt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
blockFunction = LazySymbol('chebfun_target.translated.blockFunction._class', 'blockFunction')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def volt(kernel: Any = _UNSET, A: Any = _UNSET, oneVar: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (kernel, A, oneVar) if _a is not _UNSET])
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        oneVar = ml.false
    if ml.ml_bool(oneVar):
        k = (lambda kernel=kernel: (lambda x, y: ml.ml_get(kernel, x)))()
    else:
        k = kernel
    f = blockFunction((lambda A=A, k=k: (lambda z: applyVolt(z, ml.ml_getfield(A, 'domain'), k)))())
    return f

def applyVolt(u: Any = _UNSET, dom: Any = _UNSET, kernel: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    p = ml.ml_empty()
    def integral(x: Any = _UNSET) -> Any:
        h = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(x, ml.ml_get(dom, 1))), ml.eps)):
            h = 0
        else:
            tmp = chebfun((lambda kernel=kernel, u=u, x=x: (lambda y: ml.ml_times(ml.feval(u, y), ml.ml_get(kernel, x, y))))(), ml.ml_horzcat(ml.ml_get(dom, 1), ml.ml_get(breaks, ml.ml_lt(breaks, x)), x), p, 'vscale', nrmu)
            h = ml.sum(tmp)
        return h

    nrmu = ml.max(1, ml.norm(u))
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(p, 'techPrefs'), 'sampleTest', ml.false)
    p = ml.ml_setfield(p, 'techPrefs', _nested_tmp)
    p = chebfunpref(p)
    breaks = ml.ml_get(dom, ml.ml_colon(2, ml.ml_sub(ml.ml_end(dom, 0, 1), 1)))
    v = chebfun(ml.integral, ml.ml_horzcat(ml.ml_get(dom, 1), breaks, ml.ml_get(dom, ml.ml_end(dom, 0, 1))), 'vectorize', 'sampleTest', 0, 'chebkind', 1)
    return v
