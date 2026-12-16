"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@fun/extractBoundaryRoots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def extractBoundaryRoots(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isnumeric(f))):
        endVals = ml.ml_vertcat(ml.get(f, 'lval'), ml.get(f, 'rval'))
        tol = ml.ml_mtimes(ml.ml_mtimes(2e1, ml.eps), ml.get(f, 'vscale'))
        if ml.ml_bool(ml.any(ml.any(ml.ml_lt(ml.abs(endVals), ml.repmat(tol, 2, 1))))):
            if ml.ml_bool(ml.ml_dispatch('issmooth', f)):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'extractBoundaryRoots', ml.ml_getfield(f, 'onefun'))
                f = ml.ml_setfield(f, 'onefun', _out_0)
                rootsLeft = _out_1
                rootsRight = _out_2
                data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(rootsLeft, rootsRight))
                h = singfun(ml.ml_getfield(f, 'onefun'), data)
                f = ml.ml_setfield(f, 'onefun', h)
            elif ml.ml_bool(ml.ml_dispatch('issing', f)):
                f = ml.ml_setfield(f, 'onefun', ml.ml_dispatch('extractBoundaryRoots', ml.ml_getfield(f, 'onefun')))
    return f
