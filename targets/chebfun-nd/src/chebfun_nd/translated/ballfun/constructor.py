"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def constructor(f: Any = _UNSET, op: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f, op) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        return f
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, parseInputs, op, *(varargin[0] if varargin else ()))
    op = _out_0
    pref = _out_1
    isVectorized = _out_2
    fixedSize = _out_3
    tech = pref.tech()
    tpref = ml.ml_getfield(tech, 'techPref')
    grid1 = ml.ml_getfield(tpref, 'minSamples')
    grid2 = ml.ml_getfield(tpref, 'minSamples')
    grid3 = ml.ml_getfield(tpref, 'minSamples')
    grid1 = ml.ml_sub(ml.ml_add(grid1, 1), ml.mod(grid1, 2))
    grid2 = ml.ml_add(grid2, ml.mod(grid2, 2))
    grid3 = ml.max(4, ml.ml_add(grid3, ml.mod(grid3, 2)))
    maxSample = ml.ml_getfield(tpref, 'maxLength')
    if ml.ml_bool(ml.isa(op, 'ballfun')):
        f = ml.ml_dispatch('simplify', op)
        f = fixTheSize(f, fixedSize)
        return f
    elif ml.ml_bool(ml.isa(op, 'double')):
        f = constructFromDouble(f, op)
        f = fixTheSize(f, fixedSize)
        return f
    isHappy = 0
    failure = 0
    while ml.ml_bool((ml.ml_bool(ml.ml_not(isHappy)) and ml.ml_bool(ml.ml_not(failure)))):
        vals = evaluate(op, ml.ml_horzcat(grid1, grid2, grid3), isVectorized)
        vscale = ml.max(ml.abs(ml.ml_get(vals, ml.ML_COLON)))
        if ml.ml_bool(ml.isinf(vscale)):
            ml.error('CHEBFUN:BALLFUN:constructor:inf', 'Function returned INF when evaluated')
        elif ml.ml_bool(ml.any(ml.isnan(ml.ml_get(vals, ml.ML_COLON)))):
            ml.error('CHEBFUN:BALLFUN:constructor:nan', 'Function returned NaN when evaluated')
        if ml.ml_bool(ml.ml_gt(ml.max(ml.ml_horzcat(ml.ml_mtimes(grid1, grid2), ml.ml_mtimes(grid2, grid3), ml.ml_mtimes(grid1, grid3))), maxSample)):
            ml.warning('CHEBFUN:BALLFUN:constructor:dimensions', 'Not well-approximated by a Chebyshev-Fourier-Fourier expansion.')
            failure = 1
        _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, ballfunHappiness, vals)
        grid1 = _out_0
        grid2 = _out_1
        grid3 = _out_2
        cutoffs = _out_3
        resolved = _out_4
        isHappy = ml.all(resolved)
    grid1 = ml.ml_sub(ml.ml_add(ml.ml_get(cutoffs, 1), 1), ml.mod(ml.ml_get(cutoffs, 1), 2))
    grid2 = ml.ml_add(ml.ml_get(cutoffs, 2), ml.mod(ml.ml_get(cutoffs, 2), 2))
    grid3 = ml.max(4, ml.ml_add(ml.ml_get(cutoffs, 3), ml.mod(ml.ml_get(cutoffs, 3), 2)))
    _out_0, _out_1 = ml.ml_call_nargout(2, evaluate, op, ml.ml_horzcat(grid1, grid2, grid3), isVectorized)
    vals = _out_0
    isReal = _out_1
    cfs = ballfun.vals2coeffs(vals)
    if ml.ml_bool(ml.ml_get(resolved, 1)):
        cfs = ml.ml_get(cfs, ml.ml_colon(1, ml.ml_get(cutoffs, 1)), ml.ML_COLON, ml.ML_COLON)
    n = ml.size(cfs, 2)
    mid = ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1)
    if ml.ml_bool(ml.ml_get(resolved, 2)):
        cfs = ml.ml_get(cfs, ml.ML_COLON, ml.ml_colon(ml.ml_sub(mid, ml.floor(ml.ml_mrdivide(ml.ml_get(cutoffs, 2), 2))), ml.ml_sub(ml.ml_sub(ml.ml_add(mid, ml.ml_get(cutoffs, 2)), ml.floor(ml.ml_mrdivide(ml.ml_get(cutoffs, 2), 2))), 1)), ml.ML_COLON)
    p = ml.size(cfs, 3)
    mid = ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), 1)
    if ml.ml_bool(ml.ml_get(resolved, 3)):
        cfs = ml.ml_get(cfs, ml.ML_COLON, ml.ML_COLON, ml.ml_colon(ml.ml_sub(mid, ml.floor(ml.ml_mrdivide(ml.ml_get(cutoffs, 3), 2))), ml.ml_sub(ml.ml_sub(ml.ml_add(mid, ml.ml_get(cutoffs, 3)), ml.floor(ml.ml_mrdivide(ml.ml_get(cutoffs, 3), 2))), 1)))
    f = ml.ml_setfield(f, 'coeffs', cfs)
    f = ml.ml_setfield(f, 'isReal', isReal)
    f = ml.ml_setfield(f, 'domain', ml.ml_horzcat(0, 1, ml.ml_neg(ml.pi), ml.pi, 0, ml.pi))
    f = fixTheSize(f, fixedSize)
    return f

