"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop2/initializeMovie.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spinpref2 = LazySymbol('chebfun_nd.translated.spinpref2._class', 'spinpref2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def initializeMovie(S: Any = _UNSET, dt: Any = _UNSET, pref: Any = _UNSET, v: Any = _UNSET, compGrid: Any = _UNSET, plotGrid: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        opts = ml.ml_empty()
        Clim = ml.ml_empty()
        dom = ml.ml_getfield(S, 'domain')
        nVars = ml.ml_getfield(S, 'numVars')
        vscale = ml.max(ml.abs(ml.ml_get(v, ml.ML_COLON)))
        dataplot = ml.str2func(ml.ml_getfield(pref, 'dataplot'))
        xx = ml.ml_cell_get(compGrid, 1)
        yy = ml.ml_cell_get(compGrid, 2)
        N = ml.ml_sub(ml.size(xx, 1), 1)
        xxx = ml.ml_cell_get(plotGrid, 1)
        yyy = ml.ml_cell_get(plotGrid, 2)
        Nplot = ml.ml_sub(ml.size(xxx, 1), 1)
        FS = 'fontsize'
        fs = 12
        viewSpec = ml.ml_getfield(pref, 'view')
        defaultPref = spinpref2()
        defaultView = ml.ml_getfield(defaultPref, 'view')
        while ml.ml_bool(ml.ml_lt(ml.length(viewSpec), ml.ml_mtimes(2, nVars))):
            viewSpec = ml.ml_horzcat(viewSpec, defaultView)
        p = ml.cell(2, nVars)
        # command: clf reset
        for k in ml.ml_iter(ml.ml_colon(1, nVars)):
            idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), N), 1)
            vv = ml.ml_get(dataplot, ml.ml_get(v, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON))
            vv = ml.ml_horzcat(vv, ml.ml_get(vv, ml.ML_COLON, 1))
            vv = ml.ml_vertcat(vv, ml.ml_get(vv, 1, ml.ML_COLON))
            if ml.ml_bool(ml.ml_eq(ml.isempty(ml.ml_getfield(pref, 'Clim')), 1)):
                Clim = ml.ml_set_cow(Clim, ml.ml_sub(ml.min(ml.ml_get(vv, ml.ML_COLON)), ml.ml_mtimes(0.1, vscale)), ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 1))
                Clim = ml.ml_set_cow(Clim, ml.ml_add(ml.max(ml.ml_get(vv, ml.ML_COLON)), ml.ml_mtimes(0.1, vscale)), ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 2))
            else:
                Clim = ml.ml_getfield(pref, 'Clim')
            if ml.ml_bool(ml.ml_gt(Nplot, N)):
                vvv = ml.interp2(xx, yy, vv, xxx, yyy, 'spline')
            else:
                vvv = vv
            ml.subplot(1, nVars, k)
            p = ml.ml_cell_set(p, ml.surf(xxx, yyy, vvv, 'edgecolor', 'none', 'facecolor', 'interp'), 1, k)
            ml.set(ml.ml_getfield(ml.ml_cell_get(p, 1, k), 'Parent'), 'clim', ml.ml_horzcat(ml.ml_get(Clim, ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 1)), ml.ml_get(Clim, ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 2))))
            ml.axis(ml.ml_horzcat(ml.ml_get(dom, 1), ml.ml_get(dom, 2), ml.ml_get(dom, 3), ml.ml_get(dom, 4)))
            ml.view(ml.ml_get(viewSpec, ml.ml_colon(ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 1), ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 2))))
            colorbar
            ml.colormap(ml.ml_getfield(pref, 'colormap'))
            ml.xlabel('x')
            ml.ylabel('y')
            ml.set(gca, FS, fs)
            # command: box on
            titleString = ml.sprintf('Nx = Ny = %i (DoFs = %i), dt = %1.1e, t = %.4f', N, ml.ml_mtimes(nVars, ml.ml_mpower(N, 2)), dt, 0)
            p = ml.ml_cell_set(p, ml.title(titleString), 2, k)
            ml.drawnow()
        state = pause
        if ml.ml_bool(ml.ml_eq(ml.strcmpi(state, 'on'), 1)):
            ml.disp('Type <space> when ready.')
        shg
        pause
        opts = ml.ml_cell_set(opts, Clim, 1)
        opts = ml.ml_cell_set(opts, viewSpec, 2)
        opts = ml.ml_cell_set(opts, dataplot, 3)
        return ml.ml_return_n(_nargout, p, opts)
