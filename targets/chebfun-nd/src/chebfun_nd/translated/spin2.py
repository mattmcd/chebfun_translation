"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/spin2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spinop2 = LazySymbol('chebfun_nd.translated.spinop2._class', 'spinop2')
spinoperator = LazySymbol('chebfun_nd.translated.spinoperator._class', 'spinoperator')
spinpref2 = LazySymbol('chebfun_nd.translated.spinpref2._class', 'spinpref2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def spin2(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        uout = ml.ml_empty()
        tout = ml.ml_empty()
        pref = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            try:
                spinop2(ml.ml_cell_get(varargin, 1))
            except Exception:
                ml.error('Unrecognized PDE. See HELP/SPINSPHERE for the list of PDEs.')
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, parseInputs, ml.ml_cell_get(varargin, 1))
            S = _out_0
            N = _out_1
            dt = _out_2
            pref = _out_3
            varargin = ml.ml_cell_set(varargin, S, 1)
            varargin = ml.ml_cell_set(varargin, N, 2)
            varargin = ml.ml_cell_set(varargin, dt, 3)
            varargin = ml.ml_cell_set(varargin, pref, 4)
        elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.isa(ml.ml_cell_get(varargin, 1), 'char'), 1)) and ml.ml_bool(ml.ml_eq(ml.isa(ml.ml_cell_get(varargin, 2), 'char'), 1)))):
                _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, parseInputs, ml.ml_cell_get(varargin, 1))
                S = _out_0
                N = _out_1
                dt = _out_2
                pref = _out_3
                setattr(pref, str(ml.ml_cell_get(varargin, 2)), ml.ml_cell_get(varargin, 3))
                varargin = ml.ml_cell_set(varargin, S, 1)
                varargin = ml.ml_cell_set(varargin, N, 2)
                varargin = ml.ml_cell_set(varargin, dt, 3)
                varargin = ml.ml_cell_set(varargin, pref, 4)
        elif ml.ml_bool(ml.ml_eq(_nargin, 4)):
            pass
        elif ml.ml_bool(ml.ml_ge(_nargin, 5)):
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.isa(ml.ml_cell_get(varargin, 1), 'char'), 1)) and ml.ml_bool(ml.ml_eq(ml.isa(ml.ml_cell_get(varargin, 2), 'char'), 1)))):
                _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, parseInputs, ml.ml_cell_get(varargin, 1))
                S = _out_0
                N = _out_1
                dt = _out_2
                pref = _out_3
                j = 2
                while ml.ml_bool(ml.ml_lt(j, _nargin)):
                    setattr(pref, str(ml.ml_cell_get(varargin, j)), ml.ml_cell_get(varargin, ml.ml_add(j, 1)))
                    varargin = ml.ml_cell_set(varargin, ml.ml_empty(), j)
                    varargin = ml.ml_cell_set(varargin, ml.ml_empty(), ml.ml_add(j, 1))
                    j = ml.ml_add(j, 2)
                varargin = ml.ml_cell_set(varargin, S, 1)
                varargin = ml.ml_cell_set(varargin, N, 2)
                varargin = ml.ml_cell_set(varargin, dt, 3)
                varargin = ml.ml_cell_set(varargin, pref, 4)
                varargin = ml.ml_get(varargin, ml.ml_not(ml.cellfun(ml.isempty, varargin)))
            else:
                pref = spinpref2()
                j = 4
                while ml.ml_bool(ml.ml_lt(j, _nargin)):
                    setattr(pref, str(ml.ml_cell_get(varargin, j)), ml.ml_cell_get(varargin, ml.ml_add(j, 1)))
                    varargin = ml.ml_cell_set(varargin, ml.ml_empty(), j)
                    varargin = ml.ml_cell_set(varargin, ml.ml_empty(), ml.ml_add(j, 1))
                    j = ml.ml_add(j, 2)
                varargin = ml.ml_cell_set(varargin, pref, 4)
                varargin = ml.ml_get(varargin, ml.ml_not(ml.cellfun(ml.isempty, varargin)))
        _out_0, _out_1 = ml.ml_call_nargout(2, spinoperator.solvepde, *(varargin[0] if varargin else ()))
        uout = _out_0
        tout = _out_1
        return ml.ml_return_n(_nargout, uout, tout)

def parseInputs(pdechar: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        S = ml.ml_empty()
        N = ml.ml_empty()
        dt = ml.ml_empty()
        pref = ml.ml_empty()
        pref = spinpref2()
        S = spinop2(pdechar)
        if ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'GL'), 1)):
            dt = 1e-1
            N = 128
            pref = ml.ml_setfield(pref, 'Clim', ml.ml_horzcat(ml.ml_neg(1), 1))
            pref = ml.ml_setfield(pref, 'iterplot', 2)
            pref = ml.ml_setfield(pref, 'Nplot', 256)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'GS'), 1)):
            dt = 5
            N = 64
            pref = ml.ml_setfield(pref, 'Clim', ml.ml_horzcat(0.25, 0.8, 0, 0.35))
            pref = ml.ml_setfield(pref, 'iterplot', 10)
            pref = ml.ml_setfield(pref, 'Nplot', 128)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'GSspots'), 1)):
            dt = 2
            N = 64
            pref = ml.ml_setfield(pref, 'Clim', ml.ml_horzcat(0.25, 0.85, 0, 0.35))
            pref = ml.ml_setfield(pref, 'iterplot', 25)
            pref = ml.ml_setfield(pref, 'Nplot', 128)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'SCHNAK'), 1)):
            dt = 5e-1
            N = 64
            pref = ml.ml_setfield(pref, 'Clim', ml.ml_horzcat(0.7, 1.7, 0.65, 1.05))
            pref = ml.ml_setfield(pref, 'iterplot', 10)
            pref = ml.ml_setfield(pref, 'Nplot', 128)
        elif ml.ml_bool(ml.ml_eq(ml.strcmpi(pdechar, 'SH'), 1)):
            dt = 1
            N = 128
            pref = ml.ml_setfield(pref, 'Clim', ml.ml_horzcat(ml.ml_neg(0.4), 0.5))
            pref = ml.ml_setfield(pref, 'iterplot', 4)
            pref = ml.ml_setfield(pref, 'Nplot', 256)
        return ml.ml_return_n(_nargout, S, N, dt, pref)
