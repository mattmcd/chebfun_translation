"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@domain/domain.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class domain(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'domain'):
            return getattr(_arg0_cls, 'domain')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(obj: Any, *_varargin: Any) -> Any:
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            data = ml.ml_empty()
        else:
            data = ml.ml_horzcat(*(varargin[0] if varargin else ()))
        obj = ml.double(data)
        return obj

    def validate(dom: Any) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            out = ml.ml_empty()
            out = ml.true
            if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isnumeric(dom))) or ml.ml_bool(ml.any(ml.isnan(dom))))):
                out = ml.false
            elif ml.ml_bool(ml.isempty(dom)):
                return out
            elif ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.size(dom, 1), 1)) or ml.ml_bool(ml.ml_lt(ml.size(dom, 2), 2)))):
                out = ml.false
            elif ml.ml_bool(ml.any(ml.ml_le(ml.diff(dom), 0))):
                out = ml.false
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(out, ml.false)) and ml.ml_bool(ml.ml_eq(_nargout, 0)))):
                ml.error('CHEBFUN:DOMAIN:domain:invalid', 'Ends must be a 1xM vector of ordered doubles.')
            return out

    def display(dom: Any) -> Any:
        ml.disp(ml.double(dom))
        return None

    def subsref(d: Any, s: Any = _UNSET) -> Any:
        out = ml.ml_empty()
        out = ml.subsref(d, s)
        out = ml.double(out)
        return out

    def sprintf(*_varargin: Any) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            varargin = [list(_varargin)] if _varargin else []
            varargout = ml.ml_cell()
            varargin = domain2double(*(varargin[0] if varargin else ()))
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.sprintf, *(varargin[0] if varargin else ())), _cell_idx)
            return ml.ml_unpack_varargout(varargout, _nargout)

    @staticmethod
    def toDouble(*_varargin: Any) -> Any:
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        for k in ml.ml_iter(ml.ml_colon(1, _nargin)):
            if ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, k), 'domain')):
                varargin = ml.ml_cell_set(varargin, ml.double(ml.ml_cell_get(varargin, k)), k)
        return varargin

# --- Bound standalone @ClassName/*.m methods ---
from . import cumsum as _m_cumsum
domain.cumsum = _m_cumsum.cumsum
from . import diag as _m_diag
domain.diag = _m_diag.diag
from . import diff as _m_diff
domain.diff = _m_diff.diff
from . import eye as _m_eye
domain.eye = _m_eye.eye
from . import feval as _m_feval
domain.feval = _m_feval.feval
from . import fred as _m_fred
domain.fred = _m_fred.fred
from . import interp1 as _m_interp1
domain.interp1 = _m_interp1.interp1
from . import merge as _m_merge
domain.merge = staticmethod(_m_merge.merge)
from . import ode113 as _m_ode113
domain.ode113 = _m_ode113.ode113
from . import ode15s as _m_ode15s
domain.ode15s = _m_ode15s.ode15s
from . import ode45 as _m_ode45
domain.ode45 = _m_ode45.ode45
from . import poly as _m_poly
domain.poly = _m_poly.poly
from . import polyfit as _m_polyfit
domain.polyfit = _m_polyfit.polyfit
from . import sum as _m_sum
domain.sum = _m_sum.sum
from . import volt as _m_volt
domain.volt = _m_volt.volt
from . import zeros as _m_zeros
domain.zeros = _m_zeros.zeros

# --- Auto-wired Python operator dunders ---
domain.__call__ = lambda self, *args: domain.feval(self, *args)
