"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def roots(F: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (F,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        max_degree = 200
        if ml.ml_bool(ml.isempty(F)):
            varargout = ml.ml_cell((ml.ml_empty(),))
            return ml.ml_unpack_varargout(varargout, _nargout)
        f = ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1)
        g = ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
        nf = _out_0
        mf = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, g)
        ng = _out_0
        mg = _out_1
        dd = ml.max(ml.ml_horzcat(mf, nf, mg, ng))
        validArgs = ml.ml_cell(('ms', 'marchingsquares', 'resultant'))
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 1)) and ml.ml_bool(ml.ml_not(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 1), validArgs)))))):
            ml.error('CHEBFUN:CHEBFUN2V:roots:badInput', 'Unrecognised optional argument.')
        if ml.ml_bool(ml.isempty(varargin)):
            if ml.ml_bool(ml.ml_le(dd, max_degree)):
                _out_0, _out_1 = ml.ml_call_nargout(2, roots_resultant, F)
                xroots = _out_0
                yroots = _out_1
            else:
                _out_0, _out_1 = ml.ml_call_nargout(2, roots_marchingSquares, F)
                xroots = _out_0
                yroots = _out_1
                xroots = ml.ml_transpose(xroots)
                yroots = ml.ml_transpose(yroots)
        elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'resultant')):
            _out_0, _out_1 = ml.ml_call_nargout(2, roots_resultant, F)
            xroots = _out_0
            yroots = _out_1
        elif ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(varargin, 1), ml.ml_cell(('ms', 'marchingsquares'))))):
            _out_0, _out_1 = ml.ml_call_nargout(2, roots_marchingSquares, F)
            xroots = _out_0
            yroots = _out_1
            xroots = ml.ml_transpose(xroots)
            yroots = ml.ml_transpose(yroots)
        else:
            ml.error('CHEBFUN2V:ROOTS:METHOD', 'Unknown rootfinding method.')
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell_set(varargout, ml.ml_transpose(ml.ml_vertcat(xroots, yroots)), 1)
        else:
            varargout = ml.ml_cell((xroots, yroots))
        return ml.ml_unpack_varargout(varargout, _nargout)

def roots_resultant(F: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        xroots = ml.ml_empty()
        yroots = ml.ml_empty()
        res = ml.ml_empty()
        xx = ml.ml_empty()
        yy = ml.ml_empty()
        f = ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1)
        g = ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2)
        rect = ml.ml_getfield(f, 'domain')
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
        nf = _out_0
        mf = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, g)
        ng = _out_0
        mg = _out_1
        dd = ml.max(ml.ml_horzcat(mf, nf, mg, ng))
        max_degree = ml.min(16, dd)
        reg_tol = 1e-15
        domain_overlook = 1e-10
        donewton = 0
        multitol = ml.sqrt(ml.eps)
        xwid = ml.ml_mrdivide(ml.diff(ml.ml_get(rect, ml.ml_colon(1, 2))), 2)
        ywid = ml.ml_mrdivide(ml.diff(ml.ml_get(rect, ml.ml_colon(3, 4))), 2)
        xmax = ml.ml_add(ml.ml_get(rect, 2), ml.ml_mtimes(xwid, domain_overlook))
        xmin = ml.ml_sub(ml.ml_get(rect, 1), ml.ml_mtimes(xwid, domain_overlook))
        ymax = ml.ml_add(ml.ml_get(rect, 4), ml.ml_mtimes(ywid, domain_overlook))
        ymin = ml.ml_sub(ml.ml_get(rect, 3), ml.ml_mtimes(ywid, domain_overlook))
        subdividestop = ml.ml_mtimes(2, ml.ml_mpower(ml.ml_mrdivide(1, 2), ml.ml_mrdivide(ml.ml_sub(ml.log(16), ml.log(dd)), ml.log(0.79))))
        subdividestop = ml.min(subdividestop, ml.ml_mrdivide(1, 4))
        f = ml.ml_mrdivide(f, ml.abs(ml.ml_get(ml.ml_getfield(f, 'pivotValues', False), 1)))
        g = ml.ml_mrdivide(g, ml.abs(ml.ml_get(ml.ml_getfield(g, 'pivotValues', False), 1)))
        _out_0, _out_1 = ml.ml_call_nargout(2, subrootsreptwo, f, g, xmin, xmax, ymin, ymax, xwid, ywid, reg_tol, max_degree, subdividestop)
        xroots = _out_0
        yroots = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'gradient', chebfun2(f, rect))
        fx = _out_0
        fy = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'gradient', chebfun2(g, rect))
        gx = _out_0
        gy = _out_1
        F = ml.ml_dispatch('chebcoeffs2', f)
        G = ml.ml_dispatch('chebcoeffs2', g)
        F = ml.rot90(F, ml.ml_neg(2))
        G = ml.rot90(G, ml.ml_neg(2))
        xpts = ml.linspace(xmin, xmax, ml.ml_mtimes(2, ml.max(ml.size(F, 2), ml.size(G, 2))))
        ypts = ml.linspace(ymin, ymax, ml.ml_mtimes(2, ml.max(ml.size(F, 1), ml.size(G, 1))))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, xpts, ypts)
        xx = _out_0
        yy = _out_1
        FX = ml.ml_get(fx, xx, yy)
        FY = ml.ml_get(fy, xx, yy)
        GY = ml.ml_get(gy, xx, yy)
        GX = ml.ml_get(gx, xx, yy)
        FG = ml.abs(ml.ml_sub(ml.ml_times(FX, GY), ml.ml_times(FY, GX)))
        FpG = ml.ml_add(ml.abs(ml.ml_get(f, xx, yy)), ml.abs(ml.ml_get(g, xx, yy)))
        FGG = ml.ml_and(ml.ml_lt(ml.log10(ml.ml_add(FpG, ml.eps)), ml.ml_neg(6)), ml.ml_lt(ml.log10(ml.ml_add(ml.ml_mrdivide(FG, ml.max(ml.max(FG))), ml.eps)), ml.ml_neg(12)))
        if ml.ml_bool(ml.ml_gt(ml.sum(ml.sum(FGG)), 0)):
            xx = ml.zeros(1, ml.ml_mtimes(ml.size(FGG, 1), ml.size(FGG, 2)))
            yy = xx
            ip = 1
            for i in ml.ml_iter(ml.ml_colon(1, ml.size(FGG, 1))):
                for j in ml.ml_iter(ml.ml_colon(1, ml.size(FGG, 2))):
                    if ml.ml_bool(ml.ml_eq(ml.ml_get(FGG, i, j), 1)):
                        s = ml.svd(ml.ml_vertcat(ml.ml_horzcat(ml.ml_get(FX, i, j), ml.ml_get(FY, i, j)), ml.ml_horzcat(ml.ml_get(GX, i, j), ml.ml_get(GY, i, j))))
                        Jacobs = ml.ml_rdivide(1, ml.ml_get(s, ml.ml_end(s, 0, 1)))
                        if ml.ml_bool(ml.ml_lt(Jacobs, 1e15)):
                            xx = ml.ml_set_cow(xx, ml.ml_get(xpts, j), ip)
                            yy = ml.ml_set_cow(yy, ml.ml_get(ypts, i), ip)
                            ip = ml.ml_add(ip, 1)
            xdis = ml.ml_sub(ml.ml_get(xpts, 2), ml.ml_get(xpts, 1))
            ydis = ml.ml_sub(ml.ml_get(ypts, 2), ml.ml_get(ypts, 1))
            xx = ml.ml_get(xx, ml.ml_colon(1, ml.ml_sub(ip, 1)))
            yy = ml.ml_get(yy, ml.ml_colon(1, ml.ml_sub(ip, 1)))
            m = blockingxy(xx, yy, ml.ml_mtimes(ml.max(xdis, ydis), 1.1))
            for i in ml.ml_iter(ml.ml_colon(1, ml.max(m))):
                xnow = ml.ml_get(xx, ml.ml_eq(m, i))
                ynow = ml.ml_get(yy, ml.ml_eq(m, i))
                _out_0, _out_1 = ml.ml_call_nargout(2, subrootsreptwo, f, g, ml.ml_sub(ml.min(xnow), xdis), ml.ml_add(ml.max(xnow), xdis), ml.ml_sub(ml.min(ynow), ydis), ml.ml_add(ml.max(ynow), ydis), xwid, ywid, reg_tol, max_degree)
                xt = _out_0
                yt = _out_1
                xroots = ml.ml_horzcat(xroots, xt)
                yroots = ml.ml_horzcat(yroots, yt)
        tolblock = ml.ml_mtimes(xwid, ml.min(3e-3, ml.ml_mrdivide(1, ml.ml_mtimes(10, dd))))
        m = blockingxy(xroots, yroots, tolblock)
        z = ml.ml_add(xroots, ml.ml_mtimes(1j, yroots))
        xroots = ml.ml_empty()
        yroots = ml.ml_empty()
        tolbdefault = ml.min(ml.ml_mtimes(ml.ml_mtimes(5, xwid), ml.sqrt(multitol)), tolblock)
        for i in ml.ml_iter(ml.ml_colon(1, ml.max(m))):
            znow = ml.ml_get(z, ml.ml_eq(m, i))
            xnow = ml.real(znow)
            ynow = ml.imag(znow)
            J = ml.ml_vertcat(ml.ml_horzcat(ml.ml_get(fx, ml.mean(xnow), ml.mean(ynow)), ml.ml_get(fy, ml.mean(xnow), ml.mean(ynow))), ml.ml_horzcat(ml.ml_get(gx, ml.mean(xnow), ml.mean(ynow)), ml.ml_get(gy, ml.mean(xnow), ml.mean(ynow))))
            s = ml.svd(J)
            Jacobs = ml.ml_rdivide(1, ml.ml_get(s, ml.ml_end(s, 0, 1)))
            Jacobsbez = ml.ml_mrdivide(1, ml.abs(ml.det(J)))
            tolb = ml.max(tolbdefault, ml.ml_mtimes(ml.ml_mtimes(ml.eps, 100), Jacobsbez))
            tolb = ml.min(tolb, ml.ml_mtimes(xwid, 1e-2))
            _out_0, _out_1 = ml.ml_call_nargout(2, subrootsreptwo, f, g, ml.ml_sub(ml.min(xnow), tolb), ml.ml_add(ml.max(xnow), tolb), ml.ml_sub(ml.min(ynow), tolb), ml.ml_add(ml.max(ynow), tolb), xwid, ywid, 0, max_degree)
            xrootsnow = _out_0
            yrootsnow = _out_1
            xxx = ml.ml_empty()
            yyy = ml.ml_empty()
            if ml.ml_bool(ml.ml_ge(ml.length(xrootsnow), 1)):
                if ml.ml_bool(ml.ml_lt(Jacobs, 1e10)):
                    tolbb = ml.max(ml.ml_mtimes(xwid, multitol), ml.ml_mtimes(ml.ml_mtimes(Jacobs, 1000), ml.eps))
                    for j in ml.ml_iter(ml.ml_colon(1, ml.length(xrootsnow))):
                        _out_0, _out_1 = ml.ml_call_nargout(2, subrootsreptwo, f, g, ml.ml_sub(ml.min(ml.ml_get(xrootsnow, j)), tolbb), ml.ml_add(ml.max(ml.ml_get(xrootsnow, j)), tolbb), ml.ml_sub(ml.min(ml.ml_get(yrootsnow, j)), tolbb), ml.ml_add(ml.max(ml.ml_get(yrootsnow, j)), tolbb), xwid, ywid, 0, ml.ml_mrdivide(max_degree, 2))
                        xx = _out_0
                        yy = _out_1
                        xxx = ml.ml_horzcat(xxx, xx)
                        yyy = ml.ml_horzcat(yyy, yy)
                else:
                    xxx = xrootsnow
                    yyy = yrootsnow
            xroots = ml.ml_horzcat(xroots, xxx)
            yroots = ml.ml_horzcat(yroots, yyy)
        xrootsnow = ml.ml_empty()
        yrootsnow = ml.ml_empty()
        mm = blockingxy(xroots, yroots, ml.min(ml.ml_mtimes(ml.ml_mtimes(xwid, ml.sqrt(ml.eps)), 10)))
        for ii in ml.ml_iter(ml.ml_colon(1, ml.max(mm))):
            xtmp = ml.ml_get(xroots, ml.ml_eq(mm, ii))
            ytmp = ml.ml_get(yroots, ml.ml_eq(mm, ii))
            res = ml.zeros(1, ml.length(xtmp))
            for ij in ml.ml_iter(ml.ml_colon(1, ml.length(xtmp))):
                res = ml.ml_set_cow(res, ml.norm(ml.ml_horzcat(ml.feval(f, ml.ml_get(xtmp, ij), ml.ml_get(ytmp, ij)), ml.feval(g, ml.ml_get(xtmp, ij), ml.ml_get(ytmp, ij)))), ij)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, res)
            mres = _out_0
            IX = _out_1
            if ml.ml_bool(ml.ml_lt(ml.min(mres), 1e-10)):
                xrootsnow = ml.ml_horzcat(xrootsnow, ml.ml_get(xtmp, IX))
                yrootsnow = ml.ml_horzcat(yrootsnow, ml.ml_get(ytmp, IX))
        xroots = xrootsnow
        yroots = yrootsnow
        if ml.ml_bool(donewton):
            _out_0, _out_1 = ml.ml_call_nargout(2, newtonupdate, f, g, xroots, yroots)
            xroots = _out_0
            yroots = _out_1
        xmax = ml.ml_sub(xmax, ml.ml_mtimes(xwid, domain_overlook))
        xmin = ml.ml_add(xmin, ml.ml_mtimes(xwid, domain_overlook))
        ymax = ml.ml_sub(ymax, ml.ml_mtimes(ywid, domain_overlook))
        ymin = ml.ml_add(ymin, ml.ml_mtimes(ywid, domain_overlook))
        ii = ml.find(ml.ml_and(ml.ml_and(ml.ml_and(ml.ml_lt(xroots, ml.ml_add(xmax, ml.ml_mtimes(xwid, 1e-15))), ml.ml_gt(xroots, ml.ml_sub(xmin, ml.ml_mtimes(xwid, 1e-15)))), ml.ml_lt(yroots, ml.ml_add(ymax, ml.ml_mtimes(ywid, 1e-15)))), ml.ml_gt(yroots, ml.ml_sub(ymin, ml.ml_mtimes(ywid, 1e-15)))))
        xroots = ml.ml_get(xroots, ii)
        yroots = ml.ml_get(yroots, ii)
        for i in ml.ml_iter(ml.ml_colon(1, ml.length(xroots))):
            if ml.ml_bool(ml.ml_gt(ml.ml_get(xroots, i), xmax)):
                xroots = ml.ml_set_cow(xroots, xmax, i)
            if ml.ml_bool(ml.ml_lt(ml.ml_get(xroots, i), xmin)):
                xroots = ml.ml_set_cow(xroots, xmin, i)
            if ml.ml_bool(ml.ml_gt(ml.ml_get(yroots, i), ymax)):
                yroots = ml.ml_set_cow(yroots, ymax, i)
            if ml.ml_bool(ml.ml_lt(ml.ml_get(yroots, i), ymin)):
                yroots = ml.ml_set_cow(yroots, ymin, i)
        return ml.ml_return_n(_nargout, xroots, yroots)

