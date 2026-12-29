"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/ballfunv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class ballfunv(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.comp = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'ballfunv'):
            return getattr(_arg0_cls, 'ballfunv')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(F: Any, *_varargin: Any) -> Any:
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        fh = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 0)) or ml.ml_bool(ml.isempty(varargin)))):
            F = ml.ml_setfield(F, 'comp', ml.ml_cell())
            return F
        if ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'ballfunv')):
            F = ml.ml_cell_get(varargin, 1)
            return F
        if ml.ml_bool(ml.ml_lt(ml.numel(varargin), 2)):
            ml.error('BALLFUNV:ballfunv', 'Less than three components is not supported.')
        if ml.ml_bool(ml.ml_gt(ml.numel(varargin), 5)):
            ml.error('BALLFUNV:ballfunv', 'More than four components is not supported.')
        if ml.ml_bool(ml.ml_eq(ml.numel(varargin), 3)):
            for jj in ml.ml_iter(ml.ml_colon(1, 3)):
                if ml.ml_bool(ml.ml_eq(ml.isa(ml.ml_cell_get(varargin, jj), 'ballfun'), 0)):
                    varargin = ml.ml_cell_set(varargin, ballfun(ml.ml_cell_get(varargin, jj)), jj)
            fh = ml.ml_cell_set(fh, ml.ml_cell_get(varargin, 1), 1)
            fh = ml.ml_cell_set(fh, ml.ml_cell_get(varargin, 2), 2)
            fh = ml.ml_cell_set(fh, ml.ml_cell_get(varargin, 3), 3)
        if ml.ml_bool(ml.ml_eq(ml.numel(varargin), 4)):
            if ml.ml_bool((ml.ml_bool(ml.strcmp(ml.ml_cell_get(varargin, 4), 'spherical')) or ml.ml_bool(ml.strcmp(ml.ml_cell_get(varargin, 4), 'polar')))):
                fh = ml.ml_cell_set(fh, ballfun(ml.ml_cell_get(varargin, 1), 'spherical'), 1)
                fh = ml.ml_cell_set(fh, ballfun(ml.ml_cell_get(varargin, 2), 'spherical'), 2)
                fh = ml.ml_cell_set(fh, ballfun(ml.ml_cell_get(varargin, 3), 'spherical'), 3)
            else:
                ml.error('BALLFUNV:ballfunv', 'Input arguments not supported')
        F = ml.ml_setfield(F, 'comp', fh)
        return F

# --- Bound standalone @ClassName/*.m methods ---
from . import HelmholtzDecomposition as _m_HelmholtzDecomposition
ballfunv.HelmholtzDecomposition = _m_HelmholtzDecomposition.HelmholtzDecomposition
from . import PT2ballfunv as _m_PT2ballfunv
ballfunv.PT2ballfunv = staticmethod(_m_PT2ballfunv.PT2ballfunv)
from . import PTdecomposition as _m_PTdecomposition
ballfunv.PTdecomposition = _m_PTdecomposition.PTdecomposition
from . import conj as _m_conj
ballfunv.conj = _m_conj.conj
from . import cross as _m_cross
ballfunv.cross = _m_cross.cross
from . import curl as _m_curl
ballfunv.curl = _m_curl.curl
from . import div as _m_div
ballfunv.div = _m_div.div
from . import divergence as _m_divergence
ballfunv.divergence = _m_divergence.divergence
from . import dot as _m_dot
ballfunv.dot = _m_dot.dot
from . import feval as _m_feval
ballfunv.feval = _m_feval.feval
from . import fevalm as _m_fevalm
ballfunv.fevalm = _m_fevalm.fevalm
from . import get as _m_get
ballfunv.get = _m_get.get
from . import imag as _m_imag
ballfunv.imag = _m_imag.imag
from . import isempty as _m_isempty
ballfunv.isempty = _m_isempty.isempty
from . import isequal as _m_isequal
ballfunv.isequal = _m_isequal.isequal
from . import iszero as _m_iszero
ballfunv.iszero = _m_iszero.iszero
from . import laplacian as _m_laplacian
ballfunv.laplacian = _m_laplacian.laplacian
from . import minus as _m_minus
ballfunv.minus = _m_minus.minus
from . import mrdivide as _m_mrdivide
ballfunv.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
ballfunv.mtimes = _m_mtimes.mtimes
from . import norm as _m_norm
ballfunv.norm = _m_norm.norm
from . import plus as _m_plus
ballfunv.plus = _m_plus.plus
from . import power as _m_power
ballfunv.power = _m_power.power
from . import real as _m_real
ballfunv.real = _m_real.real
from . import size as _m_size
ballfunv.size = _m_size.size
from . import subsref as _m_subsref
ballfunv.subsref = _m_subsref.subsref
from . import times as _m_times
ballfunv.times = _m_times.times
from . import uminus as _m_uminus
ballfunv.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
ballfunv.uplus = _m_uplus.uplus

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return ballfunv.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return ballfunv.plus(other, self)
ballfunv.__add__ = _dunder_add
ballfunv.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return ballfunv.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return ballfunv.minus(other, self)
ballfunv.__sub__ = _dunder_sub
ballfunv.__rsub__ = _dunder_rsub
ballfunv.__neg__ = lambda self: ballfunv.uminus(self)
ballfunv.__pos__ = lambda self: ballfunv.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, ballfunv):
        return ballfunv.times(self, other)
    return ballfunv.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return ballfunv.mtimes(other, self)
ballfunv.__mul__ = _dunder_mul
ballfunv.__rmul__ = _dunder_rmul
ballfunv.__matmul__ = lambda self, other: ballfunv.mtimes(self, other)
ballfunv.__truediv__ = lambda self, other: ballfunv.mrdivide(self, other)
ballfunv.__pow__ = lambda self, other: ballfunv.power(self, other)
ballfunv.__rpow__ = lambda self, other: ballfunv.power(other, self)
ballfunv.__call__ = lambda self, *args: ballfunv.feval(self, *args)
