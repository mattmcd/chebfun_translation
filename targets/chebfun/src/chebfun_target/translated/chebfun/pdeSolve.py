"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/pdeSolve.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
barymat = LazySymbol('chebfun_target.translated.barymat', 'barymat')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
pdeset = LazySymbol('chebfun_target.translated.pdeset', 'pdeset')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def pdeSolve(pdeFun: Any = _UNSET, tIn: Any = _UNSET, u0: Any = _UNSET, bc: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if tIn is not _UNSET:
            tIn = ml.ml_copy(tIn)
        if u0 is not _UNSET:
            u0 = ml.ml_copy(u0)
        if bc is not _UNSET:
            bc = ml.ml_copy(bc)
        varargout = ml.ml_cell()
        opt = ml.ml_empty()
        pref = ml.ml_empty()
        tOut = ml.ml_empty()
        tSpan = ml.ml_empty()
        uOut = ml.ml_empty()
        def nonAdaptiveEvent(t: Any = _UNSET, U: Any = _UNSET, flag: Any = _UNSET) -> Any:
            nonlocal COUNTER, tCurrent, uCurrent, uOut
            status = ml.ml_empty()
            status = ml.false
            if ml.ml_bool(ml.ml_not(ml.isempty(flag))):
                return status
            for kk in ml.ml_iter(ml.ml_colon(1, ml.numel(t))):
                if ml.ml_bool(ml.ml_not(ml.any(ml.ml_lt(ml.abs(ml.ml_sub(tSpan, ml.ml_get(t, kk))), 1e-6)))):
                    continue
                Uk = ml.reshape(ml.ml_get(U, ml.ML_COLON, kk), n, SYSSIZE)
                uCurrent = chebfun(Uk, DOMAIN, 'tech', techHandle)
                tCurrent = ml.ml_get(t, kk)
                COUNTER = ml.ml_add(COUNTER, 1)
                uOut = ml.ml_cell_set(uOut, uCurrent, COUNTER)
                if ml.ml_bool(doPlot):
                    plotFun(uCurrent, ml.ml_get(t, kk))
            if ml.ml_bool(guiFlag):
                status = guiEvent(status)
            return status

        def adaptiveEvent(t: Any = _UNSET, U: Any = _UNSET, flag: Any = _UNSET) -> Any:
            nonlocal COUNTER, currentLength, tCurrent, tOut, uCurrent, uOut
            status = ml.ml_empty()
            status = ml.false
            if ml.ml_bool(ml.ml_not(ml.isempty(flag))):
                return status
            for kk in ml.ml_iter(ml.ml_colon(1, ml.numel(t))):
                Uk = ml.reshape(ml.ml_get(U, ml.ML_COLON, kk), currentLength, SYSSIZE)
                c = ml.ml_transpose(ml.ml_add(1, ml.sin(ml.ml_colon(1, SYSSIZE))))
                Uk2 = ml.ml_mrdivide(ml.ml_mtimes(Uk, c), ml.sum(c))
                uk2 = tech.make(Uk2, pref)
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', uk2, Uk2, ml.ml_empty(), ml.ml_empty(), pref)
                ishappy = _out_0
                cutoff = _out_1
                if ml.ml_bool(ishappy):
                    if ml.ml_bool(ml.ml_not(ml.any(ml.ml_lt(ml.abs(ml.ml_sub(tSpan, ml.ml_get(t, kk))), 1e-6)))):
                        continue
                    tCurrent = ml.ml_get(t, kk)
                    uCurrent = chebfun(Uk, DOMAIN, 'tech', techHandle)
                    uCurrent = ml.ml_dispatch('simplify', uCurrent)
                    COUNTER = ml.ml_add(COUNTER, 1)
                    uOut = ml.ml_cell_set(uOut, uCurrent, COUNTER)
                    tOut = ml.ml_set_cow(tOut, tCurrent, COUNTER)
                    if ml.ml_bool(doPlot):
                        plotFun(uCurrent, tCurrent)
                else:
                    currentLength = ml.ml_sub(ml.ml_mtimes(2, currentLength), 1)
                    status = ml.true
                    break
                if ml.ml_bool(guiFlag):
                    status = guiEvent(status)
            return status

        def guiEvent(status: Any = _UNSET) -> Any:
            nonlocal DONE, tt, uOut
            if ml.ml_bool(ml.strcmp(ml.get(solveButton, 'String'), 'Solve')):
                tt = ml.ml_get(tt, ml.ml_le(tt, tCurrent))
                uOut = ml.ml_set_cow(uOut, ml.ml_empty(), ml.ml_colon(ml.ml_add(COUNTER, 1), ml.ml_end(uOut, 0, 1)))
                status = ml.true
                DONE = ml.true
            elif ml.ml_bool(ml.strcmp(ml.get(clearButton, 'String'), 'Continue')):
                axes(axesNorm)
                uuTmp = prepare4output(ml.ml_get(uOut, ml.ml_colon(1, COUNTER)))
                if ml.ml_bool(ml.ml_eq(SYSSIZE, 1)):
                    ml.ml_dispatch('waterfall', uuTmp, ml.ml_get(tt, ml.ml_le(tt, tCurrent)), 'linewidth', 2)
                else:
                    cols = ml.get(0, 'DefaultAxesColorOrder')
                    ml.ml_dispatch('waterfall', uuTmp, ml.ml_get(tt, ml.ml_le(tt, tCurrent)), 'linewidth', 2, 'EdgeColors', cols)
                ml.xlabel(xLabel)
                ml.ylabel(tlabel)
                ml.zlabel(varNames)
                if ml.ml_bool(gridOn):
                    # command: grid on
                    pass
                ml.view(ml.ml_horzcat(322.5, 30))
                # command: box off
                axes(axesSol)
                waitfor(clearButton, 'String')
                status = guiEvent(status)
                ml.set(axesNorm, 'fontsize', fontsize)
            return status

        def plotFun(U: Any = _UNSET, t: Any = _UNSET) -> Any:
            nonlocal hLines
            _nargin = len([_a for _a in (U, t) if _a is not _UNSET])
            Udata = ml.ml_dispatch('plotData', U)
            UdataX = ml.ml_getfield(Udata, 'xLine')
            UdataY = ml.ml_getfield(Udata, 'yLine')
            if ml.ml_bool(ml.ml_not(doHold)):
                for hCounter in ml.ml_iter(ml.ml_colon(1, ml.length(hLines))):
                    ml.set(ml.ml_get(hLines, hCounter), 'XData', UdataX)
                    ml.set(ml.ml_get(hLines, hCounter), 'YData', ml.ml_ctranspose(ml.ml_get(UdataY, ml.ML_COLON, hCounter)))
            else:
                if ml.ml_bool(newMatlabVersion):
                    ml.set(axesSol, 'ColorOrderIndex', 1)
                hLines = ml.plot(axesSol, UdataX, UdataY, *ml.ml_cell_expand(plotOpts))
            if ml.ml_bool(guiFlag):
                ml.set(panelSol, 'Title', ml.sprintf('%s = %.3f', tlabel, t))
            elif ml.ml_bool(ml.ml_gt(_nargin, 1)):
                ml.title(ml.sprintf('%s = %.3f', tlabel, t))
            ml.drawnow()
            return None

        def neumannLeft(n: Any = _UNSET) -> Any:
            D = ml.ml_empty()
            x = ml.ml_neg(ml.cos(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, ml.ml_colon(1, ml.ml_sub(n, 2))), ml.ml_sub(n, 1))))
            D = ml.ml_horzcat(0, ml.ml_rdivide(2, ml.ml_add(1, x)), 0.5)
            D = ml.ml_set_cow(D, ml.ml_neg(ml.ml_get(D, ml.ml_colon(1, ml.ml_end(D, 0, 1), 2))), ml.ml_colon(1, ml.ml_end(D, 0, 1), 2))
            D = ml.ml_set_cow(D, ml.ml_neg(ml.sum(D)), 1)
            return D

        def neumannRight(n: Any = _UNSET) -> Any:
            D = ml.ml_empty()
            x = ml.ml_neg(ml.cos(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, ml.ml_colon(1, ml.ml_sub(n, 2))), ml.ml_sub(n, 1))))
            D = ml.ml_horzcat(ml.ml_neg(0.5), ml.ml_rdivide(2, ml.ml_sub(x, 1)), 0)
            D = ml.ml_set_cow(D, ml.ml_neg(ml.ml_get(D, ml.ml_colon(ml.ml_end(D, 0, 1), 1, ml.ml_neg(2)))), ml.ml_colon(ml.ml_end(D, 0, 1), 1, ml.ml_neg(2)))
            D = ml.ml_set_cow(D, ml.ml_neg(ml.sum(D)), ml.ml_end(D, 0, 1))
            return D

        def prepare4output(uIn: Any = _UNSET) -> Any:
            uOut = ml.ml_empty()
            blocks = ml.ml_empty()
            if ml.ml_bool(ml.ml_eq(SYSSIZE, 1)):
                uOut = ml.ml_horzcat(*ml.ml_cell_expand(uIn))
            else:
                blocks = ml.cell(SYSSIZE, ml.numel(uIn))
                for kk in ml.ml_iter(ml.ml_colon(1, SYSSIZE)):
                    blocks = ml.ml_set_cow(blocks, ml.cellfun((lambda kk=kk: (lambda u: ml.ml_dispatch('extractColumns', u, kk)))(), uIn, 'UniformOutput', ml.false), kk, ml.ML_COLON)
                uOut = chebmatrix(blocks)
            return uOut

        def solvePDE(tSpan: Any = _UNSET) -> Any:
            nonlocal B, M, P, n, opt, throwBCwarning
            xk = ml.ml_empty()
            def odeFun(t: Any = _UNSET, U: Any = _UNSET) -> Any:
                nonlocal q
                F = ml.ml_empty()
                U = ml.reshape(U, n, SYSSIZE)
                myU = ml.ml_get(mydouble, U, DOMAIN)
                F = ml.double(ml.ml_get(pdeFun, t, x, myU))
                F = ml.ml_get(F, ml.ML_COLON)
                if ml.ml_bool(ISPERIODIC):
                    return F
                F = ml.ml_mtimes(P, F)
                if ml.ml_bool(ml.ml_gt(numLinBCs, 0)):
                    for l in ml.ml_iter(ml.ml_colon(1, numLinBCs)):
                        if ml.ml_bool(ml.isa(ml.ml_cell_get(BCRHS, l), 'function_handle')):
                            q = ml.ml_set_cow(q, ml.feval(ml.ml_cell_get(BCRHS, l), t), l, 1)
                        else:
                            q = ml.ml_set_cow(q, ml.ml_cell_get(BCRHS, l), l, 1)
                    indx = ml.ml_colon(1, numLinBCs)
                    F = ml.ml_set_cow(F, ml.ml_sub(ml.ml_mtimes(B, ml.ml_get(U, ml.ML_COLON)), ml.ml_get(q, indx)), indx)
                else:
                    indx = 0
                if ml.ml_bool(ml.ml_gt(numLBCs, 0)):
                    indx = ml.ml_add(ml.ml_get(indx, ml.ml_end(indx, 0, 1)), ml.ml_colon(1, numLBCs))
                    fTmp = ml.double(ml.ml_get(opLBC, t, x, myU))
                    F = ml.ml_set_cow(F, ml.ml_get(fTmp, 1, ml.ML_COLON), indx)
                if ml.ml_bool(ml.ml_gt(numMBCs, 0)):
                    indx = ml.ml_add(ml.ml_get(indx, ml.ml_end(indx, 0, 1)), ml.ml_colon(1, numMBCs))
                    F = ml.ml_set_cow(F, ml.double(ml.ml_get(opMBC, t, x, myU)), indx)
                if ml.ml_bool(ml.ml_gt(numRBCs, 0)):
                    indx = ml.ml_add(ml.ml_get(indx, ml.ml_end(indx, 0, 1)), ml.ml_colon(1, numRBCs))
                    fTmp = ml.double(ml.ml_get(opRBC, t, x, myU))
                    F = ml.ml_set_cow(F, ml.ml_get(fTmp, ml.ml_end(fTmp, 0, 2), ml.ML_COLON), indx)
                indx = ml.ml_colon(1, numBCs)
                F = ml.ml_set_cow(F, ml.ml_sub(ml.ml_get(F, indx), BCVALOFFSET), indx)
                return F

            x = ml.ml_get(points, currentLength, DOMAIN)
            U0 = ml.feval(uCurrent, x)
            if ml.ml_bool(ISPERIODIC):
                n = currentLength
            elif ml.ml_bool((ml.ml_bool(ml.isempty(n)) or ml.ml_bool(ml.ml_ne(n, currentLength)))):
                n = currentLength
                if ml.ml_bool(ml.ml_gt(numLinBCs, 0)):
                    bcop = ml.ml_vertcat(ml.ml_getfield(ml.ml_getfield(bc, 'left'), 'op'), ml.ml_getfield(ml.ml_getfield(bc, 'middle'), 'op'), ml.ml_getfield(ml.ml_getfield(bc, 'right'), 'op'))
                    B = ml.cell2mat(ml.cellfun((lambda n=n: (lambda f: ml.feval(f, n)))(), bcop, 'UniformOutput', ml.false))
                Z = ml.zeros(numBCs, ml.ml_mtimes(SYSSIZE, n))
                q = ml.zeros(numBCs, 1)
                P = ml.cell(1, SYSSIZE)
                M = ml.cell(1, SYSSIZE)
                for kk in ml.ml_iter(ml.ml_colon(1, SYSSIZE)):
                    xk = chebpts(ml.ml_add(ml.ml_sub(n, ml.ml_get(DIFFORDER, kk)), 2), DOMAIN, 2)
                    xk = ml.ml_set_cow(xk, ml.ml_empty(), ml.ml_horzcat(1, ml.ml_end(xk, 0, 1)))
                    P = ml.ml_cell_set(P, barymat(xk, x), kk)
                    M = ml.ml_cell_set(M, ml.ml_mtimes(ml.ml_get(pdeFlag, kk), ml.ml_cell_get(P, kk)), kk)
                P = ml.ml_vertcat(Z, ml.blkdiag(*ml.ml_cell_expand(P)))
                M = ml.ml_vertcat(Z, ml.blkdiag(*ml.ml_cell_expand(M)))
                if ml.ml_bool(userMassSet):
                    M = ml.ml_mtimes(ml.feval(userMass, n), M)
                opt = ml.odeset(opt, 'Mass', M, 'MassSingular', 'yes', 'MStateDependence', 'none')
            if ml.ml_bool(ml.ml_not(ISPERIODIC)):
                BCVALOFFSET = 0
                F = odeFun(ml.ml_get(tSpan, 1), ml.ml_get(U0, ml.ML_COLON))
                BCrows = ml.ml_colon(1, numBCs)
                if ml.ml_bool((ml.ml_bool((ml.ml_bool(throwBCwarning) and ml.ml_bool(ml.ml_gt(ml.length(uOut), 1)))) and ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_get(F, BCrows)), ml.ml_mtimes(0.05, ml.norm(F)))))):
                    ml.warning('CHEBFUN:CHEBFUN:pde15s:BadIC', 'Initial state may not satisfy the boundary conditions.')
                    throwBCwarning = ml.false
                if ml.ml_bool(adjustBCs):
                    BCVALOFFSET = ml.ml_sub(ml.ml_get(F, BCrows), q)
            try:
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_get, ODESOLVER, odeFun, tSpan, U0, opt)
            except Exception as _raw_exc:
                ME = ml.ml_wrap_exception(_raw_exc)
                if ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'MATLAB:odearguments:SizeIC')):
                    ml.error('CHEBFUN:CHEBFUN:pde15s:dims', 'Dimension mismatch. Check boundary conditions.')
                else:
                    ml.rethrow(ME)
            return None

        global DIFFORDER, SYSSIZE
        DIFFORDER = 0
        SYSSIZE = 0
        tol = 1e-6
        doPlot = ml.ml_eq(_nargout, 0)
        doHold = ml.false
        plotOpts = ml.ml_cell(('-',))
        adjustBCs = ml.true
        throwBCwarning = ml.true
        timeChunks = 51
        if ml.ml_bool(ml.ml_eq(ml.numel(varargin), 2)):
            opt = ml.ml_cell_get(varargin, 1)
            opt = ml.ml_setfield(opt, 'N', ml.ml_cell_get(varargin, 2))
        elif ml.ml_bool(ml.ml_eq(ml.numel(varargin), 1)):
            if ml.ml_bool(ml.isstruct(ml.ml_cell_get(varargin, 1))):
                opt = ml.ml_cell_get(varargin, 1)
            else:
                opt = pdeset()
                opt = ml.ml_setfield(opt, 'N', ml.ml_cell_get(varargin, 1))
        else:
            opt = pdeset()
        optN = ml.ml_getfield(opt, 'N')
        if ml.ml_bool(ml.isempty(optN)):
            optN = ml.NaN
        DOMAIN = domain(u0, 'ends')
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isfield(opt, 'AdjustBCs')) and ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(opt, 'AdjustBCs')))))) and ml.ml_bool(ml.ml_not(ml.ml_getfield(opt, 'AdjustBCs'))))):
            throwBCwarning = ml.false
            adjustBCs = ml.false
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(opt, 'Eps')))):
            tol = ml.ml_getfield(opt, 'Eps')
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(opt, 'Plot')))):
            doPlot = ml.strcmpi(ml.ml_getfield(opt, 'Plot'), 'on')
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(opt, 'HoldPlot')))):
            doHold = (ml.ml_bool(ml.strcmpi(ml.ml_getfield(opt, 'HoldPlot'), 'on')) or ml.ml_bool(ml.strcmp(ml.ml_getfield(opt, 'HoldPlot'), '1')))
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(opt, 'PlotStyle')))):
            plotOpts = ml.ml_getfield(opt, 'PlotStyle')
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(opt, 'ODESolver')))):
            ODESOLVER = ml.ml_getfield(opt, 'ODESolver')
        else:
            ODESOLVER = ml.ode15s
        if ml.ml_bool(ml.ml_eq(ml.length(tIn), 2)):
            tt = ml.linspace(ml.ml_get(tIn, 1), ml.ml_get(tIn, 2), timeChunks)
        else:
            tt = tIn
        userMassSet = ml.false
        ISPERIODIC = ml.false
        DONE = ml.false
        COUNTER = 1
        SYSSIZE = ml.min(ml.size(u0))
        _out_0, _out_1 = ml.ml_call_nargout(2, parseFun, pdeFun)
        pdeFun = _out_0
        varNamesParsed = _out_1
        if ml.ml_bool(ml.isfield(opt, 'difforder')):
            DIFFORDER = ml.ml_getfield(opt, 'difforder')
        else:
            getDIFFORDER(pdeFun, DOMAIN)
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.max(DIFFORDER), 2)) and ml.ml_bool(ml.isequal(ODESOLVER, ml.ode15s)))):
            ml.warning('CHEBFUN:PdeSolver', 'PDE23T() is recommended for non-diffusive problems.')
        if ml.ml_bool(ml.ml_not(ml.isnan(optN))):
            opt = ml.ml_setfield(opt, 'OutputFcn', nonAdaptiveEvent)
        else:
            opt = ml.ml_setfield(opt, 'OutputFcn', adaptiveEvent)
        YLim = ml.ml_getfield(opt, 'YLim')
        gridOn = 0
        guiFlag = ml.false
        if ml.ml_bool(ml.isfield(opt, 'handles')):
            if ml.ml_bool(ml.ml_getfield(ml.ml_getfield(opt, 'handles'), 'gui')):
                guiFlag = ml.true
                axesSol = ml.ml_getfield(ml.ml_getfield(opt, 'handles'), 'fig_sol')
                axesNorm = ml.ml_getfield(ml.ml_getfield(opt, 'handles'), 'fig_norm')
                gridOn = ml.ml_getfield(ml.ml_getfield(ml.ml_getfield(ml.ml_getfield(opt, 'handles'), 'guifile'), 'options'), 'grid')
                solveButton = ml.ml_getfield(ml.ml_getfield(opt, 'handles'), 'button_solve')
                clearButton = ml.ml_getfield(ml.ml_getfield(opt, 'handles'), 'button_clear')
                panelSol = ml.ml_getfield(ml.ml_getfield(opt, 'handles'), 'panel_figSol')
            varNames = ml.ml_getfield(ml.ml_getfield(opt, 'handles'), 'varnames')
            xLabel = ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(opt, 'handles'), 'indVarName', False), 1)
            tlabel = ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(opt, 'handles'), 'indVarName', False), 2)
            fontsize = ml.ml_getfield(ml.ml_getfield(opt, 'handles'), 'fontsizePanels')
            ml.set(axesSol, 'fontsize', fontsize)
        else:
            if ml.ml_bool(ml.ml_eq(ml.length(varNamesParsed), ml.ml_dispatch('numColumns', u0))):
                tlabel = 't'
                xLabel = 'x'
            else:
                tlabel = ml.ml_cell_get(varNamesParsed, 1)
                xLabel = ml.ml_cell_get(varNamesParsed, 2)
            varNames = ml.ml_get(varNamesParsed, ml.ml_colon(ml.ml_add(ml.ml_sub(ml.ml_end(varNamesParsed, 0, 1), ml.ml_dispatch('numColumns', u0)), 1), ml.ml_end(varNamesParsed, 0, 1)))
            if ml.ml_bool(doPlot):
                axesSol = gca
                ml.cla(axesSol)
                ml.xlabel(axesSol, xLabel)
                shg
        if ml.ml_bool(doPlot):
            if ml.ml_bool(ml.ml_not(ml.ishold())):
                ml.set(gca, 'XScale', 'Linear', 'YScale', 'Linear')
            ml.set(axesSol, 'NextPlot', 'replacechildren')
            ml.set(axesSol, 'xLim', ml.ml_getfield(u0, 'domain'))
            if ml.ml_bool(ml.ml_not(ml.isempty(YLim))):
                ml.set(axesSol, 'ylim', YLim)
            hLines = ml.plot(axesSol, DOMAIN, ml.ml_nan(ml.length(DOMAIN), ml.ml_dispatch('numColumns', u0)), *ml.ml_cell_expand(plotOpts))
            if ml.ml_bool(gridOn):
                ml.grid(axesSol, 'on')
            else:
                ml.grid(axesSol, 'off')
            if ml.ml_bool(doHold):
                ml.hold(axesSol, 'on')
            else:
                ml.hold(axesSol, 'off')
            if ml.ml_bool(ml.ml_not(ml.verLessThan('matlab', '8.4'))):
                newMatlabVersion = ml.true
            else:
                newMatlabVersion = ml.false
        if ml.ml_bool((ml.ml_bool(ml.ischar(bc)) and ml.ml_bool((ml.ml_bool(ml.strcmpi(bc, 'neumann')) or ml.ml_bool(ml.strcmpi(bc, 'dirichlet')))))):
            bc = ml.struct('left', bc, 'right', bc)
        elif ml.ml_bool((ml.ml_bool(ml.iscell(bc)) and ml.ml_bool(ml.ml_eq(ml.numel(bc), 2)))):
            bc = ml.struct('left', ml.ml_cell_get(bc, 1), 'right', ml.ml_cell_get(bc, 2))
        if ml.ml_bool((ml.ml_bool(ml.isstruct(bc)) and ml.ml_bool(ml.ml_not(ml.isfield(bc, 'middle'))))):
            _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(bc, 'middle'), 'op', ml.ml_empty())
            bc = ml.ml_setfield(bc, 'middle', _nested_tmp)
        numLinBCs = 0
        numLBCs = 0
        numMBCs = 0
        numRBCs = 0
        BCRHS = ml.ml_cell()
        if ml.ml_bool((ml.ml_bool(ml.ischar(bc)) and ml.ml_bool(ml.any(ml.strcmpi(bc, ml.ml_cell(('periodic', 'trig'))))))):
            ISPERIODIC = ml.true
        else:
            if ml.ml_bool((ml.ml_bool(ml.isfield(bc, 'left')) and ml.ml_bool(ml.ml_not(ml.isfield(bc, 'right'))))):
                bc = ml.ml_setfield(bc, 'right', ml.ml_empty())
            elif ml.ml_bool((ml.ml_bool(ml.isfield(bc, 'right')) and ml.ml_bool(ml.ml_not(ml.isfield(bc, 'left'))))):
                bc = ml.ml_setfield(bc, 'left', ml.ml_empty())
            elif ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfield(bc, 'left'))) and ml.ml_bool(ml.ml_not(ml.isfield(bc, 'right'))))):
                bc = ml.struct('left', ml.ml_empty(), 'right', ml.ml_empty(), 'middle', bc)
            bc = ml.ml_setfield(bc, 'left', dealWithStructInput(ml.ml_getfield(bc, 'left')))
            bc = ml.ml_setfield(bc, 'right', dealWithStructInput(ml.ml_getfield(bc, 'right')))
            uTmp = chebdouble(ml.ones(1, SYSSIZE), DOMAIN)
            if ml.ml_bool(ml.isempty(ml.ml_getfield(bc, 'left'))):
                bc = ml.ml_setfield(bc, 'left', ml.struct('op', ml.ml_empty()))
            elif ml.ml_bool((ml.ml_bool(ml.ischar(ml.ml_getfield(bc, 'left'))) or ml.ml_bool((ml.ml_bool(ml.iscell(ml.ml_getfield(bc, 'left'))) and ml.ml_bool(ml.ischar(ml.ml_cell_get(ml.ml_getfield(bc, 'left', False), 1))))))):
                if ml.ml_bool(ml.iscell(ml.ml_getfield(bc, 'left'))):
                    v = ml.ml_cell_get(ml.ml_getfield(bc, 'left', False), 2)
                    bc = ml.ml_setfield(bc, 'left', ml.ml_cell_get(ml.ml_getfield(bc, 'left', False), 1))
                else:
                    v = 0
                if ml.ml_bool(ml.ml_not(ml.isnumeric(v))):
                    ml.error('CHEBFUN:CHEBFUN:pde15s:nonNumericVal1', 'For BCs of the form {char, val} val must be numeric.')
                BCRHS = ml.num2cell(ml.repmat(v, SYSSIZE, 1))
                numLinBCs = ml.ml_mtimes(ml.numel(v), SYSSIZE)
                if ml.ml_bool(ml.strcmpi(ml.ml_getfield(bc, 'left'), 'dirichlet')):
                    A = (lambda n: ml.ml_horzcat(1, ml.zeros(1, ml.ml_sub(n, 1))))
                elif ml.ml_bool(ml.strcmpi(ml.ml_getfield(bc, 'left'), 'neumann')):
                    A = (lambda DOMAIN=DOMAIN: (lambda n: ml.ml_mtimes(neumannLeft(n), ml.ml_mrdivide(ml.diff(DOMAIN), 2))))()
                else:
                    ml.error('CHEBFUN:CHEBFUN:pde15s:bcSyntax1', 'Unknown BC syntax')
                bc = ml.ml_setfield(bc, 'left', ml.struct('op', ml.ml_empty()))
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(bc, 'left'), 'op', ml.cell(SYSSIZE, 1))
                bc = ml.ml_setfield(bc, 'left', _nested_tmp)
                for k in ml.ml_iter(ml.ml_colon(1, SYSSIZE)):
                    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(ml.ml_getfield(bc, 'left'), 'op'), (lambda A=A, SYSSIZE=SYSSIZE, k=k: (lambda n: ml.ml_horzcat(ml.zeros(1, ml.ml_mtimes(ml.ml_sub(k, 1), n)), ml.ml_get(A, n), ml.zeros(1, ml.ml_mtimes(ml.ml_sub(SYSSIZE, k), n)))))(), k)
                    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(bc, 'left'), 'op', _nested_tmp)
                    bc = ml.ml_setfield(bc, 'left', _nested_tmp)
            elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(bc, 'left')), 1)) and ml.ml_bool(ml.isa(ml.ml_getfield(bc, 'left'), 'function_handle')))):
                opLBC = parseFun(ml.ml_getfield(bc, 'left'), 'lbc')
                numLBCs = ml.max(ml.size(ml.ml_get(opLBC, 0, ml.ml_get(DOMAIN, 1), uTmp)))
                bc = ml.ml_setfield(bc, 'left', ml.struct('op', ml.ml_empty()))
            else:
                ml.error('CHEBFUN:CHEBFUN:pde15s:bcSyntax2', 'Unknown BC syntax')
            if ml.ml_bool((ml.ml_bool(ml.isfield(bc, 'middle')) and ml.ml_bool(ml.isa(ml.ml_getfield(bc, 'middle'), 'function_handle')))):
                opMBC = parseFun(ml.ml_getfield(bc, 'middle'), 'bc')
                numMBCs = ml.max(ml.size(ml.ml_get(opMBC, 0, ml.mean(DOMAIN), uTmp)))
                bc = ml.ml_setfield(bc, 'middle', ml.ml_empty())
            if ml.ml_bool(ml.isempty(ml.ml_getfield(bc, 'right'))):
                bc = ml.ml_setfield(bc, 'right', ml.struct('op', ml.ml_empty()))
            elif ml.ml_bool((ml.ml_bool(ml.ischar(ml.ml_getfield(bc, 'right'))) or ml.ml_bool((ml.ml_bool(ml.iscell(ml.ml_getfield(bc, 'right'))) and ml.ml_bool(ml.ischar(ml.ml_cell_get(ml.ml_getfield(bc, 'right', False), 1))))))):
                if ml.ml_bool(ml.iscell(ml.ml_getfield(bc, 'right'))):
                    v = ml.ml_cell_get(ml.ml_getfield(bc, 'right', False), 2)
                    bc = ml.ml_setfield(bc, 'right', ml.ml_cell_get(ml.ml_getfield(bc, 'right', False), 1))
                else:
                    v = 0
                if ml.ml_bool(ml.ml_not(ml.isnumeric(v))):
                    ml.error('CHEBFUN:CHEBFUN:pde15s:nonNumericVal1', 'For BCs of the form {char, val} val must be numeric.')
                BCRHS = ml.ml_horzcat(BCRHS, ml.num2cell(ml.repmat(v, SYSSIZE, 1)))
                numLinBCs = ml.ml_add(numLinBCs, ml.ml_mtimes(ml.numel(v), SYSSIZE))
                if ml.ml_bool(ml.strcmpi(ml.ml_getfield(bc, 'right'), 'dirichlet')):
                    A = (lambda n: ml.ml_horzcat(ml.zeros(1, ml.ml_sub(n, 1)), 1))
                elif ml.ml_bool(ml.strcmpi(ml.ml_getfield(bc, 'right'), 'neumann')):
                    A = (lambda DOMAIN=DOMAIN: (lambda n: ml.ml_mtimes(neumannRight(n), ml.ml_mrdivide(ml.diff(DOMAIN), 2))))()
                else:
                    ml.error('CHEBFUN:CHEBFUN:pde15s:bcSyntax3', 'Unknown BC syntax')
                bc = ml.ml_setfield(bc, 'right', ml.struct('op', ml.ml_empty()))
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(bc, 'right'), 'op', ml.cell(SYSSIZE, 1))
                bc = ml.ml_setfield(bc, 'right', _nested_tmp)
                for k in ml.ml_iter(ml.ml_colon(1, SYSSIZE)):
                    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(ml.ml_getfield(bc, 'right'), 'op'), (lambda A=A, SYSSIZE=SYSSIZE, k=k: (lambda n: ml.ml_horzcat(ml.zeros(1, ml.ml_mtimes(ml.ml_sub(k, 1), n)), ml.ml_get(A, n), ml.zeros(1, ml.ml_mtimes(ml.ml_sub(SYSSIZE, k), n)))))(), k)
                    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(bc, 'right'), 'op', _nested_tmp)
                    bc = ml.ml_setfield(bc, 'right', _nested_tmp)
            elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(bc, 'right')), 1)) and ml.ml_bool(ml.isa(ml.ml_getfield(bc, 'right'), 'function_handle')))):
                opRBC = parseFun(ml.ml_getfield(bc, 'right'), 'rbc')
                numRBCs = ml.max(ml.size(ml.ml_get(opRBC, 0, ml.ml_get(DOMAIN, ml.ml_end(DOMAIN, 0, 1)), uTmp)))
                bc = ml.ml_setfield(bc, 'right', ml.struct('op', ml.ml_empty()))
            else:
                ml.error('CHEBFUN:CHEBFUN:pde15s:bcSyntax4', 'Unknown BC syntax')
        numBCs = ml.ml_add(ml.ml_add(ml.ml_add(numLinBCs, numLBCs), numMBCs), numRBCs)
        if ml.ml_bool((ml.ml_bool(ml.isstruct(bc)) and ml.ml_bool(ml.ml_not(ml.isfield(bc, 'middle'))))):
            _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(bc, 'middle'), 'op', ml.ml_empty())
            bc = ml.ml_setfield(bc, 'middle', _nested_tmp)
        if ml.ml_bool((ml.ml_bool(ml.isfield(opt, 'PDEflag')) and ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(opt, 'PDEflag')))))):
            pdeFlag = ml.ml_getfield(opt, 'PDEflag')
        else:
            pdeFlag = ml.true
        if ml.ml_bool(ml.ml_eq(ml.numel(pdeFlag), 1)):
            pdeFlag = ml.repmat(pdeFlag, 1, SYSSIZE)
        if ml.ml_bool(ml.ml_not(ISPERIODIC)):
            techHandle = chebtech2
            points = (lambda *_a: ml.ml_dispatch('chebpts', *_a))
            mydouble = (lambda *_a: ml.ml_dispatch('chebdouble', *_a))
        else:
            techHandle = trigtech
            points = (lambda *_a: ml.ml_dispatch('trigpts', *_a))
            mydouble = (lambda *_a: ml.ml_dispatch('trigdouble', *_a))
            u0 = chebfun(u0, 'trig', 'eps', tol)
            u0 = ml.ml_dispatch('simplify', u0, tol)
        tech = techHandle()
        aTol = odeget(opt, 'AbsTol', tol)
        rTol = odeget(opt, 'RelTol', tol)
        if ml.ml_bool(ml.isnan(optN)):
            aTol = ml.min(aTol, tol)
            rTol = ml.min(rTol, tol)
        opt = ml.ml_setfield(opt, 'AbsTol', aTol)
        opt = ml.ml_setfield(opt, 'RelTol', rTol)
        u0Trans = ml.ml_getfield(ml.ml_get(u0, 1), 'isTransposed')
        if ml.ml_bool(u0Trans):
            u0 = ml.ml_transpose(u0)
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(u0))):
            if ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_getfield(ml.ml_get(u0, k), 'funs')), 1)):
                u0 = ml.ml_set_cow(u0, ml.ml_dispatch('merge', ml.ml_get(u0, k), 'all', 1025, tol), k)
                if ml.ml_bool(ml.ml_gt(ml.ml_getfield(ml.ml_get(u0, k), 'nfuns'), 1)):
                    ml.error('CHEBFUN:CHEBFUN:pde15s:piecewise', 'Piecewise initial conditions are not supported.')
        if ml.ml_bool(ml.isnan(optN)):
            u0 = ml.ml_dispatch('simplify', u0)
        else:
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(u0))):
                _nested_tmp = ml.ml_setfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(u0, k), 'funs', False), 1), 'onefun', ml.ml_dispatch('prolong', ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(u0, k), 'funs', False), 1), 'onefun'), optN))
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(ml.ml_get(u0, k), 'funs'), _nested_tmp, 1)
                _nested_tmp = ml.ml_setfield(ml.ml_get(u0, k), 'funs', _nested_tmp)
                u0 = ml.ml_set_cow(u0, _nested_tmp, k)
        uCurrent = u0
        uOut = ml.cell(1, ml.numel(tt))
        uOut = ml.ml_cell_set(uOut, uCurrent, 1)
        tOut = ml.ml_set_cow(tOut, ml.ml_get(tt, 1), 1)
        M = ml.ml_empty()
        P = ml.ml_empty()
        n = ml.ml_empty()
        B = 0
        pref = tech.techPref()
        pref = ml.ml_setfield(pref, 'chebfuneps', tol)
        currentLength = ml.length(u0)
        if ml.ml_bool(doPlot):
            plotFun(u0, ml.ml_get(tt, 1))
            leg = ml.legend(axesSol, varNames)
            ml.set(leg, 'HandleVisibility', 'off')
            ml.drawnow()
        DONE = ml.false
        if ml.ml_bool(ml.ml_not(ml.isnan(optN))):
            currentLength = optN
            tSpan = tt
            solvePDE(tSpan)
        else:
            currentLength = ml.max(currentLength, 9)
            tCurrent = ml.ml_get(tt, 1)
            tSpan = tt
            while ml.ml_bool((ml.ml_bool(ml.ml_lt(tCurrent, ml.ml_get(tt, ml.ml_end(tt, 0, 1)))) and ml.ml_bool(ml.ml_not(DONE)))):
                tSpan = ml.ml_set_cow(tSpan, ml.ml_empty(), ml.ml_lt(tSpan, tCurrent))
                solvePDE(tSpan)
        if ml.ml_bool((ml.ml_bool(doPlot) and ml.ml_bool(ml.ml_not(doHold)))):
            # command: hold off
            pass
        tOut = ml.ml_get(tOut, ml.ML_COLON)
        uOut = prepare4output(uOut)
        _switch_val = _nargout
        if ml.ml_switch_match(_switch_val, 0):
            pass
        elif ml.ml_switch_match(_switch_val, 1):
            if ml.ml_bool(ml.ml_eq(ml.length(tIn), 2)):
                uOut = ml.ml_get(uOut, ml.ML_COLON, ml.ml_horzcat(1, ml.ml_end(uOut, 1, 2)))
            varargout = ml.ml_cell_set(varargout, uOut, 1)
        elif ml.ml_switch_match(_switch_val, 2):
            varargout = ml.ml_cell_set(varargout, tOut, 1)
            varargout = ml.ml_cell_set(varargout, uOut, 2)
        elif ml.ml_switch_match(_switch_val, ml.ml_add(1, ml.size(uOut, 1))):
            varargout = ml.ml_cell_set(varargout, tOut, 1)
            for varCounter in ml.ml_iter(ml.ml_colon(1, ml.size(uOut, 1))):
                varargout = ml.ml_cell_set(varargout, chebfun(ml.ml_get(uOut, varCounter, ml.ML_COLON)), ml.ml_add(varCounter, 1))
        else:
            ml.error('CHEBFUN:CHEBFUN:pdeSolve:nargout', 'Incorrect number of output arguments.')
        # command: clear global
        return ml.ml_unpack_varargout(varargout, _nargout)

