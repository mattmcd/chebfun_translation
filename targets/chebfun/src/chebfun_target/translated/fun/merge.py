"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@fun/merge.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def merge(f: Any = _UNSET, g: Any = _UNSET, vscale: Any = _UNSET, hscale: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, g, vscale, hscale, pref) if _a is not _UNSET])
        if pref is not _UNSET:
            pref = ml.ml_copy(pref)
        h = ml.ml_empty()
        ishappy = ml.ml_empty()
        data = ml.ml_empty()
        domF = ml.ml_getfield(f, 'domain')
        domG = ml.ml_getfield(g, 'domain')
        dom = ml.ml_horzcat(domF, domG)
        newDom = ml.ml_get(dom, ml.ml_horzcat(1, ml.ml_end(dom, 0, 1)))
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(vscale)))):
            vscale = 0
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 4)) or ml.ml_bool(ml.isempty(hscale)))):
            hscale = ml.norm(ml.ml_get(dom, ml.isfinite(dom)), ml.inf)
        if ml.ml_bool(ml.ml_lt(_nargin, 5)):
            pref = chebfunpref()
        tol = ml.max(ml.ml_getfield(pref, 'chebfuneps'))
        pref = ml.ml_setfield(pref, 'blowup', 0)
        if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(ml.ml_get(domF, 2), ml.ml_get(domG, 1))), ml.ml_mtimes(hscale, tol))):
            ml.error('CHEBFUN:FUN:merge:domains', 'F and G must be on consecutive domains.')
        data = ml.struct('domain', newDom, 'vscale', vscale, 'hscale', hscale)
        if ml.ml_bool((ml.ml_bool(ml.ml_dispatch('issing', f)) and ml.ml_bool(ml.ml_dispatch('issing', g)))):
            expsF = ml.get(f, 'exponents')
            expsG = ml.get(g, 'exponents')
            data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_get(expsF, 1), ml.ml_get(expsG, 2)))
        elif ml.ml_bool(ml.ml_dispatch('issing', f)):
            expsF = ml.get(f, 'exponents')
            data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_get(expsF, 1), 0))
        elif ml.ml_bool(ml.ml_dispatch('issing', g)):
            expsG = ml.get(g, 'exponents')
            data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(0, ml.ml_get(expsG, 2)))
        h = fun.constructor((lambda dom=dom, f=f, g=g: (lambda x: myFun(x, f, g, dom)))(), data, pref)
        ishappy = ml.get(h, 'ishappy')
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ishappy)) and ml.ml_bool(ml.ml_lt(_nargout, 2)))):
            ml.warning('CHEBFUN:FUN:merge:unsuccessful', 'Attempted merge was unnsuccessful with %d points.', ml.length(h))
        return ml.ml_return_n(_nargout, h, ishappy)

def myFun(x: Any = _UNSET, f: Any = _UNSET, g: Any = _UNSET, dom: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    idxF = ml.ml_le(x, ml.ml_get(dom, 2))
    if ml.ml_bool(ml.any(idxF)):
        y = ml.ml_set_cow(y, ml.feval(f, ml.ml_get(x, idxF)), idxF, ml.ML_COLON)
    idxG = ml.ml_ge(x, ml.ml_get(dom, 3))
    if ml.ml_bool(ml.any(idxG)):
        y = ml.ml_set_cow(y, ml.feval(g, ml.ml_get(x, idxG)), idxG, ml.ML_COLON)
    return y
