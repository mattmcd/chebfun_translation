"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/restrict.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def restrict(f: Any = _UNSET, dom: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isa(dom, 'double')):
        if ml.ml_bool(ml.ml_eq(ml.numel(dom), 6)):
            xlen = ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2)))
            ylen = ml.diff(ml.ml_get(dom, ml.ml_colon(3, 4)))
            zlen = ml.diff(ml.ml_get(dom, ml.ml_colon(5, 6)))
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(xlen, 0)) and ml.ml_bool(ml.ml_eq(ylen, 0)))) and ml.ml_bool(ml.ml_eq(zlen, 0)))):
                f = ml.feval(f, ml.ml_get(dom, 1), ml.ml_get(dom, 3), ml.ml_get(dom, 5))
            elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_ne(xlen, 0)) and ml.ml_bool(ml.ml_eq(ylen, 0)))) and ml.ml_bool(ml.ml_eq(zlen, 0)))):
                cols = ml.ml_dispatch('restrict', ml.ml_getfield(f, 'cols'), ml.ml_get(dom, ml.ml_colon(1, 2)))
                rows = ml.feval(ml.ml_getfield(f, 'rows'), ml.ml_get(dom, 3))
                tubes = ml.feval(ml.ml_getfield(f, 'tubes'), ml.ml_get(dom, 5))
                core = chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), rows, 2), tubes, 3)
                f = chebfun(ml.ml_mtimes(cols, core))
            elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(xlen, 0)) and ml.ml_bool(ml.ml_ne(ylen, 0)))) and ml.ml_bool(ml.ml_eq(zlen, 0)))):
                cols = ml.feval(ml.ml_getfield(f, 'cols'), ml.ml_get(dom, 1))
                rows = ml.ml_dispatch('restrict', ml.ml_getfield(f, 'rows'), ml.ml_get(dom, ml.ml_colon(3, 4)))
                tubes = ml.feval(ml.ml_getfield(f, 'tubes'), ml.ml_get(dom, 5))
                core = chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), cols, 1), tubes, 3)
                f = chebfun(ml.ml_mtimes(rows, ml.ml_transpose(core)))
            elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(xlen, 0)) and ml.ml_bool(ml.ml_eq(ylen, 0)))) and ml.ml_bool(ml.ml_ne(zlen, 0)))):
                cols = ml.feval(ml.ml_getfield(f, 'cols'), ml.ml_get(dom, 1))
                rows = ml.feval(ml.ml_getfield(f, 'rows'), ml.ml_get(dom, 3))
                tubes = ml.ml_dispatch('restrict', ml.ml_getfield(f, 'tubes'), ml.ml_get(dom, ml.ml_colon(5, 6)))
                core = ml.squeeze(chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), cols, 1), rows, 2))
                f = chebfun(ml.ml_mtimes(tubes, core))
            elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(xlen, 0)) and ml.ml_bool(ml.ml_ne(ylen, 0)))) and ml.ml_bool(ml.ml_ne(zlen, 0)))):
                cols = ml.feval(ml.ml_getfield(f, 'cols'), ml.ml_get(dom, 1))
                rows = ml.ml_dispatch('restrict', ml.ml_getfield(f, 'rows'), ml.ml_get(dom, ml.ml_colon(3, 4)))
                tubes = ml.ml_dispatch('restrict', ml.ml_getfield(f, 'tubes'), ml.ml_get(dom, ml.ml_colon(5, 6)))
                core = ml.squeeze(chebfun3.txm(ml.ml_getfield(f, 'core'), cols, 1))
                f = chebfun2(ml.ml_mtimes(ml.ml_mtimes(tubes, ml.ml_transpose(core)), ml.ml_transpose(rows)))
            elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_ne(xlen, 0)) and ml.ml_bool(ml.ml_eq(ylen, 0)))) and ml.ml_bool(ml.ml_ne(zlen, 0)))):
                cols = ml.ml_dispatch('restrict', ml.ml_getfield(f, 'cols'), ml.ml_get(dom, ml.ml_colon(1, 2)))
                rows = ml.feval(ml.ml_getfield(f, 'rows'), ml.ml_get(dom, 3))
                tubes = ml.ml_dispatch('restrict', ml.ml_getfield(f, 'tubes'), ml.ml_get(dom, ml.ml_colon(5, 6)))
                core = ml.squeeze(chebfun3.txm(ml.ml_getfield(f, 'core'), rows, 2))
                f = chebfun2(ml.ml_mtimes(ml.ml_mtimes(tubes, ml.ml_transpose(core)), ml.ml_transpose(cols)))
            elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_ne(xlen, 0)) and ml.ml_bool(ml.ml_ne(ylen, 0)))) and ml.ml_bool(ml.ml_eq(zlen, 0)))):
                cols = ml.ml_dispatch('restrict', ml.ml_getfield(f, 'cols'), ml.ml_get(dom, ml.ml_colon(1, 2)))
                rows = ml.ml_dispatch('restrict', ml.ml_getfield(f, 'rows'), ml.ml_get(dom, ml.ml_colon(3, 4)))
                tubes = ml.feval(ml.ml_getfield(f, 'tubes'), ml.ml_get(dom, 5))
                core = chebfun3.txm(ml.ml_getfield(f, 'core'), tubes, 3)
                f = chebfun2(ml.ml_mtimes(ml.ml_mtimes(rows, ml.ml_transpose(core)), ml.ml_transpose(cols)))
            else:
                f = ml.ml_setfield(f, 'cols', ml.ml_dispatch('restrict', ml.ml_getfield(f, 'cols'), ml.ml_get(dom, ml.ml_colon(1, 2))))
                f = ml.ml_setfield(f, 'rows', ml.ml_dispatch('restrict', ml.ml_getfield(f, 'rows'), ml.ml_get(dom, ml.ml_colon(3, 4))))
                f = ml.ml_setfield(f, 'tubes', ml.ml_dispatch('restrict', ml.ml_getfield(f, 'tubes'), ml.ml_get(dom, ml.ml_colon(5, 6))))
                f = ml.ml_setfield(f, 'domain', dom)
        else:
            ml.error('CHEBFUN:CHEBFUN3:restrict:domain', 'Domain not determined.')
    else:
        ml.error('CHEBFUN:CHEBFUN3:restrict:domain', 'Unrecognizable domain.')
    return f
