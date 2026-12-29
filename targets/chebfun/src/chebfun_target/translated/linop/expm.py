"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/expm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def expm(L: Any = _UNSET, t: Any = _UNSET, u0: Any = _UNSET, prefs: Any = _UNSET) -> Any:
    u = ml.ml_empty()
    dimVals = ml.ml_empty()
    disc = ml.ml_empty()
    discu = ml.ml_empty()
    f = ml.ml_empty()
    discType = ml.ml_getfield(prefs, 'discretization')
    isFun = ml.ml_dispatch('isFunVariable', L)
    if ml.ml_bool(ml.isa(discType, 'function_handle')):
        disc = ml.ml_get(discType, L)
        disc = ml.ml_setfield(disc, 'domain', domain.merge(ml.ml_getfield(disc, 'domain'), ml.ml_getfield(u0, 'domain')))
        dimVals = disc.dimensionValues(prefs)
        dimVals = ml.ml_set_cow(dimVals, ml.ml_empty(), ml.ml_lt(dimVals, ml.length(u0)))
        disc = ml.ml_setfield(disc, 'dimension', ml.repmat(ml.ml_get(dimVals, 1), 1, ml.ml_sub(ml.numel(ml.ml_getfield(disc, 'domain')), 1)))
    else:
        disc = discType
        dimVals = ml.max(ml.ml_getfield(disc, 'dimension'))
    if ml.ml_bool(ml.isempty(ml.ml_getfield(L, 'continuity'))):
        disc = ml.ml_setfield(disc, 'source', ml.ml_dispatch('deriveContinuity', ml.ml_getfield(disc, 'source'), ml.ml_getfield(disc, 'domain')))
    numInt = ml.ml_getfield(disc, 'numIntervals')
    isDone = ml.ml_false(1, numInt)
    if ml.ml_bool(ml.isa(u0, 'chebfun')):
        u0 = chebmatrix(ml.ml_cell((u0,)))
    elif ml.ml_bool(ml.ml_not(ml.isa(u0, 'chebmatrix'))):
        ml.error('CHEBFUN:LINOP:expm:unknown', 'No support for inputs of type %s.', ml.class_(u0))
    if ml.ml_bool(ml.ml_not(ml.all(ml.isfinite(ml.ml_getfield(L, 'domain'))))):
        ml.error('CHEBFUN:LINOP:expm:infDom', 'Unbounded domains are not supported.')
    allU = chebmatrix(ml.ml_cell())
    for i in ml.ml_iter(ml.ml_colon(1, ml.length(t))):
        if ml.ml_bool(ml.ml_eq(t, 0)):
            allU = ml.ml_horzcat(allU, u0)
            continue
        for dim in ml.ml_iter(dimVals):
            _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(disc, 'dimension'), dim, ml.ml_not(isDone))
            disc = ml.ml_setfield(disc, 'dimension', _nested_tmp)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.expm, disc, ml.ml_get(t, i))
            E = _out_0
            P = _out_1
            discu = disc
            do = ml.ml_dispatch('getExpmDimAdjust', disc)
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(u0, 'blocks')))):
                discu = ml.ml_setfield(discu, 'dimension', ml.ml_add(ml.ml_getfield(disc, 'dimension'), ml.ml_get(do, k)))
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'blocks'), discu.toValues(ml.ml_cell_get(ml.ml_getfield(u0, 'blocks', False), k), 1), k, 1)
                f = ml.ml_setfield(f, 'blocks', _nested_tmp)
            v0 = ml.cell2mat(ml.ml_getfield(f, 'blocks'))
            v = ml.ml_mtimes(P, ml.ml_mtimes(E, v0))
            u = ml.ml_dispatch('partition', disc, v)
            uFun = ml.ml_get(u, isFun)
            vscale = ml.ml_get(ml.ml_getfield(discu, 'scale', False), uFun)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'testConvergence', disc, uFun, vscale, prefs)
            isDone = _out_0
            cutoff = _out_1
            if ml.ml_bool(ml.all(isDone)):
                break
        if ml.ml_bool(ml.ml_not(ml.all(isDone))):
            ml.warning('CHEBFUN:LINOP:expm:noConverge', 'Matrix exponential may not have converged.')
        ucell = ml.ml_dispatch('mat2fun', disc, u, cutoff)
        if ml.ml_bool(ml.ml_gt(numInt, 1)):
            doMerge = (lambda f: ml.ml_dispatch('merge', f))
            ucell = ml.cellfun(doMerge, ucell, 'uniform', ml.false)
        allU = ml.ml_horzcat(allU, chebmatrix(ucell))
    u = allU
    if ml.ml_bool(ml.all(ml.ml_eq(ml.size(u), ml.ml_horzcat(1, 1)))):
        u = ml.ml_cell_get(u, 1)
    return u
