"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/simplify.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def simplify(f: Any = _UNSET, pref: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    ldata = ml.ml_empty()
    rdata = ml.ml_empty()
    tdata = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        return f
    cfs = ml.ml_getfield(f, 'coeffs')
    vals = ballfun.coeffs2vals(cfs)
    vscl = ml.max(1, ml.max(ml.abs(ml.ml_get(vals, ml.ML_COLON))))
    r_cfs = ml.max(ml.max(ml.abs(cfs), ml.ml_empty(), 2), ml.ml_empty(), 3)
    l_cfs = ml.max(ml.max(ml.abs(cfs), ml.ml_empty(), 1), ml.ml_empty(), 3)
    l_cfs = ml.ml_get(l_cfs, ml.ML_COLON)
    t_cfs = ml.max(ml.max(ml.abs(cfs), ml.ml_empty(), 1), ml.ml_empty(), 2)
    t_cfs = ml.ml_get(t_cfs, ml.ML_COLON)
    rTech = chebtech2.make(ml.ml_cell(('', r_cfs)))
    lTech = trigtech.make(ml.ml_cell(('', l_cfs)))
    tTech = trigtech.make(ml.ml_cell(('', t_cfs)))
    rvals = rTech.coeffs2vals(ml.ml_getfield(rTech, 'coeffs'))
    rdata = ml.ml_setfield(rdata, 'vscale', vscl)
    rdata = ml.ml_setfield(rdata, 'hscale', 1)
    lvals = lTech.coeffs2vals(ml.ml_getfield(lTech, 'coeffs'))
    ldata = ml.ml_setfield(ldata, 'vscale', vscl)
    ldata = ml.ml_setfield(ldata, 'hscale', 1)
    tvals = tTech.coeffs2vals(ml.ml_getfield(tTech, 'coeffs'))
    tdata = ml.ml_setfield(tdata, 'vscale', vscl)
    tdata = ml.ml_setfield(tdata, 'hscale', 1)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', rTech, ml.ml_empty(), rvals, rdata)
    resolved_r = _out_0
    cutoff_r = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', lTech, ml.ml_empty(), lvals, ldata)
    resolved_l = _out_0
    cutoff_l = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', tTech, ml.ml_empty(), tvals, tdata)
    resolved_t = _out_0
    cutoff_t = _out_1
    if ml.ml_bool(resolved_r):
        cfs = ml.ml_get(cfs, ml.ml_colon(1, cutoff_r), ml.ML_COLON, ml.ML_COLON)
    n = ml.size(cfs, 2)
    mid = ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1)
    if ml.ml_bool(resolved_l):
        cfs = ml.ml_get(cfs, ml.ML_COLON, ml.ml_colon(ml.ml_sub(mid, ml.floor(ml.ml_mrdivide(cutoff_l, 2))), ml.ml_sub(ml.ml_sub(ml.ml_add(mid, cutoff_l), ml.floor(ml.ml_mrdivide(cutoff_l, 2))), 1)), ml.ML_COLON)
    p = ml.size(cfs, 3)
    mid = ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), 1)
    if ml.ml_bool(resolved_t):
        cfs = ml.ml_get(cfs, ml.ML_COLON, ml.ML_COLON, ml.ml_colon(ml.ml_sub(mid, ml.floor(ml.ml_mrdivide(cutoff_t, 2))), ml.ml_sub(ml.ml_sub(ml.ml_add(mid, cutoff_t), ml.floor(ml.ml_mrdivide(cutoff_t, 2))), 1)))
    f = ml.ml_setfield(f, 'coeffs', cfs)
    return f