def subrootsreptwo(f: Any = _UNSET, g: Any = _UNSET, xmin: Any = _UNSET, xmax: Any = _UNSET, ymin: Any = _UNSET, ymax: Any = _UNSET, xwid: Any = _UNSET, ywid: Any = _UNSET, tolreg: Any = _UNSET, maxd: Any = _UNSET, subdividestop: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        xroots = ml.ml_empty()
        yroots = ml.ml_empty()
        xroots = ml.ml_empty()
        yroots = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(xmin, xmax)) or ml.ml_bool(ml.ml_eq(ymin, ymax)))):
            return ml.ml_return_n(_nargout, xroots, yroots)
        approx_tol = 1e-13
        magicnum = 0.004849834917525
        honournum = ml.ml_neg(0.0005194318842611)
        if ml.ml_bool(ml.ml_eq(ml.exist('subdividestop', 'var'), 0)):
            subdividestop = 0.008
        ff = cheb2(f, ml.ml_horzcat(xmin, xmax, ymin, ymax), approx_tol, ml.ml_add(maxd, 2))
        gg = cheb2(g, ml.ml_horzcat(xmin, xmax, ymin, ymax), approx_tol, ml.ml_add(maxd, 2))
        fcoef = ml.ml_getfield(ff, 'coeffs')
        gcoef = ml.ml_getfield(gg, 'coeffs')
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.ml_sub(xmax, xmin), ml.ml_mtimes(xwid, subdividestop))) or ml.ml_bool(ml.ml_gt(ml.ml_sub(ymax, ymin), ml.ml_mtimes(ywid, subdividestop))))):
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.size(fcoef, 1), maxd)) and ml.ml_bool(ml.ml_gt(ml.size(fcoef, 2), maxd)))) or ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.size(gcoef, 1), maxd)) and ml.ml_bool(ml.ml_gt(ml.size(gcoef, 2), maxd)))))):
                xmed = ml.ml_sub(ml.ml_mrdivide(ml.ml_add(xmax, xmin), 2), ml.ml_mrdivide(ml.ml_mtimes(magicnum, ml.ml_sub(xmax, xmin)), 2))
                ymed = ml.ml_sub(ml.ml_mrdivide(ml.ml_add(ymin, ymax), 2), ml.ml_mrdivide(ml.ml_mtimes(honournum, ml.ml_sub(ymax, ymin)), 2))
                _out_0, _out_1 = ml.ml_call_nargout(2, subrootsreptwo, f, g, xmin, xmed, ymin, ymed, xwid, ywid, tolreg, maxd, subdividestop)
                xroots1 = _out_0
                yroots1 = _out_1
                _out_0, _out_1 = ml.ml_call_nargout(2, subrootsreptwo, f, g, xmed, xmax, ymin, ymed, xwid, ywid, tolreg, maxd, subdividestop)
                xroots12 = _out_0
                yroots12 = _out_1
                _out_0, _out_1 = ml.ml_call_nargout(2, subrootsreptwo, f, g, xmin, xmed, ymed, ymax, xwid, ywid, tolreg, maxd, subdividestop)
                xroots2 = _out_0
                yroots2 = _out_1
                _out_0, _out_1 = ml.ml_call_nargout(2, subrootsreptwo, f, g, xmed, xmax, ymed, ymax, xwid, ywid, tolreg, maxd, subdividestop)
                xroots22 = _out_0
                yroots22 = _out_1
                xroots = ml.ml_horzcat(xroots, xroots1, xroots2, xroots12, xroots22)
                yroots = ml.ml_horzcat(yroots, yroots1, yroots2, yroots12, yroots22)
                return ml.ml_return_n(_nargout, xroots, yroots)
            elif ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.size(fcoef, 1), maxd)) or ml.ml_bool(ml.ml_gt(ml.size(gcoef, 1), maxd)))):
                ymed = ml.ml_sub(ml.ml_mrdivide(ml.ml_add(ymin, ymax), 2), ml.ml_mrdivide(ml.ml_mtimes(magicnum, ml.ml_sub(ymax, ymin)), 2))
                _out_0, _out_1 = ml.ml_call_nargout(2, subrootsreptwo, f, g, xmin, xmax, ymin, ymed, xwid, ywid, tolreg, maxd, subdividestop)
                xroots1 = _out_0
                yroots1 = _out_1
                _out_0, _out_1 = ml.ml_call_nargout(2, subrootsreptwo, f, g, xmin, xmax, ymed, ymax, xwid, ywid, tolreg, maxd, subdividestop)
                xroots12 = _out_0
                yroots12 = _out_1
                xroots = ml.ml_horzcat(xroots, xroots1, xroots12)
                yroots = ml.ml_horzcat(yroots, yroots1, yroots12)
                return ml.ml_return_n(_nargout, xroots, yroots)
            elif ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.size(fcoef, 2), maxd)) or ml.ml_bool(ml.ml_gt(ml.size(gcoef, 2), maxd)))):
                xmed = ml.ml_sub(ml.ml_mrdivide(ml.ml_add(xmax, xmin), 2), ml.ml_mrdivide(ml.ml_mtimes(honournum, ml.ml_sub(xmax, xmin)), 2))
                _out_0, _out_1 = ml.ml_call_nargout(2, subrootsreptwo, f, g, xmin, xmed, ymin, ymax, xwid, ywid, tolreg, maxd, subdividestop)
                xroots1 = _out_0
                yroots1 = _out_1
                _out_0, _out_1 = ml.ml_call_nargout(2, subrootsreptwo, f, g, xmed, xmax, ymin, ymax, xwid, ywid, tolreg, maxd, subdividestop)
                xroots12 = _out_0
                yroots12 = _out_1
                xroots = ml.ml_horzcat(xroots, xroots1, xroots12)
                yroots = ml.ml_horzcat(yroots, yroots1, yroots12)
                return ml.ml_return_n(_nargout, xroots, yroots)
        else:
            ff = cheb2(f, ml.ml_horzcat(xmin, xmax, ymin, ymax), approx_tol, ml.round(ml.ml_mtimes(1.5, maxd)))
            gg = cheb2(g, ml.ml_horzcat(xmin, xmax, ymin, ymax), approx_tol, ml.round(ml.ml_mtimes(1.5, maxd)))
        F = ml.ml_getfield(ff, 'coeffs')
        G = ml.ml_getfield(gg, 'coeffs')
        if ml.ml_bool(ml.isempty(F)):
            F = 0
        if ml.ml_bool(ml.isempty(G)):
            G = 0
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.ml_mtimes(ml.ml_sub(2, ml.ml_mtimes(ml.eps, 10)), ml.abs(ml.ml_get(F, ml.ml_end(F, 0, 2), ml.ml_end(F, 1, 2)))), ml.sum(ml.sum(ml.abs(F))))) or ml.ml_bool(ml.ml_gt(ml.ml_mtimes(ml.ml_sub(2, ml.ml_mtimes(ml.eps, 10)), ml.abs(ml.ml_get(G, ml.ml_end(G, 0, 2), ml.ml_end(G, 1, 2)))), ml.sum(ml.sum(ml.abs(G))))))):
            pass
        else:
            if ml.ml_bool(ml.ml_le(ml.min(ml.min(ml.size(F)), ml.min(ml.size(G))), 1)):
                if ml.ml_bool((ml.ml_bool(ml.ml_le(ml.length(F), 1)) and ml.ml_bool(ml.ml_le(ml.length(G), 1)))):
                    if ml.ml_bool((ml.ml_bool(ml.ml_le(ml.abs(F), 1e-15)) and ml.ml_bool(ml.ml_le(ml.abs(G), 1e-15)))):
                        xroots = ml.ml_mrdivide(ml.ml_add(xmax, xmin), 2)
                        yroots = ml.ml_mrdivide(ml.ml_add(ymax, ymin), 2)
                    else:
                        xroots = ml.ml_empty()
                        yroots = ml.ml_empty()
                else:
                    _out_0, _out_1 = ml.ml_call_nargout(2, onevar, F, G, xmin, xmax, ymin, ymax)
                    xroots = _out_0
                    yroots = _out_1
            else:
                _out_0, _out_1 = ml.ml_call_nargout(2, runbezval, F, G, xmin, xmax, ymin, ymax, tolreg)
                xroots = _out_0
                yroots = _out_1
        return ml.ml_return_n(_nargout, xroots, yroots)

