"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/spincomp.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
spinoperator = LazySymbol('chebfun_nd.translated.spinoperator._class', 'spinoperator')
spinpref = LazySymbol('chebfun_nd.translated.spinpref._class', 'spinpref')
spinpref2 = LazySymbol('chebfun_nd.translated.spinpref2._class', 'spinpref2')
spinpref3 = LazySymbol('chebfun_nd.translated.spinpref3._class', 'spinpref3')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def spincomp(S: Any = _UNSET, N: Any = _UNSET, dt: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        err = ml.ml_empty()
        time = ml.ml_empty()
        labels = ml.ml_empty()
        prefu = ml.ml_empty()
        temp = ml.ml_empty()
        schemes = ml.ml_getfield(pref, 'scheme')
        nSchemes = ml.length(schemes)
        timesteps = dt
        nTimesteps = ml.length(timesteps)
        u0 = ml.ml_getfield(S, 'init')
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.isa(u0, 'chebfun'), 1)) or ml.ml_bool(ml.ml_eq(ml.isa(u0, 'chebfun2'), 1)))) or ml.ml_bool(ml.ml_eq(ml.isa(u0, 'chebfun3'), 1)))):
            u0 = chebmatrix(u0)
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.isa(u0, 'chebfun2v'), 1)) or ml.ml_bool(ml.ml_eq(ml.isa(u0, 'chebfun3v'), 1)))):
            temp = chebmatrix(ml.ml_get(u0, 1))
            for k in ml.ml_iter(ml.ml_colon(2, ml.size(u0, 1))):
                temp = ml.ml_set_cow(temp, ml.ml_get(u0, k), k, 1)
            u0 = temp
        nVars = ml.length(u0)
        dom = ml.ml_getfield(ml.ml_cell_get(u0, 1), 'domain')
        xx = trigpts(32, dom)
        if ml.ml_bool(ml.ml_eq(ml.isa(ml.ml_cell_get(u0, 1), 'chebfun'), 1)):
            dim = 1
        elif ml.ml_bool(ml.ml_eq(ml.isa(ml.ml_cell_get(u0, 1), 'chebfun2'), 1)):
            dim = 2
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, xx)
            xx = _out_0
            yy = _out_1
        elif ml.ml_bool(ml.ml_eq(ml.isa(ml.ml_cell_get(u0, 1), 'chebfun3'), 1)):
            dim = 3
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.meshgrid, xx)
            xx = _out_0
            yy = _out_1
            zz = _out_2
        if ml.ml_bool(ml.ml_eq(ml.isa(pref, 'spinpref'), 1)):
            prefu = spinpref()
        elif ml.ml_bool(ml.ml_eq(ml.isa(pref, 'spinpref2'), 1)):
            prefu = spinpref2()
        elif ml.ml_bool(ml.ml_eq(ml.isa(pref, 'spinpref3'), 1)):
            prefu = spinpref3()
        prefu = ml.ml_setfield(prefu, 'scheme', 'pecec736')
        prefu = ml.ml_setfield(prefu, 'plot', 'off')
        prefu = ml.ml_setfield(prefu, 'M', ml.ml_getfield(pref, 'M'))
        uexact = spinoperator.solvepde(S, N, ml.ml_mrdivide(ml.min(timesteps), 2), prefu)
        if ml.ml_bool(ml.ml_eq(ml.isa(uexact, 'chebmatrix'), 0)):
            uexact = chebmatrix(uexact)
        scale = 0
        for i in ml.ml_iter(ml.ml_colon(1, nVars)):
            if ml.ml_bool(ml.ml_eq(dim, 1)):
                scale = ml.max(scale, ml.max(ml.abs(ml.ml_get(ml.ml_cell_get(uexact, i), xx))))
            elif ml.ml_bool(ml.ml_eq(dim, 2)):
                scale = ml.max(scale, ml.max(ml.max(ml.abs(ml.ml_get(ml.ml_cell_get(uexact, i), xx, yy)))))
            elif ml.ml_bool(ml.ml_eq(dim, 3)):
                scale = ml.max(scale, ml.max(ml.max(ml.max(ml.abs(ml.ml_get(ml.ml_cell_get(uexact, i), xx, yy, zz))))))
        err = ml.zeros(nTimesteps, nSchemes)
        time = ml.zeros(nTimesteps, nSchemes)
        for k in ml.ml_iter(ml.ml_colon(1, nTimesteps)):
            for l in ml.ml_iter(ml.ml_colon(1, nSchemes)):
                prefu = ml.ml_setfield(prefu, 'scheme', ml.ml_cell_get(schemes, l))
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, spinoperator.solvepde, S, N, ml.ml_get(timesteps, k), prefu)
                u = _out_0
                t = _out_2
                time = ml.ml_set_cow(time, t, k, l)
                if ml.ml_bool(ml.ml_eq(ml.isa(u, 'chebmatrix'), 0)):
                    u = chebmatrix(u)
                isNan = isNanTest(u, dim)
                if ml.ml_bool(ml.ml_eq(isNan, 1)):
                    err = ml.ml_set_cow(err, ml.NaN, k, l)
                else:
                    for i in ml.ml_iter(ml.ml_colon(1, nVars)):
                        if ml.ml_bool(ml.ml_eq(dim, 1)):
                            temp = ml.abs(ml.ml_sub(ml.ml_get(ml.ml_cell_get(u, i), xx), ml.ml_get(ml.ml_cell_get(uexact, i), xx)))
                        elif ml.ml_bool(ml.ml_eq(dim, 2)):
                            temp = ml.abs(ml.ml_sub(ml.ml_get(ml.ml_cell_get(u, i), xx, yy), ml.ml_get(ml.ml_cell_get(uexact, i), xx, yy)))
                        elif ml.ml_bool(ml.ml_eq(dim, 3)):
                            temp = ml.abs(ml.ml_sub(ml.ml_get(ml.ml_cell_get(u, i), xx, yy, zz), ml.ml_get(ml.ml_cell_get(uexact, i), xx, yy, zz)))
                        temp = ml.max(ml.ml_get(temp, ml.ML_COLON))
                        err = ml.ml_set_cow(err, ml.max(ml.ml_get(err, k, l), temp), k, l)
        err = ml.ml_mrdivide(err, scale)
        tspan = ml.ml_getfield(S, 'tspan')
        TF = ml.ml_get(tspan, ml.ml_end(tspan, 0, 1))
        timesteps = ml.ml_mrdivide(timesteps, TF)
        figure
        ml.subplot(1, 2, 1)
        labels = ml.cell(nSchemes, 1)
        for l in ml.ml_iter(ml.ml_colon(1, nSchemes)):
            labels = ml.ml_cell_set(labels, ml.ml_cell_get(schemes, l), l)
            if ml.ml_bool(ml.ml_gt(l, 1)):
                # command: hold on
                pass
            if ml.ml_bool(ml.ml_lt(l, 8)):
                ml.loglog(timesteps, ml.ml_get(err, ml.ML_COLON, l), '.-', 'linewidth', 2, 'markersize', 30)
            elif ml.ml_bool(ml.ml_lt(l, 15)):
                ml.loglog(timesteps, ml.ml_get(err, ml.ML_COLON, l), 'x-', 'linewidth', 2, 'markersize', 10)
            else:
                ml.loglog(timesteps, ml.ml_get(err, ml.ML_COLON, l), 'o-', 'linewidth', 2, 'markersize', 10)
        left = ml.ml_mpower(10, ml.floor(ml.log10(ml.min(timesteps))))
        right = ml.ml_mpower(10, ml.ceil(ml.log10(ml.max(timesteps))))
        down = ml.max(ml.min(1e-10, ml.ml_mpower(10, ml.floor(ml.log10(ml.min(ml.ml_get(err, ml.ML_COLON)))))), 1e-12)
        up = ml.min(ml.max(1e0, ml.ml_mpower(10, ml.ceil(ml.log10(ml.max(ml.ml_get(err, ml.ML_COLON)))))), 1e2)
        ml.set(gca, 'fontsize', 16)
        ml.axis(ml.ml_horzcat(left, right, down, up))
        ml.xlabel('Relative time-step')
        ml.ylabel(ml.sprintf('Relative error at t = %.3f', TF))
        ml.legend(labels, 'Location', 'NorthWest')
        ml.subplot(1, 2, 2)
        for l in ml.ml_iter(ml.ml_colon(1, nSchemes)):
            if ml.ml_bool(ml.ml_gt(l, 1)):
                # command: hold on
                pass
            if ml.ml_bool(ml.ml_lt(l, 8)):
                ml.loglog(ml.ml_get(time, ml.ML_COLON, l), ml.ml_get(err, ml.ML_COLON, l), '.-', 'linewidth', 2, 'markersize', 30)
            elif ml.ml_bool(ml.ml_lt(l, 15)):
                ml.loglog(ml.ml_get(time, ml.ML_COLON, l), ml.ml_get(err, ml.ML_COLON, l), 'x-', 'linewidth', 2, 'markersize', 10)
            else:
                ml.loglog(ml.ml_get(time, ml.ML_COLON, l), ml.ml_get(err, ml.ML_COLON, l), 'o-', 'linewidth', 2, 'markersize', 10)
        left = ml.ml_mpower(10, ml.floor(ml.log10(ml.min(ml.min(time)))))
        right = ml.ml_mpower(10, ml.ceil(ml.log10(ml.max(ml.max(time)))))
        ml.set(gca, 'fontsize', 16)
        ml.axis(ml.ml_horzcat(left, right, down, up))
        ml.xlabel('Computer time (s)')
        ml.ylabel(ml.sprintf('Relative error at t = %.3f', TF))
        ml.legend(labels, 'Location', 'NorthEast')
        return ml.ml_return_n(_nargout, err, time)