def constructFromDouble(f: Any = _UNSET, op: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_eq(ml.numel(op), 1)):
        f = ballfun((lambda op=op: ml.ml_anon((lambda x, y, z: ml.ml_add(op, ml.ml_mtimes(0, x))), '@(x,y,z)op+0*x'))())
        return f
    _out_0, _out_1 = ml.ml_call_nargout(2, ImposeBMC, op)
    vals = _out_0
    isReal = _out_1
    f = ml.ml_setfield(f, 'coeffs', ballfun.vals2coeffs(vals))
    f = ml.ml_setfield(f, 'isReal', isReal)
    f = ml.ml_setfield(f, 'domain', ml.ml_horzcat(0, 1, ml.ml_neg(ml.pi), ml.pi, 0, ml.pi))
    f = ml.ml_dispatch('simplify', f)
    return f

def evaluate(op: Any = _UNSET, S: Any = _UNSET, isVectorized: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        vals = ml.ml_empty()
        isReal = ml.ml_empty()
        g = ml.ml_empty()
        h = ml.ml_empty()
        m = ml.ml_get(S, 1)
        n = ml.ml_get(S, 2)
        p = ml.ml_get(S, 3)
        r = chebpts(m)
        lam = ml.ml_vertcat(ml.ml_mtimes(ml.pi, trigpts(n)), ml.pi)
        th = ml.ml_vertcat(ml.ml_mtimes(ml.pi, trigpts(p)), ml.pi)
        f1 = (lambda op=op: ml.ml_anon((lambda r, lam, th: ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_get(op, r, lam, th), ml.ml_mtimes(0, r)), ml.ml_mtimes(0, lam)), ml.ml_mtimes(0, th))), '@(r,lam,th)op(r,lam,th)+0*r+0*lam+0*th'))()
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, ml.ml_get(r, ml.ml_colon(ml.ml_add(ml.floor(ml.ml_mrdivide(m, 2)), 1), m)), ml.ml_get(lam, ml.ml_colon(1, ml.ml_add(ml.ml_mrdivide(n, 2), 1))), ml.ml_get(th, ml.ml_colon(ml.ml_add(ml.ml_mrdivide(p, 2), 1), ml.ml_add(p, 1))))
        rrg = _out_0
        llg = _out_1
        ttg = _out_2
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, ml.ml_get(r, ml.ml_colon(ml.ml_add(ml.floor(ml.ml_mrdivide(m, 2)), 1), m)), ml.ml_get(lam, ml.ml_colon(ml.ml_add(ml.ml_mrdivide(n, 2), 1), ml.ml_end(lam, 0, 1))), ml.ml_get(th, ml.ml_colon(ml.ml_add(ml.ml_mrdivide(p, 2), 1), ml.ml_add(p, 1))))
        rrh = _out_0
        llh = _out_1
        tth = _out_2
        if ml.ml_bool(ml.ml_not(isVectorized)):
            g = ml.feval(f1, rrg, llg, ttg)
            h = ml.feval(f1, rrh, llh, tth)
        else:
            g = ml.zeros(ml.size(rrg))
            h = ml.zeros(ml.size(rrh))
            for i1 in ml.ml_iter(ml.ml_colon(1, ml.size(g, 1))):
                for j1 in ml.ml_iter(ml.ml_colon(1, ml.size(g, 2))):
                    for k1 in ml.ml_iter(ml.ml_colon(1, ml.size(g, 3))):
                        g = ml.ml_set_cow(g, ml.ml_get(f1, ml.ml_get(rrg, i1, j1, k1), ml.ml_get(llg, i1, j1, k1), ml.ml_get(ttg, i1, j1, k1)), i1, j1, k1)
                        h = ml.ml_set_cow(h, ml.ml_get(f1, ml.ml_get(rrh, i1, j1, k1), ml.ml_get(llh, i1, j1, k1), ml.ml_get(tth, i1, j1, k1)), i1, j1, k1)
        _out_0, _out_1 = ml.ml_call_nargout(2, ImposeBMC, g, h)
        vals = _out_0
        isReal = _out_1
        return ml.ml_return_n(_nargout, vals, isReal)