def runbezval(F: Any = _UNSET, G: Any = _UNSET, xmin: Any = _UNSET, xmax: Any = _UNSET, ymin: Any = _UNSET, ymax: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        xroots = ml.ml_empty()
        yroots = ml.ml_empty()
        B = ml.ml_empty()
        d = ml.ml_empty()
        m = ml.ml_empty()
        offd = ml.ml_empty()
        mc = ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.size(F, 1), 1), ml.size(G, 1)), 1), 1)
        mc = ml.max(mc, 2)
        magicnum = 0.004849834917525
        doswap = 0
        if ml.ml_bool(ml.ml_gt(ml.ml_mtimes(ml.max(ml.size(F, 1), ml.size(G, 1)), ml.ml_add(ml.size(F, 2), ml.size(G, 2))), ml.ml_mtimes(ml.max(ml.size(F, 2), ml.size(G, 2)), ml.ml_add(ml.size(F, 1), ml.size(G, 1))))):
            F = ml.ml_ctranspose(F)
            G = ml.ml_ctranspose(G)
            doswap = 1
            mc = ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.size(F, 1), 1), ml.size(G, 1)), 1), 1)
        B0 = formBez(F, G, magicnum)
        x = chebpts(mc)
        B = ml.zeros(ml.size(B0, 1), ml.size(B0, 1), mc)
        Bsum = ml.zeros(ml.size(B0))
        for i in ml.ml_iter(ml.ml_colon(1, mc)):
            B = ml.ml_set_cow(B, formBez(F, G, ml.ml_get(x, i)), ml.ML_COLON, ml.ML_COLON, i)
            Bsum = ml.ml_add(Bsum, ml.abs(ml.ml_get(B, ml.ML_COLON, ml.ML_COLON, i)))
        if ml.ml_bool(ml.ml_eq(tol, 0)):
            k = 0
        else:
            d = ml.diag(B0)
            for i in ml.ml_iter(ml.ml_colon(1, ml.size(B0, 1))):
                d = ml.ml_set_cow(d, ml.max(ml.max(ml.abs(ml.ml_get(Bsum, ml.ml_colon(1, i), ml.ml_colon(1, i))))), i)
            m = ml.find(ml.ml_gt(ml.ml_mrdivide(ml.abs(d), ml.max(ml.abs(d))), tol))
            if ml.ml_bool(ml.isempty(m)):
                k = 0
            else:
                offd = ml.zeros(1, ml.ml_sub(ml.ml_get(m, 1), 1))
                for i in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.ml_get(m, 1), 1))):
                    offd = ml.ml_set_cow(offd, ml.max(ml.max(ml.abs(ml.ml_get(Bsum, ml.ml_colon(ml.ml_add(i, 1), ml.ml_end(Bsum, 0, 2)), ml.ml_colon(1, i))))), i)
                mm = ml.find(ml.ml_lt(ml.ml_mrdivide(offd, ml.max(ml.abs(d))), ml.sqrt(tol)))
                if ml.ml_bool(ml.isempty(mm)):
                    m = ml.ml_set_cow(m, 1, 1)
                else:
                    m = ml.ml_set_cow(m, ml.max(mm), 1)
                k = ml.max(ml.ml_sub(ml.ml_get(m, 1), 1), 0)
        if ml.ml_bool(ml.ml_lt(ml.length(ml.size(B)), 3)):
            ei = ml.ml_empty()
        else:
            B = ml.ml_get(B, ml.ml_colon(ml.ml_add(k, 1), ml.ml_end(B, 0, 3)), ml.ml_colon(ml.ml_add(k, 1), ml.ml_end(B, 1, 3)), ml.ML_COLON)
            ns = ml.size(B)
            BB = ml.reshape(B, ml.ml_get(ns, 1), ml.ml_mtimes(ml.ml_get(ns, 1), ml.ml_get(ns, 3)))
            CC = matrixChebfft(BB)
            for i in ml.ml_iter(ml.ml_colon(1, mc)):
                B = ml.ml_set_cow(B, ml.ml_get(CC, ml.ML_COLON, ml.ml_colon(ml.ml_add(ml.ml_mtimes(ml.ml_sub(i, 1), ml.size(B, 1)), 1), ml.ml_mtimes(i, ml.size(B, 1)))), ml.ML_COLON, ml.ML_COLON, i)
            nrmB = ml.norm(ml.ml_get(B, ml.ML_COLON, ml.ML_COLON, ml.ml_end(B, 2, 3)), 'fro')
            for ii in ml.ml_iter(ml.ml_colon(1, ml.size(B, 3))):
                if ml.ml_bool(ml.ml_gt(ml.ml_mrdivide(ml.norm(ml.ml_get(B, ml.ML_COLON, ml.ML_COLON, ii), 'fro'), nrmB), ml.ml_mtimes(10, ml.eps))):
                    break
            B = ml.ml_get(B, ml.ML_COLON, ml.ML_COLON, ml.ml_colon(ii, ml.ml_end(B, 2, 3)))
            ns = ml.size(B)
            Dori = balancecong(ml.ml_get(B0, ml.ml_colon(ml.ml_add(k, 1), ml.ml_end(B0, 0, 2)), ml.ml_colon(ml.ml_add(k, 1), ml.ml_end(B0, 1, 2))))
            for i in ml.ml_iter(ml.ml_colon(1, ml.size(B, 3))):
                B = ml.ml_set_cow(B, ml.ml_mtimes(ml.ml_mtimes(Dori, ml.ml_get(B, ml.ML_COLON, ml.ML_COLON, i)), Dori), ml.ML_COLON, ml.ML_COLON, i)
                B = ml.ml_set_cow(B, ml.rot90(ml.ml_get(B, ml.ML_COLON, ml.ML_COLON, i), 2), ml.ML_COLON, ml.ML_COLON, i)
            nrm = ml.ml_mrdivide(ml.norm(BB, 'fro'), ml.ml_get(ns, 1))
            ei = chebT1rtsmatgep(ml.ml_mrdivide(B, nrm))
        yreal = ml.sort(ml.real(ml.ml_get(ei, ml.ml_and(ml.ml_le(ml.abs(ml.real(ei)), ml.ml_add(1, ml.ml_mtimes(10, ml.eps))), ml.ml_lt(ml.abs(ml.imag(ei)), ml.ml_mtimes(ml.sqrt(ml.eps), 10))))))
        _out_0, _out_1 = ml.ml_call_nargout(2, xunivariate, F, G, xmin, xmax, ymin, ymax, yreal, doswap)
        xroots = _out_0
        yroots = _out_1
        return ml.ml_return_n(_nargout, xroots, yroots)

