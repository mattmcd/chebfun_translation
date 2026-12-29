"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/conv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def conv(f: Any = _UNSET, g: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if g is not _UNSET:
        g = ml.ml_copy(g)
    h = ml.ml_empty()
    if ml.ml_bool(ml.xor(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed'), ml.ml_getfield(ml.ml_get(g, 1), 'isTransposed'))):
        ml.error('CHEBFUN:CHEBFUN:conv:transposed', 'CHEBFUN dimensions do not agree.')
    transState = ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')
    nf = ml.ml_dispatch('numColumns', f)
    ng = ml.ml_dispatch('numColumns', g)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(nf, 1)) or ml.ml_bool(ml.ml_gt(ng, 1)))):
        if ml.ml_bool(ml.ml_eq(nf, ng)):
            f = ml.mat2cell(f)
            g = ml.mat2cell(g)
            h = f
            for k in ml.ml_iter(ml.ml_colon(1, nf)):
                h = ml.ml_cell_set(h, ml.conv(ml.ml_cell_get(f, k), ml.ml_cell_get(g, k), *(varargin[0] if varargin else ())), k)
        elif ml.ml_bool(ml.ml_eq(nf, 1)):
            g = ml.mat2cell(g)
            h = g
            for k in ml.ml_iter(ml.ml_colon(1, ng)):
                h = ml.ml_cell_set(h, ml.conv(f, ml.ml_cell_get(g, k), *(varargin[0] if varargin else ())), k)
        elif ml.ml_bool(ml.ml_eq(ng, 1)):
            f = ml.mat2cell(f)
            h = f
            for k in ml.ml_iter(ml.ml_colon(1, nf)):
                h = ml.ml_cell_set(h, ml.conv(ml.ml_cell_get(f, k), g, *(varargin[0] if varargin else ())), k)
        else:
            ml.error('CHEBFUN:CHEBFUN:conv:dimagree', 'CHEBFUN dimensions must agree.')
        if ml.ml_bool(ml.ml_not(transState)):
            h = ml.ml_horzcat(*ml.ml_cell_expand(h))
        else:
            h = ml.ml_vertcat(*ml.ml_cell_expand(h))
        return h
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        h = chebfun()
        return h
    oldMethod = ml.false
    same = ml.false
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
        vk = ml.ml_cell_get(varargin, k)
        if ml.ml_bool(ml.strcmpi(vk, 'old')):
            oldMethod = ml.true
        elif ml.ml_bool(ml.strcmpi(vk, 'same')):
            same = ml.true
        elif ml.ml_bool(ml.strcmpi(vk, 'full')):
            pass
        elif ml.ml_bool(ml.strcmpi(vk, 'valid')):
            ml.error('CHEBFUN:CHEBFUN:conv:validFlag', "'valid' is not yet supported.")
        else:
            ml.error('CHEBFUN:CHEBFUN:conv:badInput', 'Unknown input option %s.', vk)
    if ml.ml_bool(ml.ml_gt(ml.ml_add(ml.numel(ml.ml_getfield(f, 'funs')), ml.numel(ml.ml_getfield(g, 'funs'))), 50)):
        ml.warning('CHEBFUN:CHEBFUN:conv:piecewise', ml.ml_horzcat('Convolving CHEBFUNs with many pieces can be very slow.\\n', 'Try calling MERGE() on the inputs before calling CONV().'))
    _out_0, _out_1 = ml.ml_call_nargout(2, domain, f)
    a = _out_0
    b = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, domain, g)
    c = _out_0
    d = _out_1
    if ml.ml_bool(ml.any(ml.isinf(ml.ml_horzcat(a, b, c, d)))):
        ml.error('CHEBFUN:CHEBFUN:conv:bounded', 'CONV only supports CHEBFUN objects on bounded domains.')
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(oldMethod) or ml.ml_bool(ml.ml_dispatch('issing', f)))) or ml.ml_bool(ml.ml_dispatch('issing', g)))):
        h = oldConv(f, g)
    else:
        if ml.ml_bool(ml.ml_gt(ml.ml_sub(b, a), ml.ml_sub(d, c))):
            h = ml.conv(g, f)
            return h
        h = chebfun(0, ml.ml_horzcat(ml.ml_add(a, c), ml.ml_add(b, d)))
        for j in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(g, 'funs')))):
                hjk = ml.conv(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), j), ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), k))
                h = myplus(h, chebfun(hjk))
        dom = domain(h)
        intDom = ml.ml_get(dom, ml.ml_colon(2, ml.ml_sub(ml.ml_end(dom, 0, 1), 1)))
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(h, 'pointValues'), ml.ml_mtimes(ml.ml_mrdivide(1, 2), ml.ml_add(ml.feval(h, ml.ml_transpose(intDom), 'left'), ml.feval(h, ml.ml_transpose(intDom), 'right'))), ml.ml_colon(2, ml.ml_sub(ml.ml_end(ml.ml_getfield_or_empty(h, 'pointValues'), 0, 1), 1)))
        h = ml.ml_setfield(h, 'pointValues', _nested_tmp)
    if ml.ml_bool(same):
        h = ml.ml_dispatch('restrict', h, ml.ml_horzcat(a, b))
    if ml.ml_bool(transState):
        h = ml.ml_transpose(h)
    h = ml.ml_dispatch('simplify', h)
    return h

