"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/restrict.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def restrict(f: Any = _UNSET, dom: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    d = ml.ml_empty()
    if ml.ml_bool(ml.isa(dom, 'double')):
        if ml.ml_bool(ml.ml_eq(ml.numel(dom), 4)):
            xlen = ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2)))
            ylen = ml.diff(ml.ml_get(dom, ml.ml_colon(3, 4)))
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(xlen, 0)) and ml.ml_bool(ml.ml_eq(ylen, 0)))):
                f = ml.feval(f, ml.ml_get(dom, 1), ml.ml_get(dom, 3))
            elif ml.ml_bool(ml.ml_eq(xlen, 0)):
                cols = ml.ml_dispatch('restrict', ml.ml_getfield(f, 'cols'), ml.ml_get(dom, ml.ml_colon(3, 4)))
                rows = ml.feval(ml.ml_getfield(f, 'rows'), ml.ml_get(dom, 1))
                d = ml.ml_rdivide(1, ml.ml_getfield(f, 'pivotValues'))
                d = ml.ml_set_cow(d, 0, ml.ml_eq(d, ml.inf))
                f = ml.ml_mtimes(ml.ml_mtimes(cols, ml.diag(d)), ml.ml_transpose(rows))
            elif ml.ml_bool(ml.ml_eq(ylen, 0)):
                rows = ml.ml_dispatch('restrict', ml.ml_getfield(f, 'rows'), ml.ml_get(dom, ml.ml_colon(1, 2)))
                cols = ml.feval(ml.ml_getfield(f, 'cols'), ml.ml_get(dom, 3))
                d = ml.ml_rdivide(1, ml.ml_getfield(f, 'pivotValues'))
                d = ml.ml_set_cow(d, 0, ml.ml_eq(d, ml.inf))
                f = ml.ml_mtimes(ml.ml_mtimes(cols, ml.diag(d)), ml.ml_transpose(rows))
            else:
                f = ml.ml_setfield(f, 'cols', ml.ml_dispatch('restrict', ml.ml_getfield(f, 'cols'), ml.ml_get(dom, ml.ml_colon(3, 4))))
                f = ml.ml_setfield(f, 'rows', ml.ml_dispatch('restrict', ml.ml_getfield(f, 'rows'), ml.ml_get(dom, ml.ml_colon(1, 2))))
                f = ml.ml_setfield(f, 'domain', dom)
        else:
            ml.error('CHEBFUN:SEPARABLEAPPROX:restrict:domain', 'Domain not determined.')
    elif ml.ml_bool(ml.isa(dom, 'chebfun')):
        f = ml.compose(dom, f)
    else:
        ml.error('CHEBFUN:SEPARABLEAPPROX:restrict:domain', 'Unrecognizable domain.')
    return f