def ImposeBMC(f: Any = _UNSET, h: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, h) if _a is not _UNSET])
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if h is not _UNSET:
            h = ml.ml_copy(h)
        vals = ml.ml_empty()
        isReal = ml.ml_empty()
        g = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, f)
            m = _out_0
            n = _out_1
            p = _out_2
            if ml.ml_bool(ml.ml_ne(ml.mod(n, 2), 0)):
                ml.error('CHEBFUN:BALLFUN:constructor:sizevalues', 'When constructing from values the number of columns must be even.')
            if ml.ml_bool(ml.ml_lt(p, 2)):
                ml.error('CHEBFUN:BALLFUN:constructor:sizevalues', 'When constructing from values the number of tubes must be greater than 2.')
            g = ml.ml_get(f, ml.ML_COLON, ml.ml_colon(1, ml.ml_add(ml.ml_mrdivide(n, 2), 1)), ml.ML_COLON)
            h = ml.ml_get(f, ml.ML_COLON, ml.ml_horzcat(ml.ml_colon(ml.ml_add(ml.ml_mrdivide(n, 2), 1), ml.ml_end(f, 1, 3)), 1), ml.ML_COLON)
        else:
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, f)
            m = _out_0
            n = _out_1
            p = _out_2
            g = f
            n = ml.ml_sub(ml.ml_mtimes(2, n), 2)
        m = ml.ml_sub(ml.ml_mtimes(2, m), 1)
        p = ml.ml_sub(ml.ml_mtimes(2, p), 2)
        vals = ml.zeros(m, n, p)
        g0 = ml.ml_get(g, 1, ml.ML_COLON, ml.ML_COLON)
        h0 = ml.ml_get(h, 1, ml.ml_colon(2, ml.ml_end(h, 1, 3)), ml.ML_COLON)
        m_zeroR = ml.mean(ml.ml_horzcat(ml.mean(ml.ml_get(g0, ml.ML_COLON)), ml.mean(ml.ml_get(h0, ml.ML_COLON))))
        g = ml.ml_set_cow(g, m_zeroR, 1, ml.ML_COLON, ml.ML_COLON)
        h = ml.ml_set_cow(h, m_zeroR, 1, ml.ML_COLON, ml.ML_COLON)
        m_zeroT = ml.mean(ml.ml_horzcat(ml.mean(ml.ml_get(g, ml.ML_COLON, ml.ML_COLON, 1), 2), ml.mean(ml.ml_get(h, ml.ML_COLON, ml.ml_colon(2, ml.ml_end(h, 1, 3)), 1), 2)), 2)
        g = ml.ml_set_cow(g, ml.repmat(m_zeroT, 1, ml.size(g, 2)), ml.ML_COLON, ml.ML_COLON, 1)
        h = ml.ml_set_cow(h, ml.repmat(m_zeroT, 1, ml.size(g, 2)), ml.ML_COLON, ml.ML_COLON, 1)
        m_piT = ml.mean(ml.ml_horzcat(ml.mean(ml.ml_get(g, ml.ML_COLON, ml.ML_COLON, ml.ml_end(g, 2, 3)), 2), ml.mean(ml.ml_get(h, ml.ML_COLON, ml.ml_colon(2, ml.ml_end(h, 1, 3)), ml.ml_end(h, 2, 3)), 2)), 2)
        g = ml.ml_set_cow(g, ml.repmat(m_piT, 1, ml.size(g, 2)), ml.ML_COLON, ml.ML_COLON, ml.ml_end(g, 2, 3))
        h = ml.ml_set_cow(h, ml.repmat(m_piT, 1, ml.size(g, 2)), ml.ML_COLON, ml.ML_COLON, ml.ml_end(h, 2, 3))
        flip1g = ml.flip(ml.ml_get(g, ml.ml_colon(ml.ml_add(1, ml.mod(m, 2)), ml.ml_end(g, 0, 3)), ml.ML_COLON, ml.ML_COLON), 1)
        flip1h = ml.flip(ml.ml_get(h, ml.ml_colon(ml.ml_add(1, ml.mod(m, 2)), ml.ml_end(h, 0, 3)), ml.ML_COLON, ml.ML_COLON), 1)
        vals = ml.ml_set_cow(vals, ml.ml_get(g, ml.ML_COLON, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(ml.ml_end(g, 2, 3), 1))), ml.ml_colon(ml.ml_add(ml.floor(ml.ml_mrdivide(m, 2)), 1), m), ml.ml_colon(1, ml.ml_add(ml.ml_mrdivide(n, 2), 1)), ml.ml_colon(ml.ml_add(ml.floor(ml.ml_mrdivide(ml.ml_add(p, 1), 2)), 1), p))
        vals = ml.ml_set_cow(vals, ml.ml_get(h, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(ml.ml_end(h, 1, 3), 1)), ml.ml_colon(1, ml.ml_sub(ml.ml_end(h, 2, 3), 1))), ml.ml_colon(ml.ml_add(ml.floor(ml.ml_mrdivide(m, 2)), 1), m), ml.ml_colon(ml.ml_add(ml.ml_mrdivide(n, 2), 1), n), ml.ml_colon(ml.ml_add(ml.floor(ml.ml_mrdivide(ml.ml_add(p, 1), 2)), 1), p))
        vals = ml.ml_set_cow(vals, ml.flip(ml.ml_get(flip1h, ml.ML_COLON, ml.ML_COLON, ml.ml_colon(2, ml.ml_end(flip1h, 2, 3))), 3), ml.ml_colon(1, ml.floor(ml.ml_mrdivide(m, 2))), ml.ml_colon(1, ml.ml_add(ml.ml_mrdivide(n, 2), 1)), ml.ml_colon(ml.ml_add(ml.floor(ml.ml_mrdivide(ml.ml_add(p, 1), 2)), 1), p))
        vals = ml.ml_set_cow(vals, ml.flip(ml.ml_get(flip1g, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(ml.ml_end(flip1g, 1, 3), 1)), ml.ml_colon(2, ml.ml_end(flip1g, 2, 3))), 3), ml.ml_colon(1, ml.floor(ml.ml_mrdivide(m, 2))), ml.ml_colon(ml.ml_add(ml.ml_mrdivide(n, 2), 1), n), ml.ml_colon(ml.ml_add(ml.floor(ml.ml_mrdivide(ml.ml_add(p, 1), 2)), 1), p))
        vals = ml.ml_set_cow(vals, ml.flip(ml.ml_get(h, ml.ML_COLON, ml.ML_COLON, ml.ml_colon(2, ml.ml_end(h, 2, 3))), 3), ml.ml_colon(ml.ml_add(ml.floor(ml.ml_mrdivide(m, 2)), 1), m), ml.ml_colon(1, ml.ml_add(ml.ml_mrdivide(n, 2), 1)), ml.ml_colon(1, ml.floor(ml.ml_mrdivide(ml.ml_add(p, 1), 2))))
        vals = ml.ml_set_cow(vals, ml.flip(ml.ml_get(g, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(ml.ml_end(g, 1, 3), 1)), ml.ml_colon(2, ml.ml_end(g, 2, 3))), 3), ml.ml_colon(ml.ml_add(ml.floor(ml.ml_mrdivide(m, 2)), 1), m), ml.ml_colon(ml.ml_add(ml.ml_mrdivide(n, 2), 1), n), ml.ml_colon(1, ml.floor(ml.ml_mrdivide(ml.ml_add(p, 1), 2))))
        vals = ml.ml_set_cow(vals, ml.ml_get(flip1h, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(ml.ml_end(flip1h, 1, 3), 1)), ml.ml_colon(1, ml.ml_sub(ml.ml_end(flip1h, 2, 3), 1))), ml.ml_colon(1, ml.floor(ml.ml_mrdivide(m, 2))), ml.ml_colon(ml.ml_add(ml.ml_mrdivide(n, 2), 1), n), ml.ml_colon(1, ml.floor(ml.ml_mrdivide(ml.ml_add(p, 1), 2))))
        vals = ml.ml_set_cow(vals, ml.ml_get(flip1g, ml.ML_COLON, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(ml.ml_end(flip1g, 2, 3), 1))), ml.ml_colon(1, ml.floor(ml.ml_mrdivide(m, 2))), ml.ml_colon(1, ml.ml_add(ml.ml_mrdivide(n, 2), 1)), ml.ml_colon(1, ml.floor(ml.ml_mrdivide(ml.ml_add(p, 1), 2))))
        if ml.ml_bool(ml.ml_lt(ml.norm(ml.imag(ml.ml_get(vals, ml.ML_COLON))), ml.ml_mtimes(ml.ml_mpower(10, 5), ml.eps))):
            isReal = 1
            vals = ml.real(vals)
        else:
            isReal = 0
        return ml.ml_return_n(_nargout, vals, isReal)

