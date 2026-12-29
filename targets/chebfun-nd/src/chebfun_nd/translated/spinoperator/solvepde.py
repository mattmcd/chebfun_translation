"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinoperator/solvepde.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
expinteg = LazySymbol('chebfun_nd.translated.expinteg._class', 'expinteg')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')
imex = LazySymbol('chebfun_nd.translated.imex._class', 'imex')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def solvepde(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        uOut = ml.ml_empty()
        tOut = ml.ml_empty()
        computingTime = ml.ml_empty()
        NcInit = ml.ml_empty()
        cInit = ml.ml_empty()
        cNew = ml.ml_empty()
        pref = ml.ml_empty()
        temp = ml.ml_empty()
        vOut = ml.ml_empty()
        vWater = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 3)):
            S = ml.ml_cell_get(varargin, 1)
            N = ml.ml_cell_get(varargin, 2)
            dt = ml.ml_cell_get(varargin, 3)
            pref = ml.ml_dispatch('getPreference', S)
        elif ml.ml_bool(ml.ml_eq(_nargin, 4)):
            S = ml.ml_cell_get(varargin, 1)
            N = ml.ml_cell_get(varargin, 2)
            dt = ml.ml_cell_get(varargin, 3)
            pref = ml.ml_cell_get(varargin, 4)
        dim = ml.ml_dispatch('getDimension', S)
        tspan = ml.ml_getfield(S, 'tspan')
        u0 = ml.ml_getfield(S, 'init')
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.isa(u0, 'chebfun'), 1)) or ml.ml_bool(ml.ml_eq(ml.isa(u0, 'chebfun2'), 1)))) or ml.ml_bool(ml.ml_eq(ml.isa(u0, 'chebfun3'), 1)))) or ml.ml_bool(ml.ml_eq(ml.isa(u0, 'spherefun'), 1)))):
            u0 = chebmatrix(u0)
        elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.isa(u0, 'chebfun2v'), 1)) or ml.ml_bool(ml.ml_eq(ml.isa(u0, 'chebfun3v'), 1)))) or ml.ml_bool(ml.ml_eq(ml.isa(u0, 'spherefunv'), 1)))):
            temp = chebmatrix(ml.ml_get(u0, 1))
            for k in ml.ml_iter(ml.ml_colon(2, ml.size(u0, 1))):
                temp = ml.ml_set_cow(temp, ml.ml_get(u0, k), k, 1)
            u0 = temp
        nVars = ml.ml_getfield(S, 'numVars')
        dom = ml.ml_getfield(ml.ml_cell_get(u0, 1), 'domain')
        tf = ml.ml_get(tspan, ml.ml_end(tspan, 0, 1))
        if ml.ml_bool(ml.ml_eq(ml.isempty(S), 0)):
            if ml.ml_bool(ml.ml_eq(ml.isequal(ml.ml_getfield(S, 'domain'), dom), 0)):
                ml.error('SPINOPERATOR:solvepde', ml.ml_horzcat('The initial condition and the ', 'operator do not live on the same domain.'))
        dealias = ml.ml_getfield(pref, 'dealias')
        iterplot = ml.ml_getfield(pref, 'iterplot')
        plotStyle = ml.ml_getfield(pref, 'plot')
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'discretize', S, N)
        L = _out_0
        Nc = _out_1
        Nv = ml.ml_getfield(S, 'nonlinearPartVals')
        if ml.ml_bool(ml.ml_eq(ml.ml_dispatch('isDiag', S), 0)):
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.isreal(L), 1)) and ml.ml_bool(ml.ml_eq(ml.isempty(ml.ml_getfield(pref, 'scheme')), 1)))):
                pref = ml.ml_setfield(pref, 'scheme', 'imexbdf4')
            elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.isreal(L), 0)) and ml.ml_bool(ml.ml_eq(ml.isempty(ml.ml_getfield(pref, 'scheme')), 1)))):
                pref = ml.ml_setfield(pref, 'scheme', 'lirk4')
        schemeName = ml.ml_getfield(pref, 'scheme')
        K = ml.ml_empty()
        try:
            K = expinteg(schemeName)
        except Exception:
            pass
        try:
            K = imex(schemeName)
        except Exception:
            pass
        if ml.ml_bool(ml.ml_eq(ml.isempty(K), 1)):
            ml.error(ml.ml_horzcat('Unrecognized time-stepping scheme. See HELP/EXPINTEG and ', 'HELP/IMEX for a list of available schemes.'))
        q = ml.ml_getfield(K, 'steps')
        if ml.ml_bool(ml.ml_eq(ml.ml_dispatch('isDiag', S), 1)):
            if ml.ml_bool(ml.ml_ne(ml.isa(K, 'expinteg'), 1)):
                ml.error(ml.ml_horzcat('Use exponential integrators with SPIN/SPIN2/SPIN3. ', 'See HELP/EXPINTEG.'))
        else:
            if ml.ml_bool(ml.ml_ne(ml.isa(K, 'imex'), 1)):
                ml.error('Use IMEX schemes with SPINSPHERE. See HELP/IMEX.')
        if ml.ml_bool(ml.ml_eq(ml.isa(K, 'expinteg'), 1)):
            M = ml.ml_getfield(pref, 'M')
        else:
            M = ml.ml_empty()
        compGrid = ml.ml_dispatch('getGrid', S, N, dom)
        v2c = ml.ml_dispatch('getVals2CoeffsTransform', S)
        c2v = ml.ml_dispatch('getCoeffs2ValsTransform', S)
        if ml.ml_bool(ml.ml_eq(ml.ml_dispatch('isDiag', S), 1)):
            vInit = ml.ml_empty()
            for k in ml.ml_iter(ml.ml_colon(1, nVars)):
                if ml.ml_bool(ml.ml_eq(dim, 1)):
                    xx = ml.ml_cell_get(compGrid, 1)
                    vInit = ml.ml_vertcat(vInit, ml.feval(ml.ml_cell_get(u0, k), xx))
                elif ml.ml_bool(ml.ml_eq(dim, 2)):
                    xx = ml.ml_cell_get(compGrid, 1)
                    yy = ml.ml_cell_get(compGrid, 2)
                    vInit = ml.ml_vertcat(vInit, ml.feval(ml.ml_cell_get(u0, k), xx, yy))
                elif ml.ml_bool(ml.ml_eq(dim, 3)):
                    xx = ml.ml_cell_get(compGrid, 1)
                    yy = ml.ml_cell_get(compGrid, 2)
                    zz = ml.ml_cell_get(compGrid, 3)
                    vInit = ml.ml_vertcat(vInit, ml.feval(ml.ml_cell_get(u0, k), xx, yy, zz))
            cInit = ml.ml_cell_set(cInit, ml.ml_empty(), 1)
            for k in ml.ml_iter(ml.ml_colon(1, nVars)):
                idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), N), 1)
                cInit = ml.ml_cell_set(cInit, ml.ml_vertcat(ml.ml_cell_get(cInit, 1), ml.ml_get(v2c, ml.ml_get(vInit, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON))), 1)
            vals = ml.ml_get(Nv, vInit)
            coeffs = ml.ml_get(v2c, ml.ml_get(vals, ml.ml_colon(1, N), ml.ML_COLON, ml.ML_COLON))
            for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(nVars, 1))):
                idx = ml.ml_add(ml.ml_mtimes(k, N), 1)
                coeffs = ml.ml_vertcat(coeffs, ml.ml_get(v2c, ml.ml_get(vals, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON)))
            coeffs = ml.ml_times(Nc, coeffs)
            NcInit = ml.ml_cell_set(NcInit, coeffs, 1)
        else:
            cInit = ml.ml_cell_set(cInit, ml.reshape(ml.ml_dispatch('coeffs2', ml.ml_cell_get(u0, 1), N, N), ml.ml_mtimes(N, N), 1), 1)
            for k in ml.ml_iter(ml.ml_colon(2, nVars)):
                cInit = ml.ml_cell_set(cInit, ml.ml_vertcat(ml.ml_cell_get(cInit, 1), ml.reshape(ml.ml_dispatch('coeffs2', ml.ml_cell_get(u0, k), N, N), ml.ml_mtimes(N, N), 1)), 1)
            vInit = ml.ml_get(c2v, ml.ml_get(ml.ml_cell_get(cInit, 1), ml.ml_colon(1, ml.ml_mpower(N, 2))))
            for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(nVars, 1))):
                idx = ml.ml_add(ml.ml_mtimes(k, ml.ml_mpower(N, 2)), 1)
                vInit = ml.ml_vertcat(vInit, ml.ml_get(c2v, ml.ml_get(ml.ml_cell_get(cInit, 1), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, ml.ml_mpower(N, 2)), 1)))))
            vals = ml.ml_get(Nv, vInit)
            coeffs = ml.ml_get(v2c, ml.ml_get(vals, ml.ml_colon(1, N), ml.ML_COLON))
            for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(nVars, 1))):
                idx = ml.ml_add(ml.ml_mtimes(k, N), 1)
                coeffs = ml.ml_vertcat(coeffs, ml.ml_get(v2c, ml.ml_get(vals, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON)))
            coeffs = ml.ml_mtimes(Nc, coeffs)
            NcInit = ml.ml_cell_set(NcInit, coeffs, 1)
        if ml.ml_bool(ml.ml_gt(q, 1)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'startMultistep', K, dt, L, Nc, Nv, pref, S, cInit, NcInit)
            cInit = _out_0
            NcInit = _out_1
        schemeCoeffs = ml.ml_dispatch('computeCoeffs', K, dt, L, M, S)
        ind = ml.ml_dispatch('getDealiasingIndexes', S, N, nVars)
        vOut = ml.ml_cell_set(vOut, vInit, 1)
        tOut = ml.ml_set_cow(tOut, 0, 1)
        if ml.ml_bool(ml.ml_eq(ml.strcmpi(plotStyle, 'waterfall'), 1)):
            vWater = ml.ml_cell_set(vWater, vInit, 1)
            twater = 0
        if ml.ml_bool(ml.ml_eq(ml.strcmpi(plotStyle, 'movie'), 1)):
            if ml.ml_bool(ml.ml_gt(ml.ml_getfield(pref, 'Nplot'), N)):
                plotGrid = ml.ml_dispatch('getGrid', S, ml.ml_getfield(pref, 'Nplot'), dom)
            else:
                plotGrid = compGrid
            compGrid = ml.ml_dispatch('reshapeGrid', S, compGrid)
            plotGrid = ml.ml_dispatch('reshapeGrid', S, plotGrid)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'initializeMovie', S, dt, pref, vInit, compGrid, plotGrid)
            p = _out_0
            opts = _out_1
        ml.tic()
        iter = 0
        valuesUpdated = 0
        t = ml.ml_mtimes(ml.ml_sub(q, 1), dt)
        pos = 2
        cOld = cInit
        NcOld = NcInit
        while ml.ml_bool(ml.ml_lt(t, tf)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'oneStep', K, dt, schemeCoeffs, Nc, Nv, nVars, S, cOld, NcOld)
            cNew = _out_0
            NcNew = _out_1
            if ml.ml_bool(ml.any(ml.isnan(ml.ml_cell_get(cNew, 1)))):
                ml.error('The solution blew up. Try a smaller time-step.')
            iter = ml.ml_add(iter, 1)
            t = ml.ml_mtimes(ml.ml_sub(ml.ml_add(iter, q), 1), dt)
            cOld = cNew
            NcOld = NcNew
            if ml.ml_bool(ml.ml_eq(ml.strcmpi(dealias, 'on'), 1)):
                _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(cNew, 1), 0, ind)
                cNew = ml.ml_cell_set(cNew, _nested_tmp, 1)
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.strcmpi(plotStyle, 'movie'), 1)) and ml.ml_bool(ml.ml_eq(ml.mod(iter, iterplot), 0)))):
                v = ml.ml_empty()
                for k in ml.ml_iter(ml.ml_colon(1, nVars)):
                    if ml.ml_bool(ml.ml_eq(ml.ml_dispatch('isDiag', S), 1)):
                        idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), N), 1)
                        temp = ml.ml_get(c2v, ml.ml_get(ml.ml_cell_get(cNew, 1), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON))
                    else:
                        idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), ml.ml_mpower(N, 2)), 1)
                        temp = ml.ml_get(c2v, ml.ml_get(ml.ml_cell_get(cNew, 1), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, ml.ml_mpower(N, 2)), 1))))
                    if ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.imag(ml.ml_get(temp, ml.ML_COLON)))), ml.ml_mtimes(ml.max(ml.abs(ml.ml_get(temp, ml.ML_COLON))), 1e-10))):
                        temp = ml.real(temp)
                    v = ml.ml_vertcat(v, temp)
                    valuesUpdated = 1
                if ml.ml_bool(ml.ml_eq(ml.isa(S, 'spinop'), 1)):
                    isLimGiven = ml.ml_not(ml.isempty(ml.ml_getfield(pref, 'Ylim')))
                else:
                    isLimGiven = ml.ml_not(ml.isempty(ml.ml_getfield(pref, 'Clim')))
                if ml.ml_bool(ml.ml_eq(isLimGiven, 1)):
                    ml.ml_dispatch('updateMovie', S, dt, p, opts, t, v, compGrid, plotGrid)
                else:
                    opts = ml.ml_dispatch('updateMovie', S, dt, p, opts, t, v, compGrid, plotGrid)
            elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.strcmpi(plotStyle, 'waterfall'), 1)) and ml.ml_bool(ml.ml_eq(ml.mod(iter, iterplot), 0)))):
                v = ml.ml_empty()
                for k in ml.ml_iter(ml.ml_colon(1, nVars)):
                    idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), N), 1)
                    temp = ml.ml_get(c2v, ml.ml_get(ml.ml_cell_get(cNew, 1), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1))))
                    if ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.imag(ml.ml_get(temp, ml.ML_COLON)))), ml.ml_mtimes(ml.max(ml.abs(ml.ml_get(temp, ml.ML_COLON))), 1e-10))):
                        temp = ml.real(temp)
                    v = ml.ml_vertcat(v, temp)
                valuesUpdated = 1
                vWater = ml.ml_cell_set(vWater, v, ml.ml_add(ml.ml_mrdivide(iter, iterplot), 1))
                twater = ml.ml_horzcat(twater, t)
            if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(t, ml.ml_get(tspan, pos))), 1e-10)):
                if ml.ml_bool(ml.ml_eq(valuesUpdated, 0)):
                    v = ml.ml_empty()
                    for k in ml.ml_iter(ml.ml_colon(1, nVars)):
                        if ml.ml_bool(ml.ml_eq(ml.ml_dispatch('isDiag', S), 1)):
                            idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), N), 1)
                            temp = ml.ml_get(c2v, ml.ml_get(ml.ml_cell_get(cNew, 1), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON))
                        else:
                            idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), ml.ml_mpower(N, 2)), 1)
                            temp = ml.ml_get(c2v, ml.ml_get(ml.ml_cell_get(cNew, 1), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, ml.ml_mpower(N, 2)), 1))))
                        if ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.imag(ml.ml_get(temp, ml.ML_COLON)))), ml.ml_mtimes(ml.max(ml.abs(ml.ml_get(temp, ml.ML_COLON))), 1e-10))):
                            temp = ml.real(temp)
                        v = ml.ml_vertcat(v, temp)
                vOut = ml.ml_cell_set(vOut, v, pos)
                tOut = ml.ml_set_cow(tOut, t, pos)
                pos = ml.ml_add(pos, 1)
                if ml.ml_bool(ml.ml_gt(pos, ml.length(tspan))):
                    break
        computingTime = ml.toc()
        if ml.ml_bool(ml.ml_eq(ml.strcmpi(plotStyle, 'movie'), 1)):
            ml.ml_dispatch('updateMovie', S, dt, p, opts, t, v, compGrid, plotGrid)
        if ml.ml_bool(ml.ml_eq(ml.strcmpi(plotStyle, 'waterfall'), 1)):
            # command: clf reset
            for k in ml.ml_iter(ml.ml_colon(1, nVars)):
                uwater = ml.ml_empty()
                for l in ml.ml_iter(ml.ml_colon(1, ml.size(vWater, 2))):
                    N = ml.ml_mrdivide(ml.length(ml.ml_cell_get(vWater, l)), nVars)
                    idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), N), 1)
                    uwater = ml.ml_horzcat(uwater, chebfun(ml.real(ml.ml_get(ml.ml_cell_get(vWater, l), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)))), dom, 'trig'))
                ml.subplot(1, nVars, k)
                ml.ml_dispatch('waterfall', uwater, twater)
                ml.axis(ml.ml_horzcat(ml.ml_get(dom, 1), ml.ml_get(dom, ml.ml_end(dom, 0, 1)), 0, tf))
                ml.set(gca, 'FontSize', 12)
                # command: box on
                ml.xlabel('x')
                ml.ylabel('t')
                if ml.ml_bool(ml.ml_eq(nVars, 1)):
                    ml.zlabel('u(t,x)')
                else:
                    ml.zlabel(ml.ml_horzcat('u_', ml.num2str(k), '(t,x)'))
                ml.view(ml.ml_horzcat(10, 70))
        fun = ml.ml_dispatch('getChebfunType', S)
        if ml.ml_bool(ml.ml_eq(dim, 3)):
            for l in ml.ml_iter(ml.ml_colon(1, ml.size(vOut, 2))):
                for k in ml.ml_iter(ml.ml_colon(1, nVars)):
                    idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), N), 1)
                    vals = ml.ml_get(ml.ml_cell_get(vOut, l), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON)
                    _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(vOut, l), ml.permute(vals, ml.ml_horzcat(2, 1, 3)), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON)
                    vOut = ml.ml_cell_set(vOut, _nested_tmp, l)
        vOut = ml.ml_dispatch('reshapeData', S, vOut, nVars)
        if ml.ml_bool(ml.ml_eq(ml.length(tspan), 2)):
            if ml.ml_bool(ml.ml_eq(nVars, 1)):
                uOut = ml.ml_get(fun, ml.ml_cell_get(vOut, ml.ml_end(vOut, 0, 1)), dom, 'trig')
            else:
                N = ml.ml_mrdivide(ml.size(ml.ml_cell_get(vOut, 1), 1), nVars)
                uOut = chebmatrix(ml.ml_get(fun, ml.ml_get(ml.ml_cell_get(vOut, ml.ml_end(vOut, 0, 1)), ml.ml_colon(1, N), ml.ML_COLON, ml.ML_COLON), dom, 'trig'))
                for k in ml.ml_iter(ml.ml_colon(2, nVars)):
                    idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), N), 1)
                    uOut = ml.ml_set_cow(uOut, ml.ml_get(fun, ml.ml_get(ml.ml_cell_get(vOut, ml.ml_end(vOut, 0, 1)), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON), dom, 'trig'), k, 1)
        else:
            N = ml.ml_mrdivide(ml.size(ml.ml_cell_get(vOut, 1), 1), nVars)
            uOut = chebmatrix(ml.ml_get(fun, ml.ml_get(ml.ml_cell_get(vOut, 1), ml.ml_colon(1, N), ml.ML_COLON, ml.ML_COLON), dom, 'trig'))
            for k in ml.ml_iter(ml.ml_colon(2, nVars)):
                idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), N), 1)
                uOut = ml.ml_set_cow(uOut, ml.ml_get(fun, ml.ml_get(ml.ml_cell_get(vOut, 1), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON), dom, 'trig'), k, 1)
            for l in ml.ml_iter(ml.ml_colon(2, ml.size(vOut, 2))):
                for k in ml.ml_iter(ml.ml_colon(1, nVars)):
                    idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), N), 1)
                    uOut = ml.ml_set_cow(uOut, ml.ml_get(fun, ml.ml_get(ml.ml_cell_get(vOut, l), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON), dom, 'trig'), k, l)
        if ml.ml_bool(ml.ml_gt(_nargout, 2)):
            if ml.ml_bool(ml.ml_eq(ml.length(tspan), 2)):
                tOut = ml.ml_get(tOut, 2)
        return ml.ml_return_n(_nargout, uOut, tOut, computingTime)