def isNanTest(u: Any = _UNSET, dim: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    B = ml.ml_getfield(u, 'blocks')
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        out = ml.any(ml.cell2mat(ml.cellfun(ml.ml_anon((lambda C: ml.isnan(C)), '@(C)isnan(C)'), B, 'UniformOutput', 0)))
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        out = ml.any(ml.cell2mat(ml.cellfun(ml.ml_anon((lambda C: ml.isnan(ml.ml_getfield(C, 'cols'))), '@(C)isnan(C.cols)'), B, 'UniformOutput', 0)))
        out = (ml.ml_bool(out) or ml.ml_bool(ml.any(ml.cell2mat(ml.cellfun(ml.ml_anon((lambda C: ml.isnan(ml.ml_getfield(C, 'rows'))), '@(C)isnan(C.rows)'), B, 'UniformOutput', 0)))))
    elif ml.ml_bool(ml.ml_eq(dim, 3)):
        out = ml.any(ml.cell2mat(ml.cellfun(ml.ml_anon((lambda C: ml.isnan(ml.ml_getfield(C, 'cols'))), '@(C)isnan(C.cols)'), B, 'UniformOutput', 0)))
        out = (ml.ml_bool(out) or ml.ml_bool(ml.any(ml.cell2mat(ml.cellfun(ml.ml_anon((lambda C: ml.isnan(ml.ml_getfield(C, 'rows'))), '@(C)isnan(C.rows)'), B, 'UniformOutput', 0)))))
        out = (ml.ml_bool(out) or ml.ml_bool(ml.any(ml.cell2mat(ml.cellfun(ml.ml_anon((lambda C: ml.isnan(ml.ml_getfield(C, 'tubes'))), '@(C)isnan(C.tubes)'), B, 'UniformOutput', 0)))))
    return out
