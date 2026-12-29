"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/ode45.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ode45(F: Any = _UNSET, tspan: Any = _UNSET, init: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (F, tspan, init) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if tspan is not _UNSET:
            tspan = ml.ml_copy(tspan)
        varargout = ml.ml_cell()
        cheb_sol = ml.ml_empty()
        if ml.ml_bool(ml.isempty(F)):
            varargout = ml.ml_cell((ml.ml_empty(),))
            return ml.ml_unpack_varargout(varargout, _nargout)
        nF = ml.ml_getfield(F, 'nComponents')
        dom = ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), 'domain')
        prefs = chebfunpref()
        abstol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(prefs, 'techPrefs'), 'chebfuneps'))
        reltol = ml.ml_mtimes(1e8, abstol)
        ind = (lambda dom=dom: ml.ml_anon((lambda y: ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_ge(ml.ml_get(y, 1), ml.ml_get(dom, 1)), ml.ml_le(ml.ml_get(y, 1), ml.ml_get(dom, 2))), ml.ml_ge(ml.ml_get(y, 2), ml.ml_get(dom, 3))), ml.ml_le(ml.ml_get(y, 2), ml.ml_get(dom, 4)))), '@(y)(y(1)>=dom(1)).*(y(1)<=dom(2)).*(y(2)>=dom(3)).*(y(2)<=dom(4))'))()
        g = (lambda F=F, ind=ind: ml.ml_anon((lambda t, y: ml.ml_times(ml.feval(F, ml.ml_get(y, 1), ml.ml_get(y, 2)), ml.ml_get(ind, y))), '@(t,y)feval(F,y(1),y(2)).*ind(y)'))()
        if ml.ml_bool(ml.ml_eq(_nargin, 3)):
            opts = ml.odeset('RelTol', reltol, 'AbsTol', abstol)
            sol = ml.ode45(g, tspan, init, opts)
        else:
            opts = ml.odeset('RelTol', reltol, 'AbsTol', abstol)
            opts = ml.odeset(opts, *(varargin[0] if varargin else ()))
            sol = ml.ode45(g, tspan, init, opts)
        tvec = ml.ml_getfield(sol, 'x')
        if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(ml.ml_get(tvec, ml.ml_end(tvec, 0, 1)), ml.ml_get(tspan, ml.ml_end(tspan, 0, 1)))), abstol)):
            for jj in ml.ml_iter(ml.ml_colon(ml.length(tspan), 1, ml.ml_neg(1))):
                if ml.ml_bool(ml.ml_le(ml.ml_get(tvec, ml.ml_end(tvec, 0, 1)), ml.ml_get(tspan, jj))):
                    tspan = ml.ml_set_cow(tspan, ml.ml_empty(), jj)
            tspan = ml.ml_horzcat(tspan, ml.ml_get(tvec, ml.ml_end(tvec, 0, 1)))
        if ml.ml_bool(ml.isfield(sol, 'xe')):
            tvec = ml.ml_getfield(sol, 'xe')
            if ml.ml_bool(ml.ml_not(ml.isempty(tvec))):
                tspan = ml.ml_horzcat(tspan, tvec)
                tspan = ml.unique(ml.sort(tspan))
        t = chebfun(ml.ml_get(tspan, ml.ml_horzcat(1, ml.ml_end(tspan, 0, 1))), tspan)
        if ml.ml_bool(ml.any(ml.any(ml.isnan(ml.ml_getfield(sol, 'y'))))):
            ml.error('CHEBFUN:CHEBFUN2V:ode45:nan', 'IVP returned NaN, try shorter time domain.')
        else:
            ys = ml.ml_getfield(sol, 'y')
        if ml.ml_bool(ml.ml_eq(ml.size(ys, 2), 2)):
            y = chebfun(ml.ml_add(ml.ml_add(ml.ml_get(ys, ml.ML_COLON, 1), ml.ml_mtimes(1j, ml.ml_get(ys, ml.ML_COLON, 2))), ml.ml_mtimes(ml.eps, 1j)), tspan)
        else:
            y = chebfun(ml.ml_add(ml.ml_add(ml.ml_transpose(ml.ml_get(ys, 1, ml.ML_COLON)), ml.ml_mtimes(1j, ml.ml_transpose(ml.ml_get(ys, 2, ml.ML_COLON)))), ml.ml_mtimes(ml.eps, 1j)), tspan)
        if ml.ml_bool(ml.ml_eq(nF, 3)):
            if ml.ml_bool(ml.ml_eq(ml.size(ys, 2), 2)):
                y = chebfun(ys, tspan)
            else:
                y = chebfun(ml.ml_transpose(ys), tspan)
        if ml.ml_bool(ml.ml_gt(_nargout, 1)):
            if ml.ml_bool(ml.ml_eq(_nargout, 2)):
                varargout = ml.ml_cell((t, y))
            else:
                varargout = ml.ml_cell((t, y, ml.ml_getfield(sol, 'x'), ml.ml_getfield(sol, 'y'), ml.ml_getfield(sol, 'ie')))
        elif ml.ml_bool(ml.ml_eq(_nargout, 1)):
            cheb_sol = sol
            cheb_sol = ml.ml_setfield(cheb_sol, 'x', t)
            cheb_sol = ml.ml_setfield(cheb_sol, 'y', y)
            varargout = ml.ml_cell((cheb_sol,))
        return ml.ml_unpack_varargout(varargout, _nargout)
