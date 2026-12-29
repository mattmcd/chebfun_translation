"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop/initializeMovie.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def initializeMovie(S: Any = _UNSET, dt: Any = _UNSET, pref: Any = _UNSET, v: Any = _UNSET, compGrid: Any = _UNSET, plotGrid: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        opts = ml.ml_empty()
        Ylim = ml.ml_empty()
        dom = ml.ml_getfield(S, 'domain')
        nVars = ml.ml_getfield(S, 'numVars')
        vscale = ml.max(ml.abs(v))
        dataplot = ml.str2func(ml.ml_getfield(pref, 'dataplot'))
        xx = ml.ml_cell_get(compGrid, 1)
        xxx = ml.ml_cell_get(plotGrid, 1)
        N = ml.ml_sub(ml.size(xx, 1), 1)
        Nplot = ml.ml_sub(ml.size(xxx, 1), 1)
        FS = 'fontsize'
        fs = 12
        p = ml.cell(2, nVars)
        # command: clf reset
        for k in ml.ml_iter(ml.ml_colon(1, nVars)):
            idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), N), 1)
            vv = ml.ml_get(dataplot, ml.ml_get(v, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1))))
            vv = ml.ml_vertcat(vv, ml.ml_get(vv, 1))
            if ml.ml_bool(ml.ml_eq(ml.isempty(ml.ml_getfield(pref, 'Ylim')), 1)):
                Ylim = ml.ml_set_cow(Ylim, ml.ml_sub(ml.min(vv), ml.ml_mtimes(0.1, vscale)), ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 1))
                Ylim = ml.ml_set_cow(Ylim, ml.ml_add(ml.max(vv), ml.ml_mtimes(0.1, vscale)), ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 2))
            else:
                Ylim = ml.ml_getfield(pref, 'Ylim')
            if ml.ml_bool(ml.ml_gt(Nplot, N)):
                vvv = ml.interp1(xx, vv, xxx, 'spline')
            else:
                vvv = vv
            ml.subplot(1, nVars, k)
            p = ml.ml_cell_set(p, ml.plot(xxx, vvv, 'linewidth', 3), 1, k)
            ml.axis(ml.ml_horzcat(ml.ml_get(dom, 1), ml.ml_get(dom, 2), ml.ml_get(Ylim, ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 1)), ml.ml_get(Ylim, ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 2))))
            if ml.ml_bool(ml.ml_eq(nVars, 1)):
                ml.xlabel('x')
                ml.ylabel('u(t,x)')
                # command: grid on
            else:
                ml.xlabel('x')
                ml.ylabel(ml.ml_horzcat('u_', ml.num2str(k), '(t,x)'))
                # command: grid on
            ml.set(gca, FS, fs)
            # command: box on
            titleString = ml.sprintf('N = %i (DoFs = %i), dt = %1.1e, t = %.4f', N, ml.ml_mtimes(nVars, N), dt, 0)
            p = ml.ml_cell_set(p, ml.title(titleString), 2, k)
            ml.drawnow()
        state = pause
        if ml.ml_bool(ml.ml_eq(ml.strcmpi(state, 'on'), 1)):
            ml.disp('Type <space> when ready.')
        shg
        pause
        opts = ml.ml_cell_set(opts, Ylim, 1)
        opts = ml.ml_cell_set(opts, dataplot, 2)
        return ml.ml_return_n(_nargout, p, opts)