def xunivariate(F: Any = _UNSET, G: Any = _UNSET, xmin: Any = _UNSET, xmax: Any = _UNSET, ymin: Any = _UNSET, ymax: Any = _UNSET, y: Any = _UNSET, doswap: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        xval = ml.ml_empty()
        yval = ml.ml_empty()
        res = ml.ml_empty()
        magicnum = 0.004849834917525
        ep = ml.ml_mtimes(10, ml.eps)
        dist = ml.abs(ml.ml_sub(ml.ml_get(y, ml.ml_colon(1, ml.ml_end(y, 0, 1))), ml.ml_vertcat(ml.ml_get(y, ml.ml_colon(2, ml.ml_end(y, 0, 1))), 2)))
        ii = ml.ml_gt(dist, ep)
        y = ml.ml_get(y, ii)
        xreal = ml.ml_mtimes(magicnum, ml.ones(ml.size(y)))
        xtmp = ml.ml_empty()
        ytmp = ml.ml_empty()
        for j in ml.ml_iter(ml.ml_colon(1, ml.length(y))):
            if ml.ml_bool(ml.ml_eq(ml.ml_get(xreal, j), magicnum)):
                vy = vandercheb(ml.ml_get(y, j), ml.size(G, 1))
                coef1 = ml.ml_mtimes(ml.ml_ctranspose(vy), G)
                vy = vandercheb(ml.ml_get(y, j), ml.size(F, 1))
                coef2 = ml.ml_mtimes(ml.ml_ctranspose(vy), F)
                if ml.ml_bool((ml.ml_bool(ml.ml_le(ml.length(coef1), 1)) or ml.ml_bool(ml.ml_eq(ml.norm(coef1), 0)))):
                    rts1 = ml.ml_empty()
                else:
                    rts1 = chebT1rts(ml.ml_ctranspose(ml.ml_get(coef1, ml.ml_colon(ml.find(ml.ml_gt(ml.abs(coef1), 0), 1, 'first'), ml.ml_end(coef1, 0, 1)))))
                    rts1 = ml.real(ml.sort(ml.ml_get(rts1, ml.ml_and(ml.ml_le(ml.abs(ml.imag(rts1)), ml.ml_mtimes(10, 1e-8)), ml.ml_le(ml.abs(rts1), ml.ml_add(1, ml.ml_mtimes(10, ml.eps)))))))
                if ml.ml_bool((ml.ml_bool(ml.ml_le(ml.length(coef2), 1)) or ml.ml_bool(ml.ml_eq(ml.norm(coef2), 0)))):
                    rts2 = ml.ml_empty()
                else:
                    rts2 = chebT1rts(ml.ml_ctranspose(ml.ml_get(coef2, ml.ml_colon(ml.find(ml.ml_gt(ml.abs(coef2), 0), 1, 'first'), ml.ml_end(coef2, 0, 1)))))
                    rts2 = ml.real(ml.sort(ml.ml_get(rts2, ml.ml_and(ml.ml_le(ml.abs(ml.imag(rts2)), ml.ml_mtimes(10, 1e-8)), ml.ml_le(ml.abs(rts2), ml.ml_add(1, ml.ml_mtimes(10, ml.eps)))))))
                dist = ml.abs(ml.ml_sub(ml.ml_get(rts1, ml.ml_colon(1, ml.ml_end(rts1, 0, 1))), ml.ml_vertcat(ml.ml_get(rts1, ml.ml_colon(2, ml.ml_end(rts1, 0, 1))), 2)))
                ii = ml.ml_gt(dist, ml.ml_mtimes(10, ep))
                rts1 = ml.ml_get(rts1, ii)
                dist = ml.abs(ml.ml_sub(ml.ml_get(rts2, ml.ml_colon(1, ml.ml_end(rts2, 0, 1))), ml.ml_vertcat(ml.ml_get(rts2, ml.ml_colon(2, ml.ml_end(rts2, 0, 1))), 2)))
                ii = ml.ml_gt(dist, ml.ml_mtimes(10, ep))
                rts2 = ml.ml_get(rts2, ii)
                rts = ml.sort(ml.ml_vertcat(rts1, rts2))
                res = ml.ones(ml.size(rts))
                for i in ml.ml_iter(ml.ml_colon(1, ml.length(rts))):
                    res = ml.ml_set_cow(res, ml.max(ml.ml_horzcat(ml.abs(ml.ml_mtimes(coef1, vandercheb(ml.ml_get(rts, i), ml.size(G, 2)))), ml.abs(ml.ml_mtimes(coef2, vandercheb(ml.ml_get(rts, i), ml.size(F, 2)))))), i)
                if ml.ml_bool(ml.ml_gt(ml.ml_sub(xmax, xmin), 2e-3)):
                    rtscan = ml.ml_get(rts, ml.ml_lt(res, ml.ml_mtimes(100, ml.sqrt(ml.eps))))
                elif ml.ml_bool(ml.ml_gt(ml.ml_sub(xmax, xmin), 1e-7)):
                    rtscan = ml.ml_get(rts, ml.ml_lt(res, 1e-10))
                else:
                    rtscan = ml.ml_get(rts, ml.ml_lt(res, 1e-12))
                if ml.ml_bool(ml.ml_not(ml.isempty(rtscan))):
                    skipnext = 0
                    for i in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.length(rtscan), 1))):
                        if ml.ml_bool(skipnext):
                            skipnext = 0
                        else:
                            if ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(rtscan, i), ml.ml_get(rtscan, ml.ml_add(i, 1)))), ml.ml_mtimes(10, ep))):
                                skipnext = 1
                                vali = ml.max(ml.ml_horzcat(ml.abs(ml.ml_mtimes(coef1, vandercheb(ml.ml_get(rtscan, i), ml.size(G, 2)))), ml.abs(ml.ml_mtimes(coef2, vandercheb(ml.ml_get(rtscan, i), ml.size(F, 2))))))
                                valip = ml.max(ml.ml_horzcat(ml.abs(ml.ml_mtimes(coef1, vandercheb(ml.ml_get(rtscan, ml.ml_add(i, 1)), ml.size(G, 2)))), ml.abs(ml.ml_mtimes(coef2, vandercheb(ml.ml_get(rtscan, ml.ml_add(i, 1)), ml.size(F, 2))))))
                                if ml.ml_bool(ml.ml_lt(vali, valip)):
                                    xtmp = ml.ml_vertcat(xtmp, ml.ml_get(rtscan, i))
                                else:
                                    xtmp = ml.ml_vertcat(xtmp, ml.ml_get(rtscan, ml.ml_add(i, 1)))
                            else:
                                xtmp = ml.ml_vertcat(xtmp, ml.ml_get(rtscan, i))
                            ytmp = ml.ml_vertcat(ytmp, ml.ml_get(y, j))
                    if ml.ml_bool(skipnext):
                        pass
                    else:
                        xtmp = ml.ml_vertcat(xtmp, ml.ml_get(rtscan, ml.ml_end(rtscan, 0, 1)))
                        ytmp = ml.ml_vertcat(ytmp, ml.ml_get(y, j))
        if ml.ml_bool(ml.ml_eq(doswap, 0)):
            xval = ml.ml_add(ml.ml_mrdivide(ml.ml_add(xmin, xmax), 2), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(xmax, xmin), 2), ml.ml_ctranspose(xtmp)))
            yval = ml.ml_add(ml.ml_mrdivide(ml.ml_add(ymin, ymax), 2), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(ymax, ymin), 2), ml.ml_ctranspose(ytmp)))
        else:
            xval = ml.ml_add(ml.ml_mrdivide(ml.ml_add(xmin, xmax), 2), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(xmax, xmin), 2), ml.ml_ctranspose(ytmp)))
            yval = ml.ml_add(ml.ml_mrdivide(ml.ml_add(ymin, ymax), 2), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(ymax, ymin), 2), ml.ml_ctranspose(xtmp)))
        return ml.ml_return_n(_nargout, xval, yval)
        return ml.ml_return_n(_nargout, xval, yval)

def onevar(F: Any = _UNSET, G: Any = _UNSET, xmin: Any = _UNSET, xmax: Any = _UNSET, ymin: Any = _UNSET, ymax: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        xroots = ml.ml_empty()
        yroots = ml.ml_empty()
        doswap = 0
        if ml.ml_bool(ml.ml_eq(ml.min(ml.min(ml.size(F))), 1)):
            if ml.ml_bool(ml.ml_eq(ml.size(F, 2), 1)):
                FF = ml.ml_ctranspose(F)
                GG = ml.ml_ctranspose(G)
                doswap = 1
            else:
                FF = F
                GG = G
        else:
            if ml.ml_bool(ml.ml_eq(ml.size(G, 2), 1)):
                FF = ml.ml_ctranspose(G)
                GG = ml.ml_ctranspose(F)
                doswap = 1
            else:
                FF = G
                GG = F
        if ml.ml_bool(ml.ml_eq(ml.length(FF), 1)):
            if ml.ml_bool(ml.ml_lt(ml.abs(FF), 1e-15)):
                if ml.ml_bool(ml.ml_eq(ml.min(ml.size(GG)), 1)):
                    rx = ml.ml_ctranspose(chebT1rts(ml.ml_ctranspose(ml.ml_get(GG, ml.ml_colon(ml.find(ml.ml_gt(ml.abs(GG), 0), 1, 'first'), ml.ml_end(GG, 0, 1))))))
                    rx = ml.real(ml.sort(ml.ml_get(rx, ml.ml_and(ml.ml_le(ml.abs(ml.imag(rx)), 1e-8), ml.ml_le(ml.abs(rx), ml.ml_add(1, ml.ml_mtimes(10, ml.eps)))))))
                    rr = rx
                else:
                    v = vandercheb(0, ml.size(GG, 2))
                    GG = ml.ml_mtimes(GG, v)
                    rx = ml.ml_ctranspose(chebT1rts(ml.ml_ctranspose(ml.ml_get(GG, ml.ml_colon(ml.find(ml.ml_gt(ml.abs(GG), 0), 1, 'first'), ml.ml_end(GG, 0, 1))))))
                    rx = ml.real(ml.sort(ml.ml_get(rx, ml.ml_and(ml.ml_le(ml.abs(ml.imag(rx)), 1e-8), ml.ml_le(ml.abs(rx), ml.ml_add(1, ml.ml_mtimes(10, ml.eps)))))))
                    rr = rx
                if ml.ml_bool(ml.ml_gt(ml.size(GG, 1), ml.size(GG, 2))):
                    yroots = rr
                    xroots = ml.zeros(ml.size(rr))
                else:
                    xroots = rr
                    yroots = ml.zeros(ml.size(rr))
            else:
                xroots = ml.ml_empty()
                yroots = ml.ml_empty()
        else:
            rx = chebT1rts(ml.ml_ctranspose(ml.ml_get(FF, ml.ml_colon(ml.find(ml.ml_gt(ml.abs(FF), 0), 1, 'first'), ml.ml_end(FF, 0, 1)))))
            rx = ml.real(ml.sort(ml.ml_get(rx, ml.ml_and(ml.ml_le(ml.abs(ml.imag(rx)), 1e-8), ml.ml_le(ml.abs(rx), ml.ml_add(1, ml.ml_mtimes(10, ml.eps)))))))
            xroots = ml.ml_empty()
            yroots = ml.ml_empty()
            for j in ml.ml_iter(ml.ml_colon(1, ml.length(rx))):
                vy = vandercheb(ml.ml_get(rx, j), ml.size(GG, 2))
                coef = ml.ml_mtimes(GG, vy)
                if ml.ml_bool(ml.ml_le(ml.length(coef), 1)):
                    if ml.ml_bool(ml.ml_lt(ml.norm(coef), 1e-15)):
                        ry = 0
                    else:
                        ry = ml.ml_empty()
                else:
                    rts2 = chebT1rts(ml.ml_get(coef, ml.ml_colon(ml.find(ml.ml_gt(ml.abs(coef), 0), 1, 'first'), ml.ml_end(coef, 0, 1))))
                    rts2 = ml.real(ml.sort(ml.ml_get(rts2, ml.ml_and(ml.ml_le(ml.abs(ml.imag(rts2)), 1e-8), ml.ml_le(ml.abs(rts2), ml.ml_add(1, ml.ml_mtimes(10, ml.eps)))))))
                    ry = ml.ml_ctranspose(rts2)
                yroots = ml.ml_horzcat(yroots, ry)
                xroots = ml.ml_horzcat(xroots, ml.ml_mtimes(ml.ml_get(rx, j), ml.ones(ml.size(ry))))
        if ml.ml_bool(doswap):
            xt = xroots
            xroots = yroots
            yroots = xt
        xroots = ml.ml_add(ml.ml_mrdivide(ml.ml_add(xmin, xmax), 2), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(xmax, xmin), 2), xroots))
        yroots = ml.ml_add(ml.ml_mrdivide(ml.ml_add(ymin, ymax), 2), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(ymax, ymin), 2), yroots))
        return ml.ml_return_n(_nargout, xroots, yroots)