def fixTheSize(f: Any = _UNSET, fixedSize: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_not(ml.isempty(fixedSize))):
        f = ml.ml_setfield(f, 'coeffs', ml.ml_dispatch('coeffs3', f, ml.ml_get(fixedSize, 1), ml.ml_get(fixedSize, 2), ml.ml_get(fixedSize, 3)))
    return f

def parseInputs(op: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if op is not _UNSET:
            op = ml.ml_copy(op)
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        pref = ml.ml_empty()
        isVectorized = ml.ml_empty()
        fixedSize = ml.ml_empty()
        isVectorized = 0
        isCoeffs = 0
        fixedSize = ml.ml_empty()
        pref = chebfunpref()
        isPref = ml.find(ml.cellfun(ml.ml_anon((lambda p: ml.isa(p, 'chebfunpref')), "@(p)isa(p,'chebfunpref')"), varargin))
        if ml.ml_bool(ml.any(isPref)):
            pref = ml.ml_cell_get(varargin, isPref)
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), isPref)
        if ml.ml_bool(ml.isa(op, 'char')):
            op = str2op(op)
        if ml.ml_bool(ml.isa(op, 'function_handle')):
            ispolar = (ml.ml_bool(ml.any(ml.find(ml.strcmp(varargin, 'polar')))) or ml.ml_bool(ml.any(ml.find(ml.strcmp(varargin, 'spherical')))))
            if ml.ml_bool(ml.ml_not(ispolar)):
                x = ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.cos(lam))), '@(r,lam,th)r.*sin(th).*cos(lam)')
                y = ml.ml_anon((lambda r, lam, th: ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.sin(lam))), '@(r,lam,th)r.*sin(th).*sin(lam)')
                z = ml.ml_anon((lambda r, lam, th: ml.ml_times(r, ml.cos(th))), '@(r,lam,th)r.*cos(th)')
                op = (lambda op=op, x=x, y=y, z=z: ml.ml_anon((lambda r, lam, th: ml.ml_get(op, ml.ml_get(x, r, lam, th), ml.ml_get(y, r, lam, th), ml.ml_get(z, r, lam, th))), '@(r,lam,th)op(x(r,lam,th),y(r,lam,th),z(r,lam,th))'))()
        for k in ml.ml_iter(ml.ml_colon(1, ml.length(varargin))):
            if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, k), 'eps')):
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'cheb3Prefs'), 'chebfun3eps', ml.ml_cell_get(varargin, ml.ml_add(k, 1)))
                pref = ml.ml_setfield(pref, 'cheb3Prefs', _nested_tmp)
            elif ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, k), ml.ml_cell(('vectorize', 'vectorise'))))):
                isVectorized = ml.true
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, k), 'coeffs')):
                isCoeffs = 1
            elif ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, k), 'double')) and ml.ml_bool(ml.ml_eq(ml.length(ml.ml_cell_get(varargin, k)), 3)))):
                fixedSize = ml.ml_cell_get(varargin, k)
        if ml.ml_bool(isCoeffs):
            cfs = op
            if ml.ml_bool(ml.issparse(cfs)):
                cfs = ml.full(cfs)
            op = ballfun()
            op = ml.ml_setfield(op, 'coeffs', cfs)
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, cfs)
            n = _out_1
            p = _out_2
            CheckReal = ml.ml_sub(ml.ml_get(cfs, ml.ML_COLON, ml.ml_colon(ml.ml_sub(2, ml.mod(n, 2)), ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1)), ml.ml_colon(ml.ml_sub(2, ml.mod(p, 2)), ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), 1))), ml.conj(ml.ml_get(cfs, ml.ML_COLON, ml.ml_colon(ml.ml_end(cfs, 1, 3), ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1), ml.ml_neg(1)), ml.ml_colon(ml.ml_end(cfs, 2, 3), ml.ml_add(ml.floor(ml.ml_mrdivide(p, 2)), 1), ml.ml_neg(1)))))
            bReal = ml.ml_lt(ml.norm(ml.ml_get(CheckReal, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mpower(10, 7), ml.eps))
            if ml.ml_bool(ml.ml_eq(ml.mod(n, 2), 0)):
                CheckReal = ml.ml_get(cfs, ml.ML_COLON, 1, ml.ML_COLON)
                bReal = (ml.ml_bool(bReal) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(CheckReal, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mpower(10, 7), ml.eps))))
            if ml.ml_bool(ml.ml_eq(ml.mod(p, 2), 0)):
                CheckReal = ml.ml_get(cfs, ml.ML_COLON, ml.ML_COLON, 1)
                bReal = (ml.ml_bool(bReal) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(CheckReal, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mpower(10, 7), ml.eps))))
            op = ml.ml_setfield(op, 'isReal', bReal)
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(isVectorized)) and ml.ml_bool(ml.ml_not(ml.isnumeric(op))))) and ml.ml_bool(ml.ml_not(isCoeffs)))):
            _out_0, _out_1 = ml.ml_call_nargout(2, vectorCheck, op)
            isVectorized = _out_0
            op = _out_1
        return ml.ml_return_n(_nargout, op, pref, isVectorized, fixedSize)

