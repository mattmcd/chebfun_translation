"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinopsphere/initializeMovie.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spinprefsphere = LazySymbol('chebfun_nd.translated.spinprefsphere._class', 'spinprefsphere')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def initializeMovie(S: Any = _UNSET, dt: Any = _UNSET, pref: Any = _UNSET, v: Any = _UNSET, compGrid: Any = _UNSET, plotGrid: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        opts = ml.ml_empty()
        Clim = ml.ml_empty()
        nVars = ml.ml_getfield(S, 'numVars')
        vscale = ml.max(ml.abs(ml.ml_get(v, ml.ML_COLON)))
        dataplot = ml.str2func(ml.ml_getfield(pref, 'dataplot'))
        ll = ml.ml_cell_get(compGrid, 1)
        tt = ml.ml_cell_get(compGrid, 2)
        N = ml.ml_mtimes(2, ml.ml_sub(ml.size(ll, 1), 1))
        lll = ml.ml_cell_get(plotGrid, 1)
        ttt = ml.ml_cell_get(plotGrid, 2)
        Nplot = ml.ml_mtimes(2, ml.ml_sub(ml.size(lll, 1), 1))
        FS = 'fontsize'
        fs = 12
        viewSpec = ml.ml_getfield(pref, 'view')
        defaultPref = spinprefsphere()
        defaultView = ml.ml_getfield(defaultPref, 'view')
        while ml.ml_bool(ml.ml_lt(ml.length(viewSpec), ml.ml_mtimes(2, nVars))):
            viewSpec = ml.ml_horzcat(viewSpec, defaultView)
        if ml.ml_bool(ml.ml_eq(ml.strcmpi(ml.ml_getfield(pref, 'grid'), 'on'), 1)):
            gridLineType = 'k-'
            LW = 'linewidth'
            lw = 1
            numGridPtsLam = 12
            numGridPtsTh = 6
            minPlotNum = 200
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.linspace(ml.ml_neg(ml.pi), ml.pi, ml.ml_add(numGridPtsLam, 1)), ml.linspace(0, ml.pi, minPlotNum))
            llgl = _out_0
            ttgl = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.linspace(ml.ml_neg(ml.pi), ml.pi, minPlotNum), ml.linspace(0, ml.pi, ml.ml_add(numGridPtsTh, 1)))
            llgt = _out_0
            ttgt = _out_1
        p = ml.cell(2, nVars)
        # command: clf reset
        for k in ml.ml_iter(ml.ml_colon(1, nVars)):
            idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), N), 1)
            vv = ml.ml_get(dataplot, ml.ml_get(v, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON))
            vv = ml.ml_horzcat(vv, ml.ml_get(vv, ml.ML_COLON, 1))
            vv = ml.ml_vertcat(vv, ml.ml_get(vv, 1, ml.ML_COLON))
            vv = ml.ml_get(vv, ml.ml_horzcat(ml.ml_colon(ml.ml_add(ml.ml_mrdivide(N, 2), 1), N), 1), ml.ML_COLON)
            if ml.ml_bool(ml.ml_eq(ml.isempty(ml.ml_getfield(pref, 'Clim')), 1)):
                Clim = ml.ml_set_cow(Clim, ml.ml_sub(ml.min(ml.ml_get(vv, ml.ML_COLON)), ml.ml_mtimes(0.1, vscale)), ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 1))
                Clim = ml.ml_set_cow(Clim, ml.ml_add(ml.max(ml.ml_get(vv, ml.ML_COLON)), ml.ml_mtimes(0.1, vscale)), ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 2))
            else:
                Clim = ml.ml_getfield(pref, 'Clim')
            if ml.ml_bool(ml.ml_gt(Nplot, N)):
                vvv = ml.interp2(ll, tt, vv, lll, ttt, 'spline')
            else:
                vvv = vv
            ml.subplot(1, nVars, k)
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.sph2cart, lll, ml.ml_sub(ml.ml_mrdivide(ml.pi, 2), ttt), ml.ones(ml.size(lll)))
            xxx = _out_0
            yyy = _out_1
            zzz = _out_2
            p = ml.ml_cell_set(p, ml.surf(xxx, yyy, zzz, vvv, 'edgecolor', 'none', 'facecolor', 'interp'), 1, k)
            ml.set(ml.ml_getfield(ml.ml_cell_get(p, 1, k), 'Parent'), 'clim', ml.ml_horzcat(ml.ml_get(Clim, ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 1)), ml.ml_get(Clim, ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 2))))
            # command: axis equal
            # command: axis off
            ml.view(ml.ml_get(viewSpec, ml.ml_colon(ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 1), ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 2))))
            colorbar
            ml.colormap(ml.ml_getfield(pref, 'colormap'))
            ml.set(gca, 'xtick', ml.ml_horzcat(ml.ml_neg(1), 0, 1), 'ytick', ml.ml_horzcat(ml.ml_neg(1), 0, 1), 'ztick', ml.ml_horzcat(ml.ml_neg(1), 0, 1))
            ml.xlabel('x')
            ml.ylabel('y')
            ml.zlabel('z')
            ml.set(gca, FS, fs)
            # command: box on
            if ml.ml_bool(ml.ml_eq(ml.strcmpi(ml.ml_getfield(pref, 'grid'), 'on'), 1)):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.sph2cart, llgl, ml.ml_sub(ml.ml_mrdivide(ml.pi, 2), ttgl), ml.ml_add(1, ml.ml_mtimes(0, llgl)))
                xxg = _out_0
                yyg = _out_1
                zzg = _out_2
                # command: hold on
                ml.plot3(xxg, yyg, zzg, gridLineType, LW, lw)
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.sph2cart, llgt, ml.ml_sub(ml.ml_mrdivide(ml.pi, 2), ttgt), ml.ml_add(1, ml.ml_mtimes(0, llgt)))
                xxg = _out_0
                yyg = _out_1
                zzg = _out_2
                ml.plot3(ml.ml_ctranspose(xxg), ml.ml_ctranspose(yyg), ml.ml_ctranspose(zzg), gridLineType, LW, lw)
            titleString = ml.sprintf('n = m = %i (DoFs = %i), dt = %1.1e, t = %.4f', N, ml.ml_mtimes(nVars, ml.ml_mpower(N, 2)), dt, 0)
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