def chebT1rtsmatgep(c: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if c is not _UNSET:
            c = ml.ml_copy(c)
        r = ml.ml_empty()
        A = ml.ml_empty()
        B = ml.ml_empty()
        k = ml.length(ml.ml_get(c, 1, 1, ml.ML_COLON))
        n = ml.length(ml.ml_get(c, ml.ML_COLON, ml.ML_COLON, 1))
        if ml.ml_bool(ml.ml_eq(ml.size(c, 3), 2)):
            r = ml.eig(ml.ml_get(c, ml.ML_COLON, ml.ML_COLON, 2), ml.ml_neg(ml.ml_get(c, ml.ML_COLON, ml.ML_COLON, 1)))
            return ml.ml_return_n(_nargout, r, A, B)
        for ii in ml.ml_iter(ml.ml_colon(2, k)):
            c = ml.ml_set_cow(c, ml.ml_mtimes(ml.ml_get(c, ml.ML_COLON, ml.ML_COLON, ii), ml.ml_neg(0.5)), ml.ML_COLON, ml.ML_COLON, ii)
        c = ml.ml_set_cow(c, ml.ml_add(ml.ml_get(c, ml.ML_COLON, ml.ML_COLON, 3), ml.ml_mtimes(0.5, ml.ml_get(c, ml.ML_COLON, ml.ML_COLON, 1))), ml.ML_COLON, ml.ML_COLON, 3)
        oh = ml.ml_mtimes(0.5, ml.ones(ml.ml_mtimes(n, ml.ml_sub(k, 2)), 1))
        A = ml.ml_add(ml.diag(oh, n), ml.diag(oh, ml.ml_neg(n)))
        A = ml.ml_set_cow(A, ml.eye(n), ml.ml_colon(ml.ml_add(ml.ml_sub(ml.ml_end(A, 0, 2), n), 1), ml.ml_end(A, 0, 2)), ml.ml_colon(ml.ml_add(ml.ml_sub(ml.ml_end(A, 1, 2), ml.ml_mtimes(2, n)), 1), ml.ml_sub(ml.ml_end(A, 1, 2), n)))
        for ii in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(k, 1))):
            A = ml.ml_set_cow(A, ml.ml_get(c, ml.ML_COLON, ml.ML_COLON, ml.ml_add(ii, 1)), ml.ml_colon(1, n), ml.ml_colon(ml.ml_add(ml.ml_mtimes(ml.ml_sub(ii, 1), n), 1), ml.ml_mtimes(ii, n)))
        B = ml.eye(ml.size(A))
        B = ml.ml_set_cow(B, ml.ml_get(c, ml.ML_COLON, ml.ML_COLON, 1), ml.ml_colon(1, n), ml.ml_colon(1, n))
        r = ml.eig(A, B)
        return ml.ml_return_n(_nargout, r, A, B)

def chebT1rts(c: Any = _UNSET) -> Any:
    if c is not _UNSET:
        c = ml.ml_copy(c)
    r = ml.ml_empty()
    A = ml.ml_empty()
    if ml.ml_bool(ml.ml_le(ml.length(c), 1)):
        r = ml.ml_empty()
        return r
    if ml.ml_bool(ml.ml_lt(ml.size(c, 1), ml.size(c, 2))):
        c = ml.ml_ctranspose(c)
    if ml.ml_bool(ml.ml_eq(ml.length(c), 2)):
        r = ml.ml_mrdivide(ml.ml_neg(ml.ml_get(c, 2)), ml.ml_get(c, 1))
        return r
    if ml.ml_bool(ml.ml_eq(ml.ml_get(c, 1), 0)):
        c = ml.ml_set_cow(c, ml.ml_mtimes(ml.eps, ml.max(c)), 1)
    c = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(0.5), ml.ml_get(c, ml.ml_colon(ml.ml_end(c, 0, 1), 2, ml.ml_neg(1)))), ml.ml_get(c, 1))
    c = ml.ml_set_cow(c, ml.ml_add(ml.ml_get(c, ml.ml_sub(ml.ml_end(c, 0, 1), 1)), 0.5), ml.ml_sub(ml.ml_end(c, 0, 1), 1))
    oh = ml.ml_mtimes(0.5, ml.ones(ml.ml_sub(ml.length(c), 1), 1))
    A = ml.ml_add(ml.diag(oh, 1), ml.diag(oh, ml.ml_neg(1)))
    A = ml.ml_set_cow(A, 1, ml.ml_end(A, 0, 2), ml.ml_sub(ml.ml_end(A, 1, 2), 1))
    A = ml.ml_set_cow(A, ml.flipud(c), 1, ml.ML_COLON)
    r = ml.eig(A)
    return r

def formBez(F: Any = _UNSET, G: Any = _UNSET, y: Any = _UNSET) -> Any:
    B = ml.ml_empty()
    yv = vandercheb(y, ml.max(ml.size(F, 1), ml.size(G, 1)))
    ff = ml.ml_mtimes(ml.ml_ctranspose(ml.ml_get(yv, ml.ml_colon(ml.ml_add(ml.ml_sub(ml.ml_end(yv, 0, 1), ml.size(F, 1)), 1), ml.ml_end(yv, 0, 1)))), F)
    gg = ml.ml_mtimes(ml.ml_ctranspose(ml.ml_get(yv, ml.ml_colon(ml.ml_add(ml.ml_sub(ml.ml_end(yv, 0, 1), ml.size(G, 1)), 1), ml.ml_end(yv, 0, 1)))), G)
    if ml.ml_bool(ml.ml_lt(ml.length(ff), ml.length(gg))):
        gt = gg
        gg = ff
        ff = gt
    if ml.ml_bool(ml.ml_eq(ml.length(ff), ml.length(gg))):
        ff = ml.ml_horzcat(0, ff)
        shrink = 1
    else:
        shrink = 0
    B = DLPforbez(ff, ml.ml_vertcat(ml.ml_ctranspose(ml.zeros(1, ml.ml_sub(ml.ml_sub(ml.length(ff), ml.length(gg)), 1))), ml.ml_ctranspose(gg)))
    if ml.ml_bool(shrink):
        B = ml.ml_get(B, ml.ml_colon(2, ml.ml_end(B, 0, 2)), ml.ml_colon(2, ml.ml_end(B, 1, 2)))
    return B

def DLPforbez(AA: Any = _UNSET, v: Any = _UNSET) -> Any:
    Y = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, AA)
    n = _out_0
    m = _out_1
    k = ml.ml_sub(ml.ml_mrdivide(m, n), 1)
    s = ml.ml_mtimes(n, k)
    S = ml.ml_vertcat(ml.zeros(1, ml.ml_add(k, 1)), ml.ml_mtimes(ml.ml_mtimes(2, v), AA))
    R = ml.ml_sub(ml.ml_ctranspose(S), S)
    Y = ml.zeros(s)
    if ml.ml_bool(ml.ml_eq(s, 1)):
        Y = ml.ml_get(R, 1, 2)
        return Y
    Y = ml.ml_set_cow(Y, ml.ml_get(R, 1, ml.ml_colon(2, ml.ml_end(R, 1, 2))), 1, ml.ML_COLON)
    Y = ml.ml_set_cow(Y, ml.ml_add(ml.ml_add(ml.ml_get(R, 2, ml.ml_colon(2, ml.ml_end(R, 1, 2))), ml.ml_horzcat(ml.ml_get(Y, 1, ml.ml_colon(2, ml.ml_sub(ml.ml_end(Y, 1, 2), 1))), ml.ml_mtimes(2, ml.ml_get(Y, 1, ml.ml_end(Y, 1, 2))), 0)), ml.ml_horzcat(0, ml.ml_get(Y, 1, ml.ml_colon(1, ml.ml_sub(ml.ml_end(Y, 1, 2), 1))))), 2, ml.ML_COLON)
    for i in ml.ml_iter(ml.ml_colon(3, k)):
        Y = ml.ml_set_cow(Y, ml.ml_add(ml.ml_add(ml.ml_sub(ml.ml_get(R, i, ml.ml_colon(2, ml.ml_end(R, 1, 2))), ml.ml_get(Y, ml.ml_sub(i, 2), ml.ml_colon(1, ml.ml_end(Y, 1, 2)))), ml.ml_horzcat(ml.ml_get(Y, ml.ml_sub(i, 1), ml.ml_colon(2, ml.ml_sub(ml.ml_end(Y, 1, 2), 1))), ml.ml_mtimes(2, ml.ml_get(Y, ml.ml_sub(i, 1), ml.ml_end(Y, 1, 2))), 0)), ml.ml_horzcat(0, ml.ml_get(Y, ml.ml_sub(i, 1), ml.ml_colon(1, ml.ml_sub(ml.ml_end(Y, 1, 2), 1))))), i, ml.ML_COLON)
    Y = ml.ml_set_cow(Y, ml.ml_mrdivide(ml.ml_get(Y, k, ml.ML_COLON), 2), k, ml.ML_COLON)
    return Y