def ballfunHappiness(vals: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        grid1 = ml.ml_empty()
        grid2 = ml.ml_empty()
        grid3 = ml.ml_empty()
        cutoffs = ml.ml_empty()
        resolved = ml.ml_empty()
        ldata = ml.ml_empty()
        rdata = ml.ml_empty()
        tdata = ml.ml_empty()
        vscl = ml.max(1, ml.max(ml.abs(ml.ml_get(vals, ml.ML_COLON))))
        cfs = ballfun.vals2coeffs(vals)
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
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, vals)
        grid1 = _out_0
        grid2 = _out_1
        grid3 = _out_2
        if ml.ml_bool(ml.ml_not(resolved_r)):
            grid1 = ml.round(ml.ml_mtimes(1.5, ml.size(vals, 1)))
            grid1 = ml.ml_sub(ml.ml_add(grid1, 1), ml.mod(grid1, 2))
        if ml.ml_bool(ml.ml_not(resolved_l)):
            grid2 = ml.round(ml.ml_mtimes(1.5, ml.size(vals, 2)))
            grid2 = ml.ml_add(grid2, ml.mod(grid2, 2))
        if ml.ml_bool(ml.ml_not(resolved_t)):
            grid3 = ml.round(ml.ml_mtimes(1.5, ml.size(vals, 3)))
            grid3 = ml.max(4, ml.ml_add(grid3, ml.mod(grid3, 2)))
        cutoffs = ml.ml_horzcat(cutoff_r, cutoff_l, cutoff_t)
        resolved = ml.ml_horzcat(resolved_r, resolved_l, resolved_t)
        return ml.ml_return_n(_nargout, grid1, grid2, grid3, cutoffs, resolved)