def parseFun(inFun: Any = _UNSET, bcFlag: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (inFun, bcFlag) if _a is not _UNSET])
        outFun = ml.ml_empty()
        varNamesParsed = ml.ml_empty()
        global SYSSIZE
        _out_0, _out_1 = ml.ml_call_nargout(2, backCompat, inFun)
        inFun = _out_0
        varNamesParsed = _out_1
        Nind = ml.ml_sub(ml.nargin(inFun), SYSSIZE)
        if ml.ml_bool(ml.ml_eq(Nind, 0)):
            outFun = (lambda inFun=inFun: (lambda t, x, u: conv2cell(inFun, u)))()
        elif ml.ml_bool(ml.ml_eq(Nind, 1)):
            if ml.ml_bool(ml.ml_gt(_nargin, 1)):
                if ml.ml_bool(ml.strcmp(bcFlag, 'bc')):
                    ml.warning('CHEBFUN:CHEBFUN:pde15s:bcInput', ml.ml_horzcat('Please input both time and space independent variable to ', '.BC function handle inputs.\\nAssuming given variable is ', 'time.'))
                    outFun = (lambda inFun=inFun: (lambda t, x, u: conv2cell(inFun, u, x)))()
                else:
                    outFun = (lambda inFun=inFun: (lambda t, x, u: conv2cell(inFun, u, t)))()
            else:
                outFun = (lambda inFun=inFun: (lambda t, x, u: conv2cell(inFun, u, x)))()
        elif ml.ml_bool(ml.ml_eq(Nind, 2)):
            outFun = (lambda inFun=inFun: (lambda t, x, u: conv2cell(inFun, u, t, x)))()
        else:
            ml.error('CHEBFUN:CHEBFUN:pde15s:inputs_ind', ml.ml_horzcat('Incorrect number of independent variables in input function. ', '(Must be 0, 1, or 2).'))
        return ml.ml_return_n(_nargout, outFun, varNamesParsed)