def matrixChebfft(A: Any = _UNSET) -> Any:
    if A is not _UNSET:
        A = ml.ml_copy(A)
    D = ml.ml_empty()
    n = ml.size(A, 1)
    k = ml.ml_mrdivide(ml.size(A, 2), ml.size(A, 1))
    if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(k, ml.round(k))), 0)):
        ml.error('CHEBFUN:CHEBFUN2V:roots:matrixChebfft:badDegree', 'Degree must be integer')
    D = A
    for jj in ml.ml_iter(ml.ml_colon(1, n)):
        B = ml.ml_get(A, ml.ML_COLON, ml.ml_colon(jj, ml.ml_mtimes(n, k), n))
        C = chebtech2.vals2coeffs(ml.ml_transpose(B))
        D = ml.ml_set_cow(D, ml.rot90(C, ml.ml_neg(1)), ml.ML_COLON, ml.ml_colon(jj, ml.ml_mtimes(n, k), n))
    return D

def blockingxy(x: Any = _UNSET, y: Any = _UNSET, delta: Any = _UNSET) -> Any:
    m = ml.ml_empty()
    ppos = ml.ml_empty()
    if ml.ml_bool(ml.isempty(x)):
        m = ml.ml_empty()
        return m
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, x)
    xx = _out_0
    IX = _out_1
    m = ml.ones(ml.size(x))
    xxp = ml.ones(ml.size(x))
    ppos = ml.ones(ml.size(x))
    p = 1
    for i in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.length(x), 1))):
        if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(ml.ml_get(xx, i), ml.ml_get(xx, ml.ml_add(i, 1)))), delta)):
            p = ml.ml_add(p, 1)
            ppos = ml.ml_set_cow(ppos, ml.ml_add(i, 1), p)
    ppos = ml.ml_get(ppos, ml.ml_colon(1, p))
    q = 0
    for i in ml.ml_iter(ml.ml_colon(1, p)):
        q = ml.ml_add(q, 1)
        if ml.ml_bool(ml.ml_lt(i, p)):
            m = ml.ml_set_cow(m, ml.ml_mtimes(q, ml.ones(ml.size(ml.ml_colon(ml.ml_get(ppos, i), ml.ml_sub(ml.ml_get(ppos, ml.ml_add(i, 1)), 1))))), ml.ml_get(IX, ml.ml_colon(ml.ml_get(ppos, i), ml.ml_sub(ml.ml_get(ppos, ml.ml_add(i, 1)), 1))))
            ynow = ml.ml_get(y, ml.ml_get(IX, ml.ml_colon(ml.ml_get(ppos, i), ml.ml_sub(ml.ml_get(ppos, ml.ml_add(i, 1)), 1))))
        else:
            m = ml.ml_set_cow(m, ml.ml_mtimes(q, ml.ones(ml.size(ml.ml_get(IX, ml.ml_colon(ml.ml_get(ppos, i), ml.ml_end(IX, 0, 1)))))), ml.ml_get(IX, ml.ml_colon(ml.ml_get(ppos, i), ml.ml_end(IX, 0, 1))))
            ynow = ml.ml_get(y, ml.ml_get(IX, ml.ml_colon(ml.ml_get(ppos, i), ml.ml_end(IX, 0, 1))))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ynow)
        yy = _out_0
        IY = _out_1
        for j in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.length(yy), 1))):
            if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(ml.ml_get(yy, j), ml.ml_get(yy, ml.ml_add(j, 1)))), delta)):
                q = ml.ml_add(q, 1)
                m = ml.ml_set_cow(m, ml.ml_mtimes(q, ml.ones(ml.size(ml.ml_get(IX, ml.ml_sub(ml.ml_add(ml.ml_get(ppos, i), ml.ml_get(IY, ml.ml_colon(ml.ml_add(j, 1), ml.ml_end(IY, 0, 1)))), 1))))), ml.ml_get(IX, ml.ml_sub(ml.ml_add(ml.ml_get(ppos, i), ml.ml_get(IY, ml.ml_colon(ml.ml_add(j, 1), ml.ml_end(IY, 0, 1)))), 1)))
    return m

def vandercheb(x: Any = _UNSET, n: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    v = ml.zeros(n, 1)
    for i in ml.ml_iter(ml.ml_colon(1, n)):
        v = ml.ml_set_cow(v, ml.real(ml.cos(ml.ml_mtimes(ml.ml_sub(i, 1), ml.acos(x)))), ml.ml_add(ml.ml_sub(ml.ml_end(v, 0, 1), i), 1))
    return v

def balancecong(B: Any = _UNSET) -> Any:
    D = ml.ml_empty()
    D = ml.eye(ml.length(B))
    for i in ml.ml_iter(ml.ml_colon(ml.ml_sub(ml.length(B), 1), 1, ml.ml_neg(1))):
        if ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_get(B, i, ml.ML_COLON)), 0)):
            D = ml.ml_set_cow(D, ml.max(1, ml.sqrt(ml.ml_mrdivide(ml.norm(ml.ml_get(B, ml.ml_end(B, 0, 2), ml.ML_COLON)), ml.norm(ml.ml_get(B, i, ml.ML_COLON))))), i, i)
        else:
            D = ml.ml_set_cow(D, ml.ml_get(D, ml.ml_add(i, 1), ml.ml_add(i, 1)), i, i)
    return D

def newtonupdate(f: Any = _UNSET, g: Any = _UNSET, xroots: Any = _UNSET, yroots: Any = _UNSET, itnum: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, g, xroots, yroots, itnum) if _a is not _UNSET])
        r = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 5)):
            itnum = 1
        f = chebfun2(f)
        g = chebfun2(g)
        tol = 1e-15
        fx = ml.diff(f, 1, 2)
        fy = ml.diff(f)
        gx = ml.diff(g, 1, 2)
        gy = ml.diff(g)
        J = (lambda fx=fx, fy=fy, gx=gx, gy=gy: ml.ml_anon((lambda x, y: ml.ml_vertcat(ml.ml_horzcat(ml.feval(fx, x, y), ml.feval(fy, x, y)), ml.ml_horzcat(ml.feval(gx, x, y), ml.feval(gy, x, y)))), '@(x,y)[feval(fx,x,y)feval(fy,x,y);feval(gx,x,y)feval(gy,x,y)]'))()
        for jj in ml.ml_iter(ml.ml_colon(1, itnum)):
            r = ml.ml_horzcat(ml.ml_ctranspose(xroots), ml.ml_ctranspose(yroots))
            for kk in ml.ml_iter(ml.ml_colon(1, ml.size(r, 1))):
                x0 = ml.ml_transpose(ml.ml_horzcat(ml.ml_get(r, kk, 1), ml.ml_get(r, kk, 2)))
                dx = 1
                iter = 1
                while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.norm(dx), ml.ml_mtimes(10, tol))) and ml.ml_bool(ml.ml_lt(iter, 2)))):
                    dx = ml.ml_mldivide(ml.ml_get(J, ml.ml_get(x0, 1), ml.ml_get(x0, 2)), ml.ml_neg(ml.ml_vertcat(ml.feval(f, ml.ml_get(x0, 1), ml.ml_get(x0, 2)), ml.feval(g, ml.ml_get(x0, 1), ml.ml_get(x0, 2)))))
                    x0 = ml.ml_add(dx, x0)
                    iter = ml.ml_add(iter, 1)
                r = ml.ml_set_cow(r, x0, kk, ml.ML_COLON)
            xroots = ml.ml_ctranspose(ml.ml_get(r, ml.ML_COLON, 1))
            yroots = ml.ml_ctranspose(ml.ml_get(r, ml.ML_COLON, 2))
        return ml.ml_return_n(_nargout, xroots, yroots)

def cheb2(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    g = ml.ml_empty()
    default_tol = ml.ml_mtimes(10, ml.eps)
    default_n = 300
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        if ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_cell_get(varargin, 1)), 1)):
            ends = ml.ml_cell_get(varargin, 1)
            tol = default_tol
        elif ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_cell_get(varargin, 1)), 1)):
            tol = ml.ml_cell_get(varargin, 1)
    elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
        ends = ml.ml_cell_get(varargin, 1)
        tol = ml.ml_cell_get(varargin, 2)
    elif ml.ml_bool(ml.ml_eq(_nargin, 4)):
        ends = ml.ml_cell_get(varargin, 1)
        tol = ml.ml_cell_get(varargin, 2)
        n = ml.ml_cell_get(varargin, 3)
    else:
        ends = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)
        tol = default_tol
        n = default_n
    if ml.ml_bool(ml.isstruct(f)):
        g = f
        return g
    if ml.ml_bool(ml.ml_eq(ml.exist('n', 'var'), 0)):
        n = 300
    x = mypoints(n, ml.ml_get(ends, ml.ml_colon(1, 2)))
    y = mypoints(n, ml.ml_get(ends, ml.ml_colon(3, 4)))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    xx = _out_0
    yy = _out_1
    F = ml.ml_get(f, xx, yy)
    vscl = ml.max(1, ml.max(ml.abs(ml.ml_get(F, ml.ML_COLON))))
    C = chebfun2.vals2coeffs(F)
    C = ml.rot90(C, ml.ml_neg(2))
    m = ml.find(ml.ml_gt(ml.max(ml.abs(C)), ml.ml_mtimes(tol, vscl)), 1, 'first')
    n = ml.find(ml.ml_gt(ml.max(ml.abs(ml.ml_transpose(C))), ml.ml_mtimes(tol, vscl)), 1, 'first')
    C = ml.ml_get(C, ml.ml_colon(n, ml.ml_end(C, 0, 2)), ml.ml_colon(m, ml.ml_end(C, 1, 2)))
    g = ml.struct('coeffs', C, 'scl', vscl, 'corners', ends)
    return g

