"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinopsphere/updateMovie.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def updateMovie(S: Any = _UNSET, dt: Any = _UNSET, p: Any = _UNSET, opts: Any = _UNSET, t: Any = _UNSET, v: Any = _UNSET, compGrid: Any = _UNSET, plotGrid: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if opts is not _UNSET:
            opts = ml.ml_copy(opts)
        Clim = ml.ml_empty()
        nVars = ml.ml_getfield(S, 'numVars')
        Clim = ml.ml_cell_get(opts, 1)
        dataToPlot = ml.ml_cell_get(opts, 3)
        ll = ml.ml_cell_get(compGrid, 1)
        tt = ml.ml_cell_get(compGrid, 2)
        N = ml.ml_mtimes(2, ml.ml_sub(ml.size(ll, 1), 1))
        lll = ml.ml_cell_get(plotGrid, 1)
        ttt = ml.ml_cell_get(plotGrid, 2)
        Nplot = ml.ml_mtimes(2, ml.ml_sub(ml.size(lll, 1), 1))
        for k in ml.ml_iter(ml.ml_colon(1, nVars)):
            idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(k, 1), N), 1)
            vv = ml.ml_get(dataToPlot, ml.ml_get(v, ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON))
            vv = ml.ml_horzcat(vv, ml.ml_get(vv, ml.ML_COLON, 1))
            vv = ml.ml_vertcat(vv, ml.ml_get(vv, 1, ml.ML_COLON))
            vv = ml.ml_get(vv, ml.ml_horzcat(ml.ml_colon(ml.ml_add(ml.ml_mrdivide(N, 2), 1), N), 1), ml.ML_COLON)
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
                vvv = ml.interp2(ll, tt, vv, lll, ttt, 'spline')
            else:
                vvv = vv
            ml.set(ml.ml_cell_get(p, 1, k), 'cdata', vvv)
            ml.set(ml.ml_getfield(ml.ml_cell_get(p, 1, k), 'Parent'), 'clim', ml.ml_horzcat(ml.ml_get(Clim, ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 1)), ml.ml_get(Clim, ml.ml_add(ml.ml_mtimes(2, ml.ml_sub(k, 1)), 2))))
            titleString = ml.sprintf('n = m = %i (DoFs = %i), dt = %1.1e, t = %.4f', N, ml.ml_mtimes(nVars, ml.ml_mpower(N, 2)), dt, t)
            ml.set(ml.ml_cell_get(p, 2, k), 'String', titleString)
            ml.drawnow()
        opts = ml.ml_cell_set(opts, Clim, 1)
        return opts
