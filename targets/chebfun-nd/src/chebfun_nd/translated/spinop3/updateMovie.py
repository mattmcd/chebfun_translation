"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop3/updateMovie.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def updateMovie(S: Any = _UNSET, dt: Any = _UNSET, p: Any = _UNSET, opts: Any = _UNSET, t: Any = _UNSET, v: Any = _UNSET, compGrid: Any = _UNSET, plotGrid: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if opts is not _UNSET:
            opts = ml.ml_copy(opts)
        Clim = ml.ml_empty()
        nVars = ml.ml_getfield(S, 'numVars')
        dom = ml.ml_getfield(S, 'domain')
        Clim = ml.ml_cell_get(opts, 1)
        dataToPlot = ml.ml_cell_get(opts, 3)
        xx = ml.ml_cell_get(compGrid, 1)
        yy = ml.ml_cell_get(compGrid, 2)
        zz = ml.ml_cell_get(compGrid, 3)
        N = ml.ml_sub(ml.size(xx, 1), 1)
        xxx = ml.ml_cell_get(plotGrid, 1)
        yyy = ml.ml_cell_get(plotGrid, 2)
        zzz = ml.ml_cell_get(plotGrid, 3)
        Nplot = ml.ml_sub(ml.size(xxx, 1), 1)
        ttx = trigpts(Nplot, ml.ml_get(dom, ml.ml_colon(1, 2)))
        tty = trigpts(Nplot, ml.ml_get(dom, ml.ml_colon(3, 4)))
        ttz = trigpts(Nplot, ml.ml_get(dom, ml.ml_colon(5, 6)))
        ttx = ml.ml_vertcat(ttx, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(ttx, ml.ml_end(ttx, 0, 1))), ml.ml_get(ttx, ml.ml_sub(ml.ml_end(ttx, 0, 1), 1))))
        tty = ml.ml_vertcat(tty, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(tty, ml.ml_end(tty, 0, 1))), ml.ml_get(tty, ml.ml_sub(ml.ml_end(tty, 0, 1), 1))))
        ttz = ml.ml_vertcat(ttz, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(ttz, ml.ml_end(ttz, 0, 1))), ml.ml_get(ttz, ml.ml_sub(ml.ml_end(ttz, 0, 1), 1))))
        for k in ml.ml_iter(ml.ml_colon(1, nVars)):
            idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), N), 1)
            vv = ml.ml_get(dataToPlot, ml.ml_get(v, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON, ml.ML_COLON))
            vv = ml.ml_horzcat(vv, ml.ml_get(vv, ml.ML_COLON, 1, ml.ML_COLON))
            vv = ml.ml_vertcat(vv, ml.ml_get(vv, 1, ml.ML_COLON, ml.ML_COLON))
            vv = ml.cat(3, vv, ml.ml_get(vv, ml.ML_COLON, ml.ML_COLON, 1))
            if ml.ml_bool(ml.ml_eq(_nargout, 1)):
                minvnew = ml.min(ml.ml_get(vv, ml.ML_COLON))
                maxvnew = ml.max(ml.ml_get(vv, ml.ML_COLON))
                if ml.ml_bool(ml.ml_gt(maxvnew, ml.ml_get(Clim, ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 2)))):
                    vscalenew = ml.max(ml.abs(minvnew), maxvnew)
                    Clim = ml.ml_set_cow(Clim, ml.ml_add(maxvnew, ml.ml_mtimes(0.1, vscalenew)), ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 2))
                if ml.ml_bool(ml.ml_lt(minvnew, ml.ml_get(Clim, ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 1)))):
                    vscalenew = ml.max(ml.abs(minvnew), maxvnew)
                    Clim = ml.ml_set_cow(Clim, ml.ml_sub(minvnew, ml.ml_mtimes(0.1, vscalenew)), ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 1))
            if ml.ml_bool(ml.ml_gt(Nplot, N)):
                vvv = ml.interp3(xx, yy, zz, vv, xxx, yyy, zzz, 'spline')
            else:
                vvv = vv
            for l in ml.ml_iter(ml.ml_colon(1, ml.length(ml.ml_cell_get(p, 1, k)))):
                pkl = ml.ml_get(ml.ml_cell_get(p, 1, k), l)
                Sx = (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(pkl, 'XData', False), 1, 1), ml.ml_get(ml.ml_getfield(pkl, 'XData', False), 1, 2))) and ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(pkl, 'XData', False), 1, 1), ml.ml_get(ml.ml_getfield(pkl, 'XData', False), 2, 1))))) and ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(pkl, 'XData', False), 1, 1), ml.ml_get(ml.ml_getfield(pkl, 'XData', False), 2, 2))))
                Sy = (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(pkl, 'YData', False), 1, 1), ml.ml_get(ml.ml_getfield(pkl, 'YData', False), 1, 2))) and ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(pkl, 'YData', False), 1, 1), ml.ml_get(ml.ml_getfield(pkl, 'YData', False), 2, 1))))) and ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(pkl, 'YData', False), 1, 1), ml.ml_get(ml.ml_getfield(pkl, 'YData', False), 2, 2))))
                Sz = (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(pkl, 'ZData', False), 1, 1), ml.ml_get(ml.ml_getfield(pkl, 'ZData', False), 1, 2))) and ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(pkl, 'ZData', False), 1, 1), ml.ml_get(ml.ml_getfield(pkl, 'ZData', False), 2, 1))))) and ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(pkl, 'ZData', False), 1, 1), ml.ml_get(ml.ml_getfield(pkl, 'ZData', False), 2, 2))))
                if ml.ml_bool(ml.ml_eq(Sx, 1)):
                    pos = ml.ml_getfield(ml.ml_get(ml.ml_cell_get(p, 1, k), l), 'XData')
                    pos = ml.ml_get(pos, 1)
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.abs(ml.ml_sub(ttx, pos)))
                    id = _out_1
                    ml.set(ml.ml_get(ml.ml_cell_get(p, 1, k), l), 'cdata', ml.squeeze(ml.ml_get(vvv, ml.ML_COLON, id, ml.ML_COLON)))
                elif ml.ml_bool(ml.ml_eq(Sy, 1)):
                    pos = ml.ml_getfield(ml.ml_get(ml.ml_cell_get(p, 1, k), l), 'YData')
                    pos = ml.ml_get(pos, 1)
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.abs(ml.ml_sub(tty, pos)))
                    id = _out_1
                    ml.set(ml.ml_get(ml.ml_cell_get(p, 1, k), l), 'cdata', ml.squeeze(ml.ml_get(vvv, id, ml.ML_COLON, ml.ML_COLON)))
                elif ml.ml_bool(ml.ml_eq(Sz, 1)):
                    pos = ml.ml_getfield(ml.ml_get(ml.ml_cell_get(p, 1, k), l), 'ZData')
                    pos = ml.ml_get(pos, 1)
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.abs(ml.ml_sub(ttz, pos)))
                    id = _out_1
                    ml.set(ml.ml_get(ml.ml_cell_get(p, 1, k), l), 'cdata', ml.squeeze(ml.ml_get(vvv, ml.ML_COLON, ml.ML_COLON, id)))
            ax = ml.ml_getfield(ml.ml_cell_get(p, 1, k), 'Parent')
            ml.set(ax, 'clim', ml.ml_horzcat(ml.ml_get(Clim, ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 1)), ml.ml_get(Clim, ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 2))))
            titleString = ml.sprintf('Nx = Ny = Nz = %i (DoFs = %i), dt = %1.1e, t = %.4f', N, ml.ml_mtimes(nVars, ml.ml_mpower(N, 3)), dt, t)
            ml.set(ml.ml_cell_get(p, 2, k), 'String', titleString)
            ml.drawnow()
        opts = ml.ml_cell_set(opts, Clim, 1)
        return opts