def roots_marchingSquares(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        xroots = ml.ml_empty()
        yroots = ml.ml_empty()
        r = ml.ml_empty()
        fx = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 1)
        fy = ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 2)
        pref = chebfunpref()
        tol = ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps')
        num = 0
        r = ml.zeros(1, 2)
        dom = ml.ml_getfield(fy, 'domain')
        nf = ml.ml_getfield(f, 'nComponents')
        if ml.ml_bool(ml.ml_gt(nf, 2)):
            ml.error('CHEBFUN:CHEBFUN2V:roots:zeroSurface', 'CHEBFUN2 is unable to find zero surfaces.')
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(fx), 1)) or ml.ml_bool(ml.ml_eq(ml.length(fy), 1)))):
            if ml.ml_bool(ml.ml_eq(ml.length(fx), 1)):
                rowz = ml.roots(ml.ml_getfield(fx, 'rows'))
                colz = ml.roots(ml.ml_getfield(fy, 'cols'))
                for jj in ml.ml_iter(ml.ml_colon(1, ml.length(rowz))):
                    rr = ml.roots(ml.ml_get(fy, ml.ml_get(rowz, jj), ml.ML_COLON))
                    for kk in ml.ml_iter(ml.ml_colon(1, ml.length(rr))):
                        r = ml.ml_set_cow(r, ml.ml_horzcat(ml.ml_get(rowz, jj), ml.ml_get(rr, kk)), ml.ml_add(num, 1), ml.ML_COLON)
                        num = ml.ml_add(num, 1)
                for jj in ml.ml_iter(ml.ml_colon(1, ml.length(colz))):
                    rr = ml.roots(ml.ml_get(fy, ml.ML_COLON, ml.ml_get(colz, jj)))
                    for kk in ml.ml_iter(ml.ml_colon(1, ml.length(rr))):
                        r = ml.ml_set_cow(r, ml.ml_horzcat(ml.ml_get(rr, kk), ml.ml_get(colz, jj)), ml.ml_add(num, 1), ml.ML_COLON)
                        num = ml.ml_add(num, 1)
            elif ml.ml_bool(ml.ml_eq(ml.length(fy), 1)):
                rowz = ml.roots(ml.ml_getfield(fy, 'rows'))
                colz = ml.roots(ml.ml_getfield(fy, 'cols'))
                for jj in ml.ml_iter(ml.ml_colon(1, ml.length(rowz))):
                    ff = ml.ml_get(fx, ml.ml_get(rowz, jj), ml.ML_COLON)
                    rr = ml.roots(ff)
                    for kk in ml.ml_iter(ml.ml_colon(1, ml.length(rr))):
                        r = ml.ml_set_cow(r, ml.ml_horzcat(ml.ml_get(rowz, jj), ml.ml_get(rr, kk)), ml.ml_add(num, 1), ml.ML_COLON)
                        num = ml.ml_add(num, 1)
                for jj in ml.ml_iter(ml.ml_colon(1, ml.length(colz))):
                    rr = ml.roots(ml.ml_get(fx, ml.ML_COLON, ml.ml_get(colz, jj)))
                    for kk in ml.ml_iter(ml.ml_colon(1, ml.length(rr))):
                        r = ml.ml_set_cow(r, ml.ml_horzcat(ml.ml_get(rr, kk), ml.ml_get(colz, jj)), ml.ml_add(num, 1), ml.ML_COLON)
                        num = ml.ml_add(num, 1)
        else:
            N = 400
            NewtonFail = 0
            rfx = ml.roots(fx)
            rfy = ml.roots(fy)
            x = ml.linspace(ml.ml_neg(1), 1, N)
            r = ml.zeros(0, 2)
            num = 0
            Rx = ml.ml_get(rfx, ml.ml_get(x, ml.ML_COLON), ml.ML_COLON)
            Ry = ml.ml_get(rfy, ml.ml_get(x, ml.ML_COLON), ml.ML_COLON)
            if ml.ml_bool(ml.any(ml.ml_eq(ml.size(Rx), ml.ml_horzcat(1, 1)))):
                Rx = ml.ml_get(Rx, ml.ML_COLON)
            if ml.ml_bool(ml.any(ml.ml_eq(ml.size(Ry), ml.ml_horzcat(1, 1)))):
                Ry = ml.ml_get(Ry, ml.ML_COLON)
            for jj in ml.ml_iter(ml.ml_colon(1, ml.size(rfx, 2))):
                rx = ml.ml_get(Rx, ml.ML_COLON, jj)
                rlx = ml.real(rx)
                imx = ml.imag(rx)
                for kk in ml.ml_iter(ml.ml_colon(1, ml.size(rfy, 2))):
                    ry = ml.ml_get(Ry, ml.ML_COLON, kk)
                    _out_0, _out_1 = ml.ml_call_nargout(2, intersections, rlx, imx, ml.real(ry), ml.imag(ry))
                    x0 = _out_0
                    y0 = _out_1
                    if ml.ml_bool(ml.ml_not(ml.isempty(x0))):
                        r = ml.ml_set_cow(r, x0, ml.ml_colon(ml.ml_add(num, 1), ml.ml_add(num, ml.length(x0))), 1)
                        r = ml.ml_set_cow(r, y0, ml.ml_colon(ml.ml_add(num, 1), ml.ml_add(num, ml.length(x0))), 2)
                        num = ml.ml_add(num, ml.length(x0))
            f = fx
            g = fy
            fx = ml.diff(f, 1, 2)
            fy = ml.diff(f)
            gx = ml.diff(g, 1, 2)
            gy = ml.diff(g)
            J = (lambda fx=fx, fy=fy, gx=gx, gy=gy: ml.ml_anon((lambda x, y: ml.ml_vertcat(ml.ml_horzcat(ml.feval(fx, x, y), ml.feval(fy, x, y)), ml.ml_horzcat(ml.feval(gx, x, y), ml.feval(gy, x, y)))), '@(x,y)[feval(fx,x,y)feval(fy,x,y);feval(gx,x,y)feval(gy,x,y)]'))()
            warnstate = ml.warning('off', 'CHEBFUN:CHEBFUN2:NEWTON')
            for kk in ml.ml_iter(ml.ml_colon(1, ml.size(r, 1))):
                x0 = ml.ml_transpose(ml.ml_horzcat(ml.ml_get(r, kk, 1), ml.ml_get(r, kk, 2)))
                dx = 1
                iter = 1
                while ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.norm(dx), ml.ml_mtimes(10, tol))) and ml.ml_bool(ml.ml_lt(iter, 15)))):
                    dx = ml.ml_mldivide(ml.ml_get(J, ml.ml_get(x0, 1), ml.ml_get(x0, 2)), ml.ml_neg(ml.ml_vertcat(ml.feval(f, ml.ml_get(x0, 1), ml.ml_get(x0, 2)), ml.feval(g, ml.ml_get(x0, 1), ml.ml_get(x0, 2)))))
                    x0 = ml.ml_add(dx, x0)
                    iter = ml.ml_add(iter, 1)
                if ml.ml_bool(ml.ml_lt(ml.norm(dx), ml.ml_mtimes(10, ml.sqrt(tol)))):
                    r = ml.ml_set_cow(r, x0, kk, ml.ML_COLON)
                else:
                    NewtonFail = 1
            ml.warning(warnstate)
            if ml.ml_bool(NewtonFail):
                ml.warning('CHEBFUN:CHEBFUN2V:roots:newtonFail', 'Iterates may have diverged some of the computed roots may be not be accurate.')
        if ml.ml_bool(ml.ml_not(ml.isempty(r))):
            r = ml.ml_get(r, ml.ml_and(ml.ml_and(ml.ml_and(ml.ml_le(ml.ml_get(r, ml.ML_COLON, 1), ml.ml_add(ml.ml_get(dom, 2), tol)), ml.ml_ge(ml.ml_get(r, ml.ML_COLON, 1), ml.ml_sub(ml.ml_get(dom, 1), tol))), ml.ml_le(ml.ml_get(r, ml.ML_COLON, 2), ml.ml_add(ml.ml_get(dom, 4), tol))), ml.ml_ge(ml.ml_get(r, ml.ML_COLON, 2), ml.ml_sub(ml.ml_get(dom, 3), tol))), ml.ML_COLON)
        if ml.ml_bool(ml.ml_eq(num, 0)):
            xroots = ml.ml_empty()
            yroots = ml.ml_empty()
            return ml.ml_return_n(_nargout, xroots, yroots)
        xroots = ml.ml_get(r, ml.ML_COLON, 1)
        yroots = ml.ml_get(r, ml.ML_COLON, 2)
        return ml.ml_return_n(_nargout, xroots, yroots)

