"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/sum2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum2(f: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
    cols = _out_0
    d = _out_1
    rows = _out_2
    if ml.ml_bool(ml.isempty(ml.ml_getfield(f, 'idxPlus'))):
        v = 0
        return v
    cols = ml.ml_get(cols, ml.ML_COLON, ml.ml_getfield(f, 'idxPlus'))
    rows = ml.ml_get(rows, ml.ML_COLON, ml.ml_getfield(f, 'idxPlus'))
    d = ml.ml_transpose(ml.diag(ml.ml_get(d, ml.ml_getfield(f, 'idxPlus'), ml.ml_getfield(f, 'idxPlus'))))
    intRows = ml.sum(rows)
    measure = chebfun(ml.ml_anon((lambda r: r), '@(r)r'), ml.ml_horzcat(ml.ml_neg(1), 1))
    cols = ml.ml_times(cols, ml.ml_mtimes(measure, ml.ones(1, ml.size(cols, 2))))
    intCols = ml.sum(cols, ml.ml_horzcat(0, 1))
    v = ml.sum(ml.ml_times(ml.ml_times(d, intRows), intCols))
    return v