def conv2cell(oldFun: Any = _UNSET, u: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    newFun = ml.ml_empty()
    tmpCell = ml.ml_empty()
    global SYSSIZE
    tmpCell = ml.cell(1, SYSSIZE)
    for qk in ml.ml_iter(ml.ml_colon(1, SYSSIZE)):
        tmpCell = ml.ml_cell_set(tmpCell, ml.ml_dispatch('extractColumns', u, qk), qk)
    newFun = ml.ml_get(oldFun, ml.ml_cell_get(varargin, ml.ML_COLON), ml.ml_cell_get(tmpCell, ml.ML_COLON))
    return newFun

def getDIFFORDER(pdeFun: Any = _UNSET, DOMAIN: Any = _UNSET) -> Any:
    global DIFFORDER, SYSSIZE
    tmp = chebdouble(ml.zeros(SYSSIZE), DOMAIN)
    v = ml.ml_get(pdeFun, 0, 0, tmp)
    DIFFORDER = ml.get(v, 'diffOrder')
    DIFFORDER = ml.max(DIFFORDER, 0)
    return None

def dealWithStructInput(in_: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isstruct(in_)):
        if ml.ml_bool(ml.ml_eq(ml.numel(in_), 1)):
            ml.warning('CHEBFUN:CHEBFUN:pde15s:bcstruct', 'PDE15S no longer supports struct inputs for bc.left and bc.right.')
            if ml.ml_bool(ml.isfield(in_, 'val')):
                out = ml.ml_cell((ml.ml_getfield(in_, 'op'), ml.ml_getfield(in_, 'val')))
            else:
                out = ml.ml_getfield(in_, 'op')
        else:
            ml.error('CHEBFUN:CHEBFUN:pde15s:bcstruct', 'PDE15S no longer supports struct inputs for bc.left and bc.right.')
    elif ml.ml_bool(ml.isempty(in_)):
        out = ml.ml_empty()
    elif ml.ml_bool(ml.isnumeric(in_)):
        out = ml.ml_cell(('dirichlet', in_))
    else:
        out = in_
    return out

def backCompat(inFun: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        outFun = ml.ml_empty()
        varNamesOut = ml.ml_empty()
        varList = ml.ml_empty()
        varNames = ml.ml_empty()
        global SYSSIZE
        str_ = ml.func2str(inFun)
        parLoc = ml.strfind(str_, ')')
        varList = ml.ml_get(str_, ml.ml_colon(3, ml.ml_sub(ml.ml_get(parLoc, 1), 1)))
        commaLoc = ml.strfind(varList, ',')
        varNames = ml.cell(1, ml.ml_add(ml.numel(commaLoc), 1))
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(commaLoc))):
            varNames = ml.ml_cell_set(varNames, ml.ml_get(varList, ml.ml_colon(1, ml.ml_sub(ml.ml_get(commaLoc, k), 1))), k)
            varList = ml.ml_set_cow(varList, ml.ml_empty(), ml.ml_colon(1, ml.ml_get(commaLoc, k)))
            commaLoc = ml.ml_sub(commaLoc, ml.ml_get(commaLoc, k))
        varNames = ml.ml_cell_set(varNames, varList, ml.ml_add(ml.numel(commaLoc), 1))
        diffLoc = ml.cellfun((lambda v: ml.any(ml.strcmp(v, ml.ml_cell(('diff', 'Diff', 'D'))))), varNames)
        idx = ml.find(diffLoc)
        if ml.ml_bool(ml.isempty(idx)):
            outFun = inFun
            varNamesOut = varNames
            return ml.ml_return_n(_nargout, outFun, varNamesOut)
        ml.warning('CHEBFUN:CHEBFUN:pde15s:oldSyntax', ml.ml_horzcat('The syntax\\n ', str_, '\\nis deprecated and may not be supported in ', 'future releases.\\n Please see the PDE15S documentation for details.'))
        varNamesNewOrder = ml.ml_get(varNames, ml.ml_horzcat(ml.ml_colon(ml.ml_add(1, SYSSIZE), ml.ml_sub(idx, 1)), ml.ml_colon(1, SYSSIZE)))
        varList1 = ml.ml_cell_get(varNamesNewOrder, 1)
        varList2 = ml.ml_cell_get(varNames, 1)
        for k in ml.ml_iter(ml.ml_colon(2, ml.ml_sub(idx, 1))):
            varList1 = ml.ml_horzcat(varList1, ',', ml.ml_cell_get(varNamesNewOrder, k))
            varList2 = ml.ml_horzcat(varList2, ',', ml.ml_cell_get(varNames, k))
        funList = ml.ml_cell(('@diff', '@sum', '@cumsum', '@fred'))
        newStr = ml.ml_horzcat('@(', varList1, ')', 'inFun(', varList2)
        for k in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(ml.nargin(inFun), idx))):
            newStr = ml.ml_horzcat(newStr, ',', ml.ml_cell_get(funList, ml.ml_add(k, 1)))
        newStr = ml.ml_horzcat(newStr, ')')
        outFun = ml.eval(newStr)
        varNamesOut = varNamesNewOrder
        return ml.ml_return_n(_nargout, outFun, varNamesOut)