def vectorCheck(op: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        isVectorized = ml.ml_empty()
        isVectorized = ml.false
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, ml.ml_horzcat(ml.ml_neg(1), 1), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
        xx = _out_0
        yy = _out_1
        zz = _out_2
        try:
            A = ml.feval(op, xx, yy, zz)
        except Exception:
            throwVectorWarning()
            isVectorized = ml.true
            return ml.ml_return_n(_nargout, isVectorized, op)
        A = ml.feval(op, xx, yy, zz)
        if ml.ml_bool(ml.any(ml.isinf(ml.ml_get(A, ml.ML_COLON)))):
            ml.error('CHEBFUN:BALLFUN:constructor:inf', 'Function returned INF when evaluated')
        elif ml.ml_bool(ml.any(ml.isnan(ml.ml_get(A, ml.ML_COLON)))):
            ml.error('CHEBFUN:BALLFUN:constructor:nan', 'Function returned NaN when evaluated')
        if ml.ml_bool(ml.isscalar(A)):
            op = (lambda op=op: ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_get(op, x, y, z), ml.ml_mtimes(0, x)), ml.ml_mtimes(0, y)), ml.ml_mtimes(0, z))), '@(x,y,z)op(x,y,z)+0*x+0*y+0*z'))()
        return ml.ml_return_n(_nargout, isVectorized, op)

