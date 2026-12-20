"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/quantumstates.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def quantumstates(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        L = ml.ml_empty()
        W = ml.ml_empty()
        noplot = ml.strcmpi(ml.ml_cell_get(varargin, _nargin), 'noplot')
        nargin1 = _nargin
        if ml.ml_bool(noplot):
            nargin1 = ml.ml_sub(nargin1, 1)
        V = ml.ml_cell_get(varargin, 1)
        n = 10
        h = 0.1
        if ml.ml_bool(ml.ml_eq(nargin1, 3)):
            n = ml.ml_cell_get(varargin, 2)
            h = ml.ml_cell_get(varargin, 3)
        if ml.ml_bool(ml.ml_eq(nargin1, 2)):
            v2 = ml.ml_cell_get(varargin, 2)
            if ml.ml_bool(ml.ml_eq(v2, ml.round(v2))):
                n = v2
            else:
                h = v2
        _out_0, _out_1 = ml.ml_call_nargout(2, domain, V)
        xmin = _out_0
        xmax = _out_1
        L = chebop(ml.ml_horzcat(xmin, xmax))
        istrig = ml.ml_dispatch('isPeriodicTech', V)
        if ml.ml_bool(istrig):
            L = ml.ml_setfield(L, 'bc', 'periodic')
        else:
            L = ml.ml_setfield(L, 'lbc', 0)
            L = ml.ml_setfield(L, 'rbc', 0)
        L = ml.ml_setfield(L, 'op', (lambda V=V, h=h: (lambda x, u: ml.ml_add(ml.ml_mtimes(ml.ml_neg(ml.ml_mpower(h, 2)), ml.diff(u, 2)), ml.ml_times(V, u))))())
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, L, n, 'sr')
        U = _out_0
        D = _out_1
        d = ml.diag(D)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, d)
        d = _out_0
        ii = _out_1
        U = ml.ml_get(U, ml.ML_COLON, ii)
        if ml.ml_bool(ml.ml_eq(_nargout, 2)):
            varargout = ml.ml_cell((U, ml.diag(d)))
        else:
            varargout = ml.ml_cell((d,))
        if ml.ml_bool(noplot):
            return ml.ml_unpack_varargout(varargout, _nargout)
        holdState = ml.ishold()
        LW = 'linewidth'
        lw = 1
        ml.plot(V, 'k', LW, lw, 'jumpline', '-k')
        # command: hold on
        s = ml.sprintf('h = %4g      %d eigenstates', h, n)
        ml.title(s, 'fontsize', 12)
        ymax = ml.max(d)
        ymin = ml.min(V)
        ydiff = ml.ml_sub(ymax, ymin)
        ymax = ml.ml_add(ymax, ml.ml_mtimes(0.2, ydiff))
        ymin = ml.ml_sub(ymin, ml.ml_mtimes(0, ydiff))
        Vxmin = ml.feval(V, xmin)
        Vxmax = ml.feval(V, xmax)
        if ml.ml_bool(ml.ml_not(istrig)):
            if ml.ml_bool(ml.ml_gt(ymax, Vxmin)):
                ml.plot(ml.ml_mtimes(xmin, ml.ml_horzcat(1, 1)), ml.ml_horzcat(ymax, Vxmin), 'k', LW, lw)
            if ml.ml_bool(ml.ml_gt(ymax, Vxmax)):
                ml.plot(ml.ml_mtimes(xmax, ml.ml_horzcat(1, 1)), ml.ml_horzcat(ymax, Vxmax), 'k', LW, lw)
        dx = ml.ml_mtimes(0.05, ml.ml_sub(xmax, xmin))
        dy = ml.ml_mrdivide(ml.ml_mtimes(0.25, ydiff), ml.max(5, n))
        W = ml.ml_mtimes(dy, U)
        W = ml.num2cell(W)
        for j in ml.ml_iter(ml.ml_colon(1, n)):
            umm = ml.minandmax(ml.ml_cell_get(W, j))
            if ml.ml_bool(ml.ml_lt(ml.ml_get(umm, 2), ml.ml_neg(ml.ml_get(umm, 1)))):
                W = ml.ml_cell_set(W, ml.ml_neg(ml.ml_cell_get(W, j)), j)
            W = ml.ml_cell_set(W, ml.ml_add(ml.ml_cell_get(W, j), ml.ml_get(d, j)), j)
        W = ml.ml_horzcat(*ml.ml_cell_expand(W))
        ml.plot(W, LW, lw)
        ml.plot(V, 'k', LW, lw, 'jumpline', '-k')
        if ml.ml_bool(ml.ml_not(istrig)):
            if ml.ml_bool(ml.ml_gt(ymax, Vxmin)):
                ml.plot(ml.ml_mtimes(xmin, ml.ml_horzcat(1, 1)), ml.ml_horzcat(ymax, Vxmin), 'k', LW, lw)
            if ml.ml_bool(ml.ml_gt(ymax, Vxmax)):
                ml.plot(ml.ml_mtimes(xmax, ml.ml_horzcat(1, 1)), ml.ml_horzcat(ymax, Vxmax), 'k', LW, lw)
        ml.axis(ml.ml_horzcat(ml.ml_sub(xmin, dx), ml.ml_add(xmax, dx), ml.ml_sub(ymin, dy), ymax))
        ml.drawnow()
        if ml.ml_bool(ml.ml_not(holdState)):
            # command: hold off
            pass
        return ml.ml_unpack_varargout(varargout, _nargout)
