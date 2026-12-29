"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/followpath.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def followpath(N: Any = _UNSET, lam0: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if N is not _UNSET:
            N = ml.ml_copy(N)
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        uquasi = ml.ml_empty()
        lamvec = ml.ml_empty()
        mvec = ml.ml_empty()
        lamfun = ml.ml_empty()
        mfun = ml.ml_empty()
        Ninit = ml.ml_empty()
        uinit = ml.ml_empty()
        measure = ml.ml_empty()
        plotting = ml.false
        printing = ml.false
        direction = 1
        stepmax = 0.5
        stepmin = 1e-4
        stepinit = ml.ml_empty()
        maxstepno = 25
        stopfun = (lambda u, lambda_: 0)
        prefs = ml.ml_empty()
        while ml.ml_bool(ml.ml_not(ml.isempty(varargin))):
            if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ischar(ml.ml_cell_get(varargin, 1)))) and ml.ml_bool(ml.ml_not(ml.isnumeric(ml.ml_cell_get(varargin, 2)))))):
                ml.error('followpath:inputArgument', 'Incorrect options input arguments')
            val = ml.ml_cell_get(varargin, 2)
            _switch_val = ml.lower(ml.ml_cell_get(varargin, 1))
            if ml.ml_switch_match(_switch_val, 'uinit'):
                uinit = val
            elif ml.ml_switch_match(_switch_val, 'direction'):
                direction = val
            elif ml.ml_switch_match(_switch_val, 'measure'):
                measure = val
            elif ml.ml_switch_match(_switch_val, 'plotting'):
                plotting = val
            elif ml.ml_switch_match(_switch_val, 'maxstepno'):
                maxstepno = val
            elif ml.ml_switch_match(_switch_val, 'stepmax'):
                stepmax = val
            elif ml.ml_switch_match(_switch_val, 'stepmin'):
                stepmin = val
            elif ml.ml_switch_match(_switch_val, 'stepinit'):
                stepinit = val
            elif ml.ml_switch_match(_switch_val, 'printing'):
                printing = val
            elif ml.ml_switch_match(_switch_val, 'stopfun'):
                stopfun = val
            elif ml.ml_switch_match(_switch_val, 'prefs'):
                prefs = val
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_colon(1, 2))
        if ml.ml_bool(ml.isempty(stepinit)):
            stepinit = stepmax
        if ml.ml_bool(ml.isempty(uinit)):
            if ml.ml_bool(printing):
                ml.fprintf('=====================================================\\n')
                ml.fprintf('Computing initial solution for pathfollowing...')
            Ninit = N
            Ninit = ml.ml_setfield(Ninit, 'op', (lambda N=N, lam0=lam0: (lambda x, u: ml.ml_get(ml.ml_getfield(N, 'op', False), x, u, lam0)))())
            if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(Ninit, 'bc')))):
                Ninit = ml.ml_setfield(Ninit, 'bc', (lambda Ninit=Ninit, lam0=lam0: (lambda x, u: ml.ml_get(ml.ml_getfield(Ninit, 'bc', False), x, u, lam0)))())
            if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(Ninit, 'lbc')))):
                Ninit = ml.ml_setfield(Ninit, 'lbc', (lambda Ninit=Ninit, lam0=lam0: (lambda u: ml.ml_get(ml.ml_getfield(Ninit, 'lbc', False), u, lam0)))())
            if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(Ninit, 'rbc')))):
                Ninit = ml.ml_setfield(Ninit, 'rbc', (lambda Ninit=Ninit, lam0=lam0: (lambda u: ml.ml_get(ml.ml_getfield(Ninit, 'rbc', False), u, lam0)))())
            uinit = ml.ml_mldivide(Ninit, 0)
            if ml.ml_bool(printing):
                ml.fprintf(' done!\\n')
                ml.fprintf('=====================================================\\n\\n')
        if ml.ml_bool(ml.isempty(prefs)):
            prefs = cheboppref()
            L = ml.ml_dispatch('linearize', N, ml.ml_vertcat(uinit, lam0))
            lengthDom = ml.max(ml.length(ml.ml_getfield(L, 'domain')), ml.length(ml.ml_getfield(uinit, 'domain')))
            prefs = ml.ml_dispatch('determineDiscretization', N, lengthDom, prefs)
        if ml.ml_bool(ml.isempty(measure)):
            haveMeasure = ml.false
        else:
            haveMeasure = ml.true
        uquasi = ml.cell(1, ml.ml_add(maxstepno, 1))
        uquasi = ml.ml_cell_set(uquasi, uinit, 1)
        lamvec = ml.zeros(ml.ml_add(maxstepno, 1), 1)
        lamvec = ml.ml_set_cow(lamvec, lam0, 1)
        mvec = ml.zeros(ml.ml_add(maxstepno, 1), 1)
        if ml.ml_bool(haveMeasure):
            measu = ml.ml_get(measure, uinit)
            mvec = ml.ml_set_cow(mvec, measu, 1)
            mstring = ml.func2str(measure)
            mstring = ml.ml_get(mstring, ml.ml_colon(ml.ml_add(ml.min(ml.strfind(mstring, ')')), 1), ml.ml_end(mstring, 0, 1)))
        if ml.ml_bool((ml.ml_bool(plotting) and ml.ml_bool(ml.ml_not(haveMeasure)))):
            ml.error('CHEBFUN:CHEBOP:followpath:plotButNoMeasure', 'If plotting is ON for path-following, measure has to be supplied.')
        if ml.ml_bool(plotting):
            ml.subplot(1, 2, 1)
            ml.plot(uinit)
            ml.title(ml.ml_horzcat('Solution for \\lambda =', ml.num2str(lam0)))
            ml.xlabel('x')
            ml.ylabel('u(x)')
            ml.subplot(1, 2, 2)
            ml.plot(lamvec, mvec, '-*')
            ml.title('Bifurcation diagram')
            ml.xlabel('\\lambda')
            ml.ylabel(mstring)
            ml.drawnow()
            shg
        dom = domain(uinit)
        x = chebfun((lambda x: x), domain(uinit))
        dSum = ml.diag(ml.sum(dom))
        told = chebfun(0, domain(uinit))
        tauold = 1
        if ml.ml_bool(printing):
            if ml.ml_bool(haveMeasure):
                ml.fprintf('#Sol    #Newton     lambda     Steplength    Measure    \\n')
                ml.fprintf('--------------------------------------------------------\\n')
                ml.fprintf('%3i \\t       \\t   %6.2e \\t            %6.2e \\n', 1, lam0, measu)
            else:
                ml.fprintf('#Sol    #Newton     lambda     Steplength   \\n')
                ml.fprintf('--------------------------------------------\\n')
                ml.fprintf('%3i \\t       \\t   %6.2e \\t \\n', 1, lam0)
        retract = ml.false
        counter = 1
        uold = uinit
        lamold = lam0
        sl = stepinit
        while ml.ml_bool(ml.ml_lt(counter, maxstepno)):
            if ml.ml_bool(ml.ml_not(retract)):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'tangentBVP', N, uold, lamold, told, tauold, x, dSum, prefs)
                t = _out_0
                tau = _out_1
                if ml.ml_bool(ml.ml_eq(counter, 1)):
                    t = ml.ml_mtimes(direction, t)
                    tau = ml.ml_mtimes(direction, tau)
                uinit = ml.ml_add(uold, ml.ml_mtimes(sl, t))
                laminit = ml.ml_add(lamold, ml.ml_mtimes(sl, tau))
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'newtonBVP', N, uinit, laminit, t, tau, x, dSum, prefs)
            u = _out_0
            lam = _out_1
            newtonIter = _out_2
            retract = _out_3
            if ml.ml_bool(retract):
                sl = ml.ml_mrdivide(sl, 4)
                uinit = ml.ml_add(uold, ml.ml_mtimes(sl, t))
                laminit = ml.ml_add(lamold, ml.ml_mtimes(sl, tau))
                if ml.ml_bool(ml.ml_lt(sl, stepmin)):
                    ml.disp('FAILED: sl < stepmin')
                    break
                continue
            counter = ml.ml_add(counter, 1)
            if ml.ml_bool(haveMeasure):
                measu = ml.ml_get(measure, u)
                mvec = ml.ml_set_cow(mvec, measu, counter)
            lamvec = ml.ml_set_cow(lamvec, lam, counter)
            if ml.ml_bool(printing):
                if ml.ml_bool(haveMeasure):
                    ml.fprintf('%3i \\t   %2i \\t   %6.2e \\t %6.4f     %6.2e \\n', counter, newtonIter, lam, sl, measu)
                else:
                    ml.fprintf('%3i \\t   %2i \\t   %6.2e \\t %6.4f \\n', counter, newtonIter, lam, sl)
            if ml.ml_bool(plotting):
                ml.subplot(1, 2, 1)
                ml.plot(u)
                ml.title(ml.ml_horzcat('Solution for \\lambda =', ml.num2str(lam)))
                ml.xlabel('x')
                ml.ylabel('u(x)')
                ml.subplot(1, 2, 2)
                lamspline = chebfun.spline(ml.linspace(0, 1, counter), ml.ml_get(lamvec, ml.ml_colon(1, counter)))
                mspline = chebfun.spline(ml.linspace(0, 1, counter), ml.ml_get(mvec, ml.ml_colon(1, counter)))
                ml.plot(lamspline, mspline)
                # command: hold on
                ml.set(gca, 'ColorOrderIndex', 1)
                ml.plot(lamvec, mvec, '*')
                # command: hold off
                ml.title('Bifurcation diagram')
                ml.xlabel('\\lambda')
                ml.ylabel(mstring)
                ml.drawnow()
                shg
            if ml.ml_bool(ml.ml_le(newtonIter, 3)):
                sl = ml.min(ml.ml_mtimes(sl, 2), stepmax)
            told = t
            tauold = tau
            uold = u
            lamold = lam
            uquasi = ml.ml_cell_set(uquasi, u, counter)
            if ml.ml_bool(ml.ml_get(stopfun, u, lam)):
                break
        uquasi = ml.ml_set_cow(uquasi, ml.ml_empty(), ml.ml_colon(ml.ml_add(counter, 1), ml.ml_end(uquasi, 0, 1)))
        lamvec = ml.ml_set_cow(lamvec, ml.ml_empty(), ml.ml_colon(ml.ml_add(counter, 1), ml.ml_end(lamvec, 0, 1)))
        mvec = ml.ml_set_cow(mvec, ml.ml_empty(), ml.ml_colon(ml.ml_add(counter, 1), ml.ml_end(mvec, 0, 1)))
        uquasi = chebfun(chebmatrix(uquasi))
        lamfun = chebfun.spline(ml.linspace(0, 1, ml.length(lamvec)), lamvec)
        mfun = chebfun.spline(ml.linspace(0, 1, ml.length(lamvec)), mvec)
        return ml.ml_return_n(_nargout, uquasi, lamvec, mvec, lamfun, mfun)