def throwVectorWarning() -> Any:
    ml.warning('CHEBFUN:BALLFUN:constructor:vectorize', ml.ml_horzcat('Function did not correctly evaluate on an array.\\n', "Turning on the 'vectorize' flag. Did you intend this?\\n", "Use the 'vectorize' flag in the BALLFUN constructor\\n", 'call to avoid this warning message.'))
    return None

def str2op(op: Any = _UNSET) -> Any:
    vars = ml.symvar(op)
    numVars = ml.numel(vars)
    if ml.ml_bool(ml.ml_eq(numVars, 0)):
        op = (lambda op=op: ml.ml_anon((lambda x, y, z: ml.eval(op)), '@(x,y,z)eval(op)'))()
    elif ml.ml_bool(ml.ml_eq(numVars, 1)):
        op = ml.eval(ml.ml_horzcat('@(', ml.ml_cell_get(vars, 1), ', myVarBeta, myVarGamma)', op))
    elif ml.ml_bool(ml.ml_eq(numVars, 2)):
        op = ml.eval(ml.ml_horzcat('@(', ml.ml_cell_get(vars, 1), ',', ml.ml_cell_get(vars, 2), ', myVarGamma)', op))
    elif ml.ml_bool(ml.ml_eq(numVars, 3)):
        op = ml.eval(ml.ml_horzcat('@(', ml.ml_cell_get(vars, 1), ',', ml.ml_cell_get(vars, 2), ',', ml.ml_cell_get(vars, 3), ')', op))
    else:
        ml.error('CHEBFUN:BALLFUN:constructor:str2op:depvars', 'Too many independent variables in string input.')
    return op
