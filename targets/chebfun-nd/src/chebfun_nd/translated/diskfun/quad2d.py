"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/quad2d.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def quad2d(f: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET, c: Any = _UNSET, d: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, a, b, c, d) if _a is not _UNSET])
    I = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        I = 0
        return I
    dom = ml.ml_getfield(f, 'domain')
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        I = ml.ml_dispatch('sum2', f)
    else:
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(a, ml.ml_get(dom, 1))) or ml.ml_bool(ml.ml_gt(b, ml.ml_get(dom, 2))))) or ml.ml_bool(ml.ml_lt(c, ml.ml_get(dom, 3))))) or ml.ml_bool(ml.ml_gt(d, ml.ml_get(dom, 4))))):
            ml.error('CHEBFUN:DISKFUN:quad2d:domain', "Can only integrate within the DISKFUN's domain")
        f = ml.cart2pol(f, 'cdr')
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        cols = _out_0
        rows = _out_2
        cols = ml.ml_dispatch('restrict', cols, ml.ml_horzcat(c, d))
        rows = ml.ml_dispatch('restrict', rows, ml.ml_horzcat(a, b))
        intRows = ml.sum(rows, ml.ml_horzcat(a, b))
        measure = chebfun(ml.ml_anon((lambda r: r), '@(r)r'), ml.ml_horzcat(c, d))
        cols = ml.ml_times(cols, ml.ml_mtimes(measure, ml.ones(1, ml.size(cols, 2))))
        intCols = ml.sum(cols, ml.ml_horzcat(c, d))
        I = ml.sum(ml.ml_times(intRows, intCols))
    return I
