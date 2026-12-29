"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@smoothfun/smoothfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.onefun._class import onefun as onefun
from chebfun_target.translated._lazy import LazySymbol
bary = LazySymbol('chebfun_target.translated.bary', 'bary')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class smoothfun(onefun):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return obj

    @staticmethod
    def constructor(op: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (op, data, pref) if _a is not _UNSET])
        obj = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            op = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(data)))):
            data = ml.struct()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(pref)))):
            pref = chebfunpref()
        else:
            pref = chebfunpref(pref)
        if ml.ml_bool(ml.ml_getfield(pref, 'enableFunqui')):
            op = funqui(op)
        obj = ml.feval(ml.ml_getfield(pref, 'tech'), op, data, ml.ml_getfield(pref, 'techPrefs'))
        return obj

    def isPeriodicTech(f: Any) -> Any:
        out = ml.ml_empty()
        out = 0
        return out


def funqui(vals: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    errs = ml.ml_empty()
    fvalsrm = ml.ml_empty()
    w = ml.ml_empty()
    xrm = ml.ml_empty()
    n = ml.ml_sub(ml.size(vals, 1), 1)
    if ml.ml_bool(ml.ml_lt(n, 60)):
        maxd = ml.min(n, 35)
    elif ml.ml_bool(ml.ml_lt(n, 100)):
        maxd = 30
    elif ml.ml_bool(ml.ml_lt(n, 1000)):
        maxd = 25
    elif ml.ml_bool(ml.ml_lt(n, 5000)):
        maxd = 20
    else:
        maxd = 15
    errs = ml.zeros(1, ml.ml_sub(ml.min(n, maxd), 1))
    x = ml.ml_ctranspose(ml.linspace(ml.ml_neg(1), 1, ml.ml_add(n, 1)))
    xrm = x
    if ml.ml_bool(ml.ml_gt(n, 2)):
        rmIndex = ml.ml_horzcat(2, ml.ml_sub(n, 1))
    else:
        rmIndex = ml.ml_empty()
    xrm = ml.ml_set_cow(xrm, ml.ml_empty(), rmIndex)
    linComb = ml.sin(ml.ml_transpose(ml.ml_colon(1, ml.size(vals, 2))))
    fvals = ml.ml_mtimes(vals, linComb)
    fvalsrm = fvals
    fvalsrm = ml.ml_set_cow(fvalsrm, ml.ml_empty(), rmIndex)
    if ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(fvals, rmIndex), ml.inf), ml.ml_mtimes(ml.ml_mtimes(2, ml.eps), ml.norm(fvals, ml.inf)))):
        dOpt = ml.min(4, n)
    else:
        for d in ml.ml_iter(ml.ml_colon(0, ml.min(ml.ml_sub(n, 2), maxd))):
            if ml.ml_bool(ml.ml_le(d, ml.ml_mrdivide(ml.ml_sub(n, 5), 2))):
                wl = ml.abs(fhBaryWts(xrm, d, ml.ml_add(d, 2)))
                wr = ml.flipud(ml.abs(fhBaryWts(ml.flipud(xrm), d, ml.ml_add(d, 2))))
                w = ml.ml_vertcat(wl, ml.ml_mtimes(ml.ml_get(wl, ml.ml_end(wl, 0, 1)), ml.ones(ml.ml_sub(ml.ml_sub(n, 5), ml.ml_mtimes(2, d)), 1)), wr)
                w = ml.ml_set_cow(w, ml.ml_neg(ml.ml_get(w, ml.ml_colon(1, ml.ml_end(w, 0, 1), 2))), ml.ml_colon(1, ml.ml_end(w, 0, 1), 2))
            else:
                w = fhBaryWts(xrm, d)
            yyrm = bary(ml.ml_get(x, rmIndex), fvalsrm, xrm, w)
            errs = ml.ml_set_cow(errs, ml.max(ml.abs(ml.ml_sub(yyrm, ml.ml_get(fvals, rmIndex)))), ml.ml_add(d, 1))
            if ml.ml_bool(ml.ml_gt(ml.ml_get(errs, ml.ml_add(d, 1)), ml.ml_mtimes(1000, ml.min(ml.ml_get(errs, ml.ml_colon(1, ml.ml_add(d, 1))))))):
                errs = ml.ml_set_cow(errs, ml.ml_empty(), ml.ml_colon(ml.ml_add(d, 2), ml.ml_end(errs, 0, 1)))
                break
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, errs)
        ignored = _out_0
        minInd = _out_1
        dOpt = ml.ml_sub(ml.min(minInd), 1)
    if ml.ml_bool(ml.ml_le(dOpt, ml.ml_mrdivide(ml.ml_add(n, 1), 2))):
        wl = ml.abs(fhBaryWts(x, dOpt, ml.ml_add(dOpt, 1)))
        wm = ml.repmat(ml.ml_get(wl, ml.ml_end(wl, 0, 1)), ml.ml_sub(ml.ml_sub(n, 1), ml.ml_mtimes(2, dOpt)), 1)
        w = ml.ml_vertcat(wl, wm)
        w = ml.ml_get(w, ml.ml_colon(1, ml.ceil(ml.ml_mrdivide(ml.ml_add(n, 1), 2))))
        if ml.ml_bool(ml.mod(n, 2)):
            w = ml.ml_vertcat(w, ml.flipud(w))
        else:
            w = ml.ml_vertcat(ml.ml_get(w, ml.ml_colon(1, ml.ml_sub(ml.ml_end(w, 0, 1), 1))), ml.flipud(w))
        w = ml.ml_set_cow(w, ml.ml_neg(ml.ml_get(w, ml.ml_colon(1, ml.ml_end(w, 0, 1), 2))), ml.ml_colon(1, ml.ml_end(w, 0, 1), 2))
    else:
        w = fhBaryWts(x, dOpt)
    f = (lambda vals=vals, w=w, x=x: (lambda zz: bary(zz, vals, x, w)))()
    return f

def fhBaryWts(x: Any = _UNSET, d: Any = _UNSET, maxind: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (x, d, maxind) if _a is not _UNSET])
    w = ml.ml_empty()
    n = ml.ml_sub(ml.length(x), 1)
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        maxind = ml.ml_add(n, 1)
    numWeights = ml.min(ml.ml_add(n, 1), maxind)
    w = ml.zeros(numWeights, 1)
    for k in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(numWeights, 1))):
        for i in ml.ml_iter(ml.ml_colon(ml.max(0, ml.ml_sub(k, d)), ml.min(k, ml.ml_sub(n, d)))):
            s = 1
            for j in ml.ml_iter(ml.ml_colon(i, ml.min(n, ml.ml_add(i, d)))):
                if ml.ml_bool(ml.ml_ne(j, k)):
                    s = ml.ml_mrdivide(s, ml.ml_sub(ml.ml_get(x, ml.ml_add(k, 1)), ml.ml_get(x, ml.ml_add(j, 1))))
            w = ml.ml_set_cow(w, ml.ml_add(ml.ml_get(w, ml.ml_add(k, 1)), ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(1), i), s)), ml.ml_add(k, 1))
    return w

# --- Bound standalone @ClassName/*.m methods ---