def myplus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'tweakDomain', f, g)
    f = _out_0
    g = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, domain, g)
    c = _out_0
    d = _out_1
    fTmp = ml.ml_dispatch('restrict', f, ml.ml_horzcat(c, d))
    hTmp = ml.ml_add(fTmp, g)
    h = ml.ml_dispatch('defineInterval', f, ml.ml_horzcat(c, d), hTmp)
    return h

def oldConv(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    data = ml.ml_empty()
    dom = ml.ml_empty()
    funs = ml.ml_empty()
    p = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.ml_getfield(f, 'domain'), ml.ml_getfield(g, 'domain'))
    A = _out_0
    B = _out_1
    dom = ml.ml_transpose(ml.unique(ml.ml_add(ml.ml_get(A, ml.ML_COLON), ml.ml_get(B, ml.ML_COLON))))
    dom = ml.ml_set_cow(dom, ml.ml_empty(), ml.ml_lt(ml.diff(dom), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.max(ml.abs(ml.ml_get(dom, ml.ml_horzcat(1, ml.ml_end(dom, 0, 1))))))))
    dom = ml.ml_set_cow(dom, ml.ml_empty(), ml.isnan(dom))
    hs = ml.max(ml.ml_dispatch('hscale', f), ml.ml_dispatch('hscale', g))
    vs = ml.ml_mtimes(2, ml.max(ml.ml_horzcat(ml.ml_dispatch('vscale', f), ml.ml_dispatch('vscale', g))))
    p = chebfunpref()
    p = ml.ml_setfield(p, 'splitting', ml.false)
    p = ml.ml_setfield(p, 'blowup', ml.false)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(p, 'techPrefs'), 'extrapolate', ml.true)
    p = ml.ml_setfield(p, 'techPrefs', _nested_tmp)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(p, 'techPrefs'), 'refinementFunction', 'nested')
    p = ml.ml_setfield(p, 'techPrefs', _nested_tmp)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(p, 'techPrefs'), 'sampleTest', ml.false)
    p = ml.ml_setfield(p, 'techPrefs', _nested_tmp)
    funs = ml.cell(1, ml.ml_sub(ml.length(dom), 1))
    for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.length(dom), 1))):
        data = ml.ml_setfield(data, 'domain', ml.ml_get(dom, ml.ml_colon(k, ml.ml_add(k, 1))))
        data = ml.ml_setfield(data, 'vscale', vs)
        data = ml.ml_setfield(data, 'hscale', hs)
        newFun = bndfun((lambda f=f, g=g: (lambda x: convIntegral(x, f, g)))(), data, p)
        vs = ml.max(ml.get(newFun, 'vscale'), vs)
        funs = ml.ml_cell_set(funs, newFun, k)
    h = chebfun(funs)
    h = ml.ml_setfield(h, 'isTransposed', ml.ml_getfield(f, 'isTransposed'))
    return h

def convIntegral(x: Any = _UNSET, f: Any = _UNSET, g: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    a = ml.ml_get(ml.ml_getfield(f, 'domain', False), 1)
    b = ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))
    c = ml.ml_get(ml.ml_getfield(g, 'domain', False), 1)
    d = ml.ml_get(ml.ml_getfield(g, 'domain', False), ml.ml_end(ml.ml_getfield(g, 'domain', False), 0, 1))
    out = ml.ml_mtimes(0, x)
    for k in ml.ml_iter(ml.ml_colon(1, ml.length(x))):
        A = ml.max(a, ml.ml_sub(ml.ml_get(x, k), d))
        B = ml.min(b, ml.ml_sub(ml.ml_get(x, k), c))
        if ml.ml_bool(ml.ml_lt(A, B)):
            ends = ml.union(ml.ml_sub(ml.ml_get(x, k), ml.ml_getfield(g, 'domain')), ml.ml_getfield(f, 'domain'))
            dom = ml.ml_horzcat(A, ml.ml_get(ends, ml.ml_and(ml.ml_lt(A, ends), ml.ml_lt(ends, B))), B)
            for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.length(dom), 1))):
                integrand = (lambda f=f, g=g, k=k, x=x: (lambda t: ml.ml_times(ml.feval(f, t), ml.feval(g, ml.ml_sub(ml.ml_get(x, k), t)))))()
                if ml.ml_bool(ml.verLessThan('matlab', '7.14')):
                    out = ml.ml_set_cow(out, ml.ml_add(ml.ml_get(out, k), ml.quadgk(integrand, ml.ml_get(dom, j), ml.ml_get(dom, ml.ml_add(j, 1)), 'AbsTol', 1e-15, 'RelTol', ml.ml_mtimes(100, ml.eps))), k)
                else:
                    out = ml.ml_set_cow(out, ml.ml_add(ml.ml_get(out, k), ml.integral(integrand, ml.ml_get(dom, j), ml.ml_get(dom, ml.ml_add(j, 1)), 'AbsTol', 1e-15, 'RelTol', 1e-15)), k)
    return out