def intersections(x1: Any = _UNSET, y1: Any = _UNSET, x2: Any = _UNSET, y2: Any = _UNSET, robust: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (x1, y1, x2, y2, robust) if _a is not _UNSET])
        x0 = ml.ml_empty()
        y0 = ml.ml_empty()
        iout = ml.ml_empty()
        jout = ml.ml_empty()
        AA = ml.ml_empty()
        T = ml.ml_empty()
        i = ml.ml_empty()
        j = ml.ml_empty()
        overlap = ml.ml_empty()
        ml.narginchk(2, 5)
        _switch_val = _nargin
        if ml.ml_switch_match(_switch_val, 2):
            robust = ml.true
            x2 = x1
            y2 = y1
            self_intersect = ml.true
        elif ml.ml_switch_match(_switch_val, 3):
            robust = x2
            x2 = x1
            y2 = y1
            self_intersect = ml.true
        elif ml.ml_switch_match(_switch_val, 4):
            robust = ml.true
            self_intersect = ml.false
        elif ml.ml_switch_match(_switch_val, 5):
            self_intersect = ml.false
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.sum(ml.ml_gt(ml.size(x1), 1)), 1)) or ml.ml_bool(ml.ml_ne(ml.sum(ml.ml_gt(ml.size(y1), 1)), 1)))) or ml.ml_bool(ml.ml_ne(ml.length(x1), ml.length(y1))))):
            ml.error('CHEBFUN:CHEBFUN2:roots:intersections:badInputs1', 'X1 and Y1 must be equal-length vectors of at least 2 points.')
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.sum(ml.ml_gt(ml.size(x2), 1)), 1)) or ml.ml_bool(ml.ml_ne(ml.sum(ml.ml_gt(ml.size(y2), 1)), 1)))) or ml.ml_bool(ml.ml_ne(ml.length(x2), ml.length(y2))))):
            ml.error('CHEBFUN:CHEBFUN2:roots:intersections:badInputs2', 'X2 and Y2 must be equal-length vectors of at least 2 points.')
        x1 = ml.ml_get(x1, ml.ML_COLON)
        y1 = ml.ml_get(y1, ml.ML_COLON)
        x2 = ml.ml_get(x2, ml.ML_COLON)
        y2 = ml.ml_get(y2, ml.ML_COLON)
        n1 = ml.ml_sub(ml.length(x1), 1)
        n2 = ml.ml_sub(ml.length(x2), 1)
        xy1 = ml.ml_horzcat(x1, y1)
        xy2 = ml.ml_horzcat(x2, y2)
        dxy1 = ml.diff(xy1)
        dxy2 = ml.diff(xy2)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.find, ml.ml_and(ml.ml_and(ml.ml_and(ml.ml_le(ml.repmat(ml.min(ml.ml_get(x1, ml.ml_colon(1, ml.ml_sub(ml.ml_end(x1, 0, 1), 1))), ml.ml_get(x1, ml.ml_colon(2, ml.ml_end(x1, 0, 1)))), 1, n2), ml.repmat(ml.ml_transpose(ml.max(ml.ml_get(x2, ml.ml_colon(1, ml.ml_sub(ml.ml_end(x2, 0, 1), 1))), ml.ml_get(x2, ml.ml_colon(2, ml.ml_end(x2, 0, 1))))), n1, 1)), ml.ml_ge(ml.repmat(ml.max(ml.ml_get(x1, ml.ml_colon(1, ml.ml_sub(ml.ml_end(x1, 0, 1), 1))), ml.ml_get(x1, ml.ml_colon(2, ml.ml_end(x1, 0, 1)))), 1, n2), ml.repmat(ml.ml_transpose(ml.min(ml.ml_get(x2, ml.ml_colon(1, ml.ml_sub(ml.ml_end(x2, 0, 1), 1))), ml.ml_get(x2, ml.ml_colon(2, ml.ml_end(x2, 0, 1))))), n1, 1))), ml.ml_le(ml.repmat(ml.min(ml.ml_get(y1, ml.ml_colon(1, ml.ml_sub(ml.ml_end(y1, 0, 1), 1))), ml.ml_get(y1, ml.ml_colon(2, ml.ml_end(y1, 0, 1)))), 1, n2), ml.repmat(ml.ml_transpose(ml.max(ml.ml_get(y2, ml.ml_colon(1, ml.ml_sub(ml.ml_end(y2, 0, 1), 1))), ml.ml_get(y2, ml.ml_colon(2, ml.ml_end(y2, 0, 1))))), n1, 1))), ml.ml_ge(ml.repmat(ml.max(ml.ml_get(y1, ml.ml_colon(1, ml.ml_sub(ml.ml_end(y1, 0, 1), 1))), ml.ml_get(y1, ml.ml_colon(2, ml.ml_end(y1, 0, 1)))), 1, n2), ml.repmat(ml.ml_transpose(ml.min(ml.ml_get(y2, ml.ml_colon(1, ml.ml_sub(ml.ml_end(y2, 0, 1), 1))), ml.ml_get(y2, ml.ml_colon(2, ml.ml_end(y2, 0, 1))))), n1, 1))))
        i = _out_0
        j = _out_1
        i = ml.reshape(i, ml.ml_empty(), 1)
        j = ml.reshape(j, ml.ml_empty(), 1)
        if ml.ml_bool(self_intersect):
            remove = ml.ml_or(ml.isnan(ml.sum(ml.ml_add(ml.ml_get(dxy1, i, ml.ML_COLON), ml.ml_get(dxy2, j, ml.ML_COLON)), 2)), ml.ml_le(j, ml.ml_add(i, 1)))
        else:
            remove = ml.isnan(ml.sum(ml.ml_add(ml.ml_get(dxy1, i, ml.ML_COLON), ml.ml_get(dxy2, j, ml.ML_COLON)), 2))
        i = ml.ml_set_cow(i, ml.ml_empty(), remove)
        j = ml.ml_set_cow(j, ml.ml_empty(), remove)
        n = ml.length(i)
        T = ml.zeros(4, n)
        AA = ml.zeros(4, 4, n)
        AA = ml.ml_set_cow(AA, ml.ml_neg(1), ml.ml_horzcat(1, 2), 3, ml.ML_COLON)
        AA = ml.ml_set_cow(AA, ml.ml_neg(1), ml.ml_horzcat(3, 4), 4, ml.ML_COLON)
        AA = ml.ml_set_cow(AA, ml.ml_transpose(ml.ml_get(dxy1, i, ml.ML_COLON)), ml.ml_horzcat(1, 3), 1, ml.ML_COLON)
        AA = ml.ml_set_cow(AA, ml.ml_transpose(ml.ml_get(dxy2, j, ml.ML_COLON)), ml.ml_horzcat(2, 4), 2, ml.ML_COLON)
        B = ml.ml_neg(ml.ml_transpose(ml.ml_horzcat(ml.ml_get(x1, i), ml.ml_get(x2, j), ml.ml_get(y1, i), ml.ml_get(y2, j))))
        if ml.ml_bool(robust):
            overlap = ml.ml_false(n, 1)
            warning_state = ml.warning('off', 'MATLAB:singularMatrix')
            try:
                ml.lastwarn('')
                for k in ml.ml_iter(ml.ml_colon(1, n)):
                    T = ml.ml_set_cow(T, ml.ml_mldivide(ml.ml_get(AA, ml.ML_COLON, ml.ML_COLON, k), ml.ml_get(B, ml.ML_COLON, k)), ml.ML_COLON, k)
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.lastwarn)
                    unused = _out_0
                    last_warn = _out_1
                    ml.lastwarn('')
                    if ml.ml_bool(ml.strcmp(last_warn, 'MATLAB:singularMatrix')):
                        T = ml.ml_set_cow(T, ml.NaN, 1, k)
                        overlap = ml.ml_set_cow(overlap, ml.ml_lt(ml.rcond(ml.ml_vertcat(ml.ml_get(dxy1, ml.ml_get(i, k), ml.ML_COLON), ml.ml_sub(ml.ml_get(xy2, ml.ml_get(j, k), ml.ML_COLON), ml.ml_get(xy1, ml.ml_get(i, k), ml.ML_COLON)))), ml.eps), k)
                ml.warning(warning_state)
            except Exception as _raw_exc:
                err = ml.ml_wrap_exception(_raw_exc)
                ml.warning(warning_state)
                ml.rethrow(err)
            in_range = ml.ml_transpose(ml.ml_and(ml.ml_and(ml.ml_and(ml.ml_ge(ml.ml_get(T, 1, ml.ML_COLON), 0), ml.ml_ge(ml.ml_get(T, 2, ml.ML_COLON), 0)), ml.ml_le(ml.ml_get(T, 1, ml.ML_COLON), 1)), ml.ml_le(ml.ml_get(T, 2, ml.ML_COLON), 1)))
            if ml.ml_bool(ml.any(overlap)):
                ia = ml.ml_get(i, overlap)
                ja = ml.ml_get(j, overlap)
                T = ml.ml_set_cow(T, ml.ml_mrdivide(ml.ml_transpose(ml.ml_add(ml.max(ml.min(ml.ml_get(x1, ia), ml.ml_get(x1, ml.ml_add(ia, 1))), ml.min(ml.ml_get(x2, ja), ml.ml_get(x2, ml.ml_add(ja, 1)))), ml.min(ml.max(ml.ml_get(x1, ia), ml.ml_get(x1, ml.ml_add(ia, 1))), ml.max(ml.ml_get(x2, ja), ml.ml_get(x2, ml.ml_add(ja, 1)))))), 2), 3, overlap)
                T = ml.ml_set_cow(T, ml.ml_mrdivide(ml.ml_transpose(ml.ml_add(ml.max(ml.min(ml.ml_get(y1, ia), ml.ml_get(y1, ml.ml_add(ia, 1))), ml.min(ml.ml_get(y2, ja), ml.ml_get(y2, ml.ml_add(ja, 1)))), ml.min(ml.max(ml.ml_get(y1, ia), ml.ml_get(y1, ml.ml_add(ia, 1))), ml.max(ml.ml_get(y2, ja), ml.ml_get(y2, ml.ml_add(ja, 1)))))), 2), 4, overlap)
                selected = ml.ml_or(in_range, overlap)
            else:
                selected = in_range
            xy0 = ml.ml_transpose(ml.ml_get(T, ml.ml_colon(3, 4), selected))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.unique, xy0, 'rows')
            xy0 = _out_0
            index = _out_1
            x0 = ml.ml_get(xy0, ml.ML_COLON, 1)
            y0 = ml.ml_get(xy0, ml.ML_COLON, 2)
            if ml.ml_bool(ml.ml_gt(_nargout, 2)):
                sel_index = ml.find(selected)
                sel = ml.ml_get(sel_index, index)
                iout = ml.ml_add(ml.ml_get(i, sel), ml.ml_transpose(ml.ml_get(T, 1, sel)))
                jout = ml.ml_add(ml.ml_get(j, sel), ml.ml_transpose(ml.ml_get(T, 2, sel)))
        else:
            for k in ml.ml_iter(ml.ml_colon(1, n)):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.lu, ml.ml_get(AA, ml.ML_COLON, ml.ML_COLON, k))
                L = _out_0
                U = _out_1
                T = ml.ml_set_cow(T, ml.ml_mldivide(U, ml.ml_mldivide(L, ml.ml_get(B, ml.ML_COLON, k))), ml.ML_COLON, k)
            in_range = ml.ml_transpose(ml.ml_and(ml.ml_and(ml.ml_and(ml.ml_ge(ml.ml_get(T, 1, ml.ML_COLON), 0), ml.ml_ge(ml.ml_get(T, 2, ml.ML_COLON), 0)), ml.ml_lt(ml.ml_get(T, 1, ml.ML_COLON), 1)), ml.ml_lt(ml.ml_get(T, 2, ml.ML_COLON), 1)))
            x0 = ml.ml_transpose(ml.ml_get(T, 3, in_range))
            y0 = ml.ml_transpose(ml.ml_get(T, 4, in_range))
            if ml.ml_bool(ml.ml_gt(_nargout, 2)):
                iout = ml.ml_add(ml.ml_get(i, in_range), ml.ml_transpose(ml.ml_get(T, 1, in_range)))
                jout = ml.ml_add(ml.ml_get(j, in_range), ml.ml_transpose(ml.ml_get(T, 2, in_range)))
        return ml.ml_return_n(_nargout, x0, y0, iout, jout)

def mypoints(n: Any = _UNSET, dom: Any = _UNSET) -> Any:
    x = ml.ml_empty()
    tech = chebfunpref().tech()
    if ml.ml_bool(ml.ischar(tech)):
        tech = ml.eval(tech)
    if ml.ml_bool(ml.isa(tech, 'chebtech2')):
        x = chebpts(n, dom, 2)
    elif ml.ml_bool(ml.isa(tech, 'chebtech1')):
        x = chebpts(n, dom, 1)
    elif ml.ml_bool(ml.isa(tech, 'trigtech')):
        x = trigpts(n, dom)
    else:
        ml.error('CHEBFUN:CHEBFUN2V:roots:techType', 'Unrecognized technology')
    return x
