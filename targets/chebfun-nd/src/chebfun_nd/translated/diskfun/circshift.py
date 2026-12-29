"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/circshift.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def circshift(h: Any = _UNSET, alpha: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (h, alpha) if _a is not _UNSET])
    if h is not _UNSET:
        h = ml.ml_copy(h)
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        f = h
        return f
    else:
        f = h
        rtechs = ml.circshift(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f, 'rows'), 'funs', False), 1), 'onefun'), ml.ml_mrdivide(alpha, ml.pi))
        _nested_tmp = ml.ml_setfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f, 'rows'), 'funs', False), 1), 'onefun', rtechs)
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(ml.ml_getfield(f, 'rows'), 'funs'), _nested_tmp, 1)
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(f, 'rows'), 'funs', _nested_tmp)
        f = ml.ml_setfield(f, 'rows', _nested_tmp)
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(f, 'rows'), 'pointValues', ml.feval(rtechs, ml.ml_vertcat(ml.ml_neg(1), 1)))
        f = ml.ml_setfield(f, 'rows', _nested_tmp)
    return f
