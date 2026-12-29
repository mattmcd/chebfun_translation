"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/spherefunv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class spherefunv(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.components = ml.ml_empty()
        obj.isTransposed = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'spherefunv'):
            return getattr(_arg0_cls, 'spherefunv')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(F: Any, *_varargin: Any) -> Any:
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        fh = ml.ml_empty()
        pass_ = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 0)) or ml.ml_bool(ml.isempty(varargin)))):
            return F
        if ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'spherefunv')):
            F = ml.ml_cell_get(varargin, 1)
            return F
        vectorize = 0
        for jj in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
            if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, jj), 'vectorize')):
                vectorize = 1
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), jj)
        component = 1
        for jj in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
            if ml.ml_bool(ml.iscell(ml.ml_cell_get(varargin, jj))):
                for kk in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_cell_get(varargin, jj)))):
                    fh = ml.ml_cell_set(fh, ml.ml_cell_get(ml.ml_cell_get(varargin, jj), kk), component)
                    component = ml.ml_add(component, 1)
            else:
                fh = ml.ml_cell_set(fh, ml.ml_cell_get(varargin, jj), component)
                component = ml.ml_add(component, 1)
        varargin = fh
        for jj in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
            if ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, jj), 'function_handle')):
                if ml.ml_bool(ml.ml_not(vectorize)):
                    newcheb = spherefun(ml.ml_cell_get(varargin, jj))
                else:
                    newcheb = spherefun(ml.ml_cell_get(varargin, jj), 'vectorize')
                fh = ml.ml_cell_set(fh, newcheb, jj)
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, jj), 'spherefun')):
                fh = ml.ml_cell_set(fh, ml.ml_cell_get(varargin, jj), jj)
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, jj), 'chebfun')):
                fh = ml.ml_cell_set(fh, spherefun(ml.ml_cell_get(varargin, jj)), jj)
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, jj), 'double')):
                fh = ml.ml_cell_set(fh, spherefun(ml.ml_cell_get(varargin, jj)), jj)
        if ml.ml_bool(ml.ml_gt(ml.numel(fh), 3)):
            ml.error('CHEBFUN:SPHEREFUNV:spherefunv:arrayValued', 'More than three components is not supported.')
        if ml.ml_bool(ml.ml_lt(ml.numel(fh), 3)):
            ml.error('CHEBFUN:SPHEREFUNV:spherefunv:arrayValued', 'Less than three components is not supported.')
        if ml.ml_bool(ml.ml_eq(ml.numel(fh), 0)):
            ml.error('CHEBFUN:SPHEREFUNV:spherefunv:empty', ml.ml_horzcat('The spherefunv constructor needs to be given', 'function handles or spherefun objects.'))
        pass_ = ml.zeros(ml.ml_sub(ml.numel(fh), 1), 1)
        for jj in ml.ml_iter(ml.ml_colon(2, ml.numel(fh))):
            pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('domainCheck', ml.ml_cell_get(fh, 1), ml.ml_cell_get(fh, jj)), ml.ml_sub(jj, 1))
        if ml.ml_bool(ml.ml_not(ml.all(pass_))):
            ml.error('SPHEREFUN:SPHEREFUNV:spherefunv:domainCheck', 'All spherefun objects need to have the same domain.')
        F = ml.ml_setfield(F, 'components', fh)
        F = ml.ml_setfield(F, 'isTransposed', 0)
        return F

