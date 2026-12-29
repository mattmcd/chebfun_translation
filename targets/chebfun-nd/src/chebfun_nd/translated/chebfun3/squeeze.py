"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/squeeze.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def squeeze(f: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = chebfun()
        return g
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', f)
    core = _out_0
    cols = _out_1
    rows = _out_2
    tubes = _out_3
    dom = ml.ml_getfield(f, 'domain')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, f)
    rX = _out_0
    rY = _out_1
    rZ = _out_2
    cols = ml.ml_dispatch('simplify', cols, ml.ml_empty(), 'globaltol')
    rows = ml.ml_dispatch('simplify', rows, ml.ml_empty(), 'globaltol')
    tubes = ml.ml_dispatch('simplify', tubes, ml.ml_empty(), 'globaltol')
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(rX, 1)) and ml.ml_bool(ml.ml_eq(rY, 1)))) and ml.ml_bool(ml.ml_eq(rZ, 1)))):
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(cols), 1)) and ml.ml_bool(ml.ml_eq(ml.length(rows), 1)))):
            newCore = ml.squeeze(chebfun3.txm(chebfun3.txm(core, ml.ml_getfield(cols, 'coeffs'), 1), ml.ml_getfield(rows, 'coeffs'), 1))
            newdomain = ml.ml_get(dom, ml.ml_colon(5, 6))
            g = chebfun(ml.ml_mtimes(newCore, tubes), newdomain)
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(cols), 1)) and ml.ml_bool(ml.ml_eq(ml.length(tubes), 1)))):
            newCore = ml.squeeze(chebfun3.txm(chebfun3.txm(core, ml.ml_getfield(cols, 'coeffs'), 1), ml.ml_getfield(tubes, 'coeffs'), 3))
            newdomain = ml.ml_get(dom, ml.ml_colon(3, 4))
            g = chebfun(ml.ml_mtimes(newCore, rows), newdomain)
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(rows), 1)) and ml.ml_bool(ml.ml_eq(ml.length(tubes), 1)))):
            newCore = ml.squeeze(chebfun3.txm(chebfun3.txm(core, ml.ml_getfield(rows, 'coeffs'), 2), ml.ml_getfield(tubes, 'coeffs'), 3))
            newdomain = ml.ml_get(dom, ml.ml_colon(1, 2))
            g = chebfun(ml.ml_mtimes(newCore, cols), newdomain)
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(rX, 1)) and ml.ml_bool(ml.ml_eq(ml.length(cols), 1)))):
        newCore = ml.squeeze(chebfun3.txm(core, ml.ml_getfield(cols, 'coeffs'), 1))
        newdomain = ml.ml_get(dom, ml.ml_colon(3, 6))
        g = chebfun2(ml.ml_mtimes(ml.ml_mtimes(rows, newCore), ml.ml_transpose(tubes)), newdomain)
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(rY, 1)) and ml.ml_bool(ml.ml_eq(ml.length(rows), 1)))):
        newCore = ml.squeeze(chebfun3.txm(core, ml.ml_getfield(rows, 'coeffs'), 2))
        newdomain = ml.ml_horzcat(ml.ml_get(dom, ml.ml_colon(1, 2)), ml.ml_get(dom, ml.ml_colon(5, 6)))
        g = chebfun2(ml.ml_mtimes(ml.ml_mtimes(cols, newCore), ml.ml_transpose(tubes)), newdomain)
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(rZ, 1)) and ml.ml_bool(ml.ml_eq(ml.length(tubes), 1)))):
        newCore = ml.squeeze(chebfun3.txm(core, ml.ml_getfield(tubes, 'coeffs'), 3))
        newdomain = ml.ml_get(dom, ml.ml_colon(1, 4))
        g = chebfun2(ml.ml_mtimes(ml.ml_mtimes(cols, newCore), ml.ml_transpose(rows)), newdomain)
    else:
        g = f
    return g
