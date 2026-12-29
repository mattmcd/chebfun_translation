"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop3/initializeMovie.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def initializeMovie(S: Any = _UNSET, dt: Any = _UNSET, pref: Any = _UNSET, v: Any = _UNSET, compGrid: Any = _UNSET, plotGrid: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        opts = ml.ml_empty()
        Clim = ml.ml_empty()
        Sx = ml.ml_empty()
        Sy = ml.ml_empty()
        Sz = ml.ml_empty()
        dom = ml.ml_getfield(S, 'domain')
        nVars = ml.ml_getfield(S, 'numVars')
        vscale = ml.max(ml.abs(ml.ml_get(v, ml.ML_COLON)))
        dataplot = ml.str2func(ml.ml_getfield(pref, 'dataplot'))
        xx = ml.ml_cell_get(compGrid, 1)
        yy = ml.ml_cell_get(compGrid, 2)
        zz = ml.ml_cell_get(compGrid, 3)
        N = ml.ml_sub(ml.size(xx, 1), 1)
        xxx = ml.ml_cell_get(plotGrid, 1)
        yyy = ml.ml_cell_get(plotGrid, 2)
        zzz = ml.ml_cell_get(plotGrid, 3)
        Nplot = ml.ml_sub(ml.size(xxx, 1), 1)
        FS = 'fontsize'
        fs = 12
        ttx = trigpts(N, ml.ml_get(dom, ml.ml_colon(1, 2)))
        tty = trigpts(N, ml.ml_get(dom, ml.ml_colon(3, 4)))
        ttz = trigpts(N, ml.ml_get(dom, ml.ml_colon(5, 6)))
        ttx = ml.ml_vertcat(ttx, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(ttx, ml.ml_end(ttx, 0, 1))), ml.ml_get(ttx, ml.ml_sub(ml.ml_end(ttx, 0, 1), 1))))
        tty = ml.ml_vertcat(tty, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(tty, ml.ml_end(tty, 0, 1))), ml.ml_get(tty, ml.ml_sub(ml.ml_end(tty, 0, 1), 1))))
        ttz = ml.ml_vertcat(ttz, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(ttz, ml.ml_end(ttz, 0, 1))), ml.ml_get(ttz, ml.ml_sub(ml.ml_end(ttz, 0, 1), 1))))
        if ml.ml_bool(ml.ml_eq(ml.isempty(ml.ml_getfield(pref, 'slices')), 1)):
            Sx = ml.ml_get(ttx, ml.ml_add(ml.floor(ml.ml_mrdivide(N, 2)), 1))
            Sy = ml.ml_get(tty, ml.ml_add(ml.floor(ml.ml_mrdivide(N, 2)), 1))
            Sz = ml.ml_get(ttz, ml.ml_add(ml.floor(ml.ml_mrdivide(N, 2)), 1))
        else:
            slices = ml.ml_getfield(pref, 'slices')
            Sx = ml.ml_cell_get(slices, 1)
            for k in ml.ml_iter(ml.ml_colon(1, ml.length(Sx))):
                pos = ml.ml_get(Sx, k)
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.abs(ml.ml_sub(ttx, pos)))
                id = _out_1
                Sx = ml.ml_set_cow(Sx, ml.ml_get(ttx, id), k)
            Sy = ml.ml_cell_get(slices, 2)
            for k in ml.ml_iter(ml.ml_colon(1, ml.length(Sy))):
                pos = ml.ml_get(Sy, k)
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.abs(ml.ml_sub(tty, pos)))
                id = _out_1
                Sy = ml.ml_set_cow(Sy, ml.ml_get(tty, id), k)
            Sz = ml.ml_cell_get(slices, 3)
            for k in ml.ml_iter(ml.ml_colon(1, ml.length(Sz))):
                pos = ml.ml_get(Sz, k)
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.abs(ml.ml_sub(ttz, pos)))
                id = _out_1
                Sz = ml.ml_set_cow(Sz, ml.ml_get(ttz, id), k)
        p = ml.cell(2, nVars)
        # command: clf reset
        for k in ml.ml_iter(ml.ml_colon(1, nVars)):
            idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), N), 1)
            vv = ml.ml_get(dataplot, ml.ml_get(v, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON))
            vv = ml.ml_horzcat(vv, ml.ml_get(vv, ml.ML_COLON, 1, ml.ML_COLON))
            vv = ml.ml_vertcat(vv, ml.ml_get(vv, 1, ml.ML_COLON, ml.ML_COLON))
            vv = ml.cat(3, vv, ml.ml_get(vv, ml.ML_COLON, ml.ML_COLON, 1))
            if ml.ml_bool(ml.ml_eq(ml.isempty(ml.ml_getfield(pref, 'Clim')), 1)):
                Clim = ml.ml_set_cow(Clim, ml.ml_sub(ml.min(ml.ml_get(vv, ml.ML_COLON)), ml.ml_mtimes(0.1, vscale)), ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 1))
                Clim = ml.ml_set_cow(Clim, ml.ml_add(ml.max(ml.ml_get(vv, ml.ML_COLON)), ml.ml_mtimes(0.1, vscale)), ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 2))
            else:
                Clim = ml.ml_getfield(pref, 'Clim')
            if ml.ml_bool(ml.ml_gt(Nplot, N)):
                vvv = ml.interp3(xx, yy, zz, vv, xxx, yyy, zzz, 'spline')
            else:
                vvv = vv
            ml.subplot(1, nVars, k)
            p = ml.ml_cell_set(p, ml.ml_dispatch('slice', xxx, yyy, zzz, vvv, Sx, Sy, Sz), 1, k)
            ml.set(ml.ml_cell_get(p, 1, k), 'edgecolor', 'none', 'facecolor', 'interp')
            ax = ml.ml_getfield(ml.ml_cell_get(p, 1, k), 'Parent')
            ml.set(ax, 'clim', ml.ml_horzcat(ml.ml_get(Clim, ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 1)), ml.ml_get(Clim, ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 2))))
            ml.axis(ml.ml_horzcat(ml.ml_get(dom, 1), ml.ml_get(dom, 2), ml.ml_get(dom, 3), ml.ml_get(dom, 4), ml.ml_get(dom, 5), ml.ml_get(dom, 6)))
            colorbar
            ml.colormap(ml.ml_getfield(pref, 'colormap'))
            ml.xlabel('x')
            ml.ylabel('y')
            ml.zlabel('z')
            ml.set(gca, FS, fs)
            # command: box on
            ml.drawnow()
            titleString = ml.sprintf('Nx = Ny = Nz = %i (DoFs = %i), dt = %1.1e, t = %.4f', N, ml.ml_mtimes(nVars, ml.ml_mpower(N, 3)), dt, 0)
            p = ml.ml_cell_set(p, ml.title(titleString), 2, k)
            ml.drawnow()
        state = pause
        if ml.ml_bool(ml.ml_eq(ml.strcmpi(state, 'on'), 1)):
            ml.disp('Type <space> when ready.')
        shg
        pause
        opts = ml.ml_cell_set(opts, Clim, 1)
        opts = ml.ml_cell_set(opts, ml.ml_cell((Sx, Sy, Sz)), 2)
        opts = ml.ml_cell_set(opts, dataplot, 3)
        return ml.ml_return_n(_nargout, p, opts)