# --- Bound standalone @ClassName/*.m methods ---
from . import coeffs2 as _m_coeffs2
spherefunv.coeffs2 = _m_coeffs2.coeffs2
from . import coeffs2spherefunv as _m_coeffs2spherefunv
spherefunv.coeffs2spherefunv = staticmethod(_m_coeffs2spherefunv.coeffs2spherefunv)
from . import coeffs2vals as _m_coeffs2vals
spherefunv.coeffs2vals = staticmethod(_m_coeffs2vals.coeffs2vals)
from . import compose as _m_compose
spherefunv.compose = _m_compose.compose
from . import conj as _m_conj
spherefunv.conj = _m_conj.conj
from . import cross as _m_cross
spherefunv.cross = _m_cross.cross
from . import ctranspose as _m_ctranspose
spherefunv.ctranspose = _m_ctranspose.ctranspose
from . import curl as _m_curl
spherefunv.curl = _m_curl.curl
from . import diff as _m_diff
spherefunv.diff = _m_diff.diff
from . import div as _m_div
spherefunv.div = _m_div.div
from . import divergence as _m_divergence
spherefunv.divergence = _m_divergence.divergence
from . import dot as _m_dot
spherefunv.dot = _m_dot.dot
from . import feval as _m_feval
spherefunv.feval = _m_feval.feval
from . import get as _m_get
spherefunv.get = _m_get.get
from . import helmholtzdecomp as _m_helmholtzdecomp
spherefunv.helmholtzdecomp = _m_helmholtzdecomp.helmholtzdecomp
from . import horzcat as _m_horzcat
spherefunv.horzcat = _m_horzcat.horzcat
from . import imag as _m_imag
spherefunv.imag = _m_imag.imag
from . import isempty as _m_isempty
spherefunv.isempty = _m_isempty.isempty
from . import ldivide as _m_ldivide
spherefunv.ldivide = _m_ldivide.ldivide
from . import minandmax2est as _m_minandmax2est
spherefunv.minandmax2est = _m_minandmax2est.minandmax2est
from . import minus as _m_minus
spherefunv.minus = _m_minus.minus
from . import mldivide as _m_mldivide
spherefunv.mldivide = _m_mldivide.mldivide
from . import mrdivide as _m_mrdivide
spherefunv.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
spherefunv.mtimes = _m_mtimes.mtimes
from . import norm as _m_norm
spherefunv.norm = _m_norm.norm
from . import normal as _m_normal
spherefunv.normal = _m_normal.normal
from . import plus as _m_plus
spherefunv.plus = _m_plus.plus
from . import power as _m_power
spherefunv.power = _m_power.power
from . import rdivide as _m_rdivide
spherefunv.rdivide = _m_rdivide.rdivide
from . import real as _m_real
spherefunv.real = _m_real.real
from . import size as _m_size
spherefunv.size = _m_size.size
from . import subsref as _m_subsref
spherefunv.subsref = _m_subsref.subsref
from . import tangent as _m_tangent
spherefunv.tangent = _m_tangent.tangent
from . import times as _m_times
spherefunv.times = _m_times.times
from . import transpose as _m_transpose
spherefunv.transpose = _m_transpose.transpose
from . import uminus as _m_uminus
spherefunv.uminus = _m_uminus.uminus
from . import unormal as _m_unormal
spherefunv.unormal = staticmethod(_m_unormal.unormal)
from . import uplus as _m_uplus
spherefunv.uplus = _m_uplus.uplus
from . import vals2coeffs as _m_vals2coeffs
spherefunv.vals2coeffs = staticmethod(_m_vals2coeffs.vals2coeffs)
from . import vertcat as _m_vertcat
spherefunv.vertcat = _m_vertcat.vertcat
from . import vort as _m_vort
spherefunv.vort = _m_vort.vort
from . import vorticity as _m_vorticity
spherefunv.vorticity = _m_vorticity.vorticity
from . import vscale as _m_vscale
spherefunv.vscale = _m_vscale.vscale

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return spherefunv.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return spherefunv.plus(other, self)
spherefunv.__add__ = _dunder_add
spherefunv.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return spherefunv.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return spherefunv.minus(other, self)
spherefunv.__sub__ = _dunder_sub
spherefunv.__rsub__ = _dunder_rsub
spherefunv.__neg__ = lambda self: spherefunv.uminus(self)
spherefunv.__pos__ = lambda self: spherefunv.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, spherefunv):
        return spherefunv.times(self, other)
    return spherefunv.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return spherefunv.mtimes(other, self)
spherefunv.__mul__ = _dunder_mul
spherefunv.__rmul__ = _dunder_rmul
spherefunv.__matmul__ = lambda self, other: spherefunv.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, spherefunv):
        return spherefunv.rdivide(self, other)
    return spherefunv.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return spherefunv.rdivide(other, self)
spherefunv.__truediv__ = _dunder_truediv
spherefunv.__rtruediv__ = _dunder_rtruediv
spherefunv.__mldivide__ = lambda self, other: spherefunv.mldivide(self, other)
spherefunv.__pow__ = lambda self, other: spherefunv.power(self, other)
spherefunv.__rpow__ = lambda self, other: spherefunv.power(other, self)
spherefunv.__call__ = lambda self, *args: spherefunv.feval(self, *args)
