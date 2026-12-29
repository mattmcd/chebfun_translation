"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/tweakDomain.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def tweakDomain(f: Any = _UNSET, g: Any = _UNSET, tol: Any = _UNSET, side: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, g, tol, side) if _a is not _UNSET])
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if g is not _UNSET:
            g = ml.ml_copy(g)
        newBreaksLocF = ml.ml_empty()
        newBreaksLocG = ml.ml_empty()
        fDom = ml.ml_empty()
        gDom = ml.ml_empty()
        newBreaks = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            g = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            tol = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
            newBreaksLocF = ml.ml_empty()
            newBreaksLocG = ml.ml_empty()
            return ml.ml_return_n(_nargout, f, g, newBreaksLocF, newBreaksLocG)
        if ml.ml_bool((ml.ml_bool(ml.isnumeric(g)) or ml.ml_bool(ml.isa(g, 'domain')))):
            dom = ml.unique(g)
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(f), 1)) and ml.ml_bool(ml.isempty(dom)))):
                return ml.ml_return_n(_nargout, f, g, newBreaksLocF, newBreaksLocG)
            if ml.ml_bool(ml.ml_ge(ml.numel(dom), 2)):
                domGiven = ml.true
                dom = g
            else:
                domGiven = ml.false
                dom = domain(f)
            if ml.ml_bool(ml.isempty(tol)):
                hsg = ml.norm(ml.ml_get(dom, ml.ml_horzcat(1, ml.ml_end(dom, 0, 1))), ml.inf)
                if ml.ml_bool(ml.isinf(hsg)):
                    hsg = 1
                tol = ml.ml_mtimes(1e-15, ml.max(ml.ml_dispatch('hscale', f), hsg))
            dummy = ml.struct('domain', dom)
            newBreaksLocF = ml.cell(1, ml.numel(f))
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
                _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tweakDomain', ml.ml_get(f, k), dummy, tol, 1)
                f = ml.ml_set_cow(f, _out_0, k)
                dummy = _out_1
                newBreaksLocF = ml.ml_cell_set(newBreaksLocF, _out_2, k)
                ignored = _out_3
            if ml.ml_bool(domGiven):
                g = ml.ml_getfield(dummy, 'domain')
            return ml.ml_return_n(_nargout, f, g, newBreaksLocF, newBreaksLocG)
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.numel(f), 1)) or ml.ml_bool(ml.ml_gt(ml.numel(g), 1)))):
            ml.error('CHEBFUN:CHEBFUN:tweakDomain:quasi', 'tweakDomain does not support multiple quasimatrix inputs.')
        if ml.ml_bool(ml.isempty(tol)):
            hs = ml.max(ml.ml_dispatch('hscale', f), ml.ml_dispatch('hscale', g))
            tol = ml.ml_mtimes(2e-15, hs)
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 4)) or ml.ml_bool(ml.isempty(side)))):
            side = 0
        fDom = ml.ml_getfield(f, 'domain')
        gDom = ml.ml_getfield(g, 'domain')
        tinyIntsF = ml.ml_lt(ml.diff(fDom), ml.ml_mtimes(2, tol))
        fDom = ml.ml_set_cow(fDom, ml.NaN, ml.ml_or(ml.ml_horzcat(tinyIntsF, 0), ml.ml_horzcat(0, tinyIntsF)))
        tinyIntsG = ml.ml_lt(ml.diff(gDom), ml.ml_mtimes(2, tol))
        gDom = ml.ml_set_cow(gDom, ml.NaN, ml.ml_or(ml.ml_horzcat(tinyIntsG, 0), ml.ml_horzcat(0, tinyIntsG)))
        diffDomains = ml.bsxfun((lambda a, b: ml.abs(ml.ml_sub(a, b))), fDom, ml.ml_transpose(gDom))
        idx = ml.ml_and(ml.ml_gt(diffDomains, 0), ml.ml_lt(diffDomains, tol))
        newBreaksLocF = ml.max(idx, ml.ml_empty(), 1)
        newBreaksLocG = ml.ml_transpose(ml.max(idx, ml.ml_empty(), 2))
        if ml.ml_bool(ml.ml_eq(side, 0)):
            newBreaks = ml.ml_mrdivide(ml.ml_add(ml.ml_get(ml.ml_getfield(f, 'domain', False), newBreaksLocF), ml.ml_get(ml.ml_getfield(g, 'domain', False), newBreaksLocG)), 2)
        elif ml.ml_bool(ml.ml_lt(side, 0)):
            newBreaks = ml.ml_get(ml.ml_getfield(f, 'domain', False), newBreaksLocF)
        else:
            newBreaks = ml.ml_get(ml.ml_getfield(g, 'domain', False), newBreaksLocG)
        rndIdx = ml.ml_lt(ml.abs(ml.ml_sub(ml.round(newBreaks), newBreaks)), tol)
        newBreaks = ml.ml_set_cow(newBreaks, ml.round(ml.ml_get(newBreaks, rndIdx)), rndIdx)
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'domain'), newBreaks, newBreaksLocF)
        f = ml.ml_setfield(f, 'domain', _nested_tmp)
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(g, 'domain'), newBreaks, newBreaksLocG)
        g = ml.ml_setfield(g, 'domain', _nested_tmp)
        newBreaksLocF = ml.find(newBreaksLocF)
        newBreaksLocG = ml.find(newBreaksLocG)
        for k in ml.ml_iter(newBreaksLocF):
            if ml.ml_bool(ml.ml_eq(k, 1)):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.ml_dispatch('changeMap', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(k, ml.ml_add(k, 1)))), k)
                f = ml.ml_setfield(f, 'funs', _nested_tmp)
            elif ml.ml_bool(ml.ml_eq(k, ml.ml_add(ml.numel(ml.ml_getfield(f, 'funs')), 1))):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.ml_dispatch('changeMap', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), ml.ml_sub(k, 1)), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(ml.ml_sub(k, 1), k))), ml.ml_sub(k, 1))
                f = ml.ml_setfield(f, 'funs', _nested_tmp)
            else:
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.ml_dispatch('changeMap', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), ml.ml_sub(k, 1)), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(ml.ml_sub(k, 1), k))), ml.ml_sub(k, 1))
                f = ml.ml_setfield(f, 'funs', _nested_tmp)
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.ml_dispatch('changeMap', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_horzcat(k, ml.ml_add(k, 1)))), k)
                f = ml.ml_setfield(f, 'funs', _nested_tmp)
        for k in ml.ml_iter(newBreaksLocG):
            if ml.ml_bool(ml.ml_not(ml.isa(g, 'chebfun'))):
                return ml.ml_return_n(_nargout, f, g, newBreaksLocF, newBreaksLocG)
            elif ml.ml_bool(ml.ml_eq(k, 1)):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(g, 'funs'), ml.ml_dispatch('changeMap', ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), k), ml.ml_get(ml.ml_getfield(g, 'domain', False), ml.ml_horzcat(k, ml.ml_add(k, 1)))), k)
                g = ml.ml_setfield(g, 'funs', _nested_tmp)
            elif ml.ml_bool(ml.ml_eq(k, ml.ml_add(ml.numel(ml.ml_getfield(g, 'funs')), 1))):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(g, 'funs'), ml.ml_dispatch('changeMap', ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), ml.ml_sub(k, 1)), ml.ml_get(ml.ml_getfield(g, 'domain', False), ml.ml_horzcat(ml.ml_sub(k, 1), k))), ml.ml_sub(k, 1))
                g = ml.ml_setfield(g, 'funs', _nested_tmp)
            else:
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(g, 'funs'), ml.ml_dispatch('changeMap', ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), ml.ml_sub(k, 1)), ml.ml_get(ml.ml_getfield(g, 'domain', False), ml.ml_horzcat(ml.ml_sub(k, 1), k))), ml.ml_sub(k, 1))
                g = ml.ml_setfield(g, 'funs', _nested_tmp)
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(g, 'funs'), ml.ml_dispatch('changeMap', ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), k), ml.ml_get(ml.ml_getfield(g, 'domain', False), ml.ml_horzcat(k, ml.ml_add(k, 1)))), k)
                g = ml.ml_setfield(g, 'funs', _nested_tmp)
        return ml.ml_return_n(_nargout, f, g, newBreaksLocF, newBreaksLocG)
