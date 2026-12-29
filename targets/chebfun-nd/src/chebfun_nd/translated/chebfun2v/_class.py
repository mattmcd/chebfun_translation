"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/chebfun2v.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class chebfun2v(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.components = ml.ml_empty()
        obj.nComponents = ml.ml_empty()
        obj.isTransposed = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'chebfun2v'):
            return getattr(_arg0_cls, 'chebfun2v')(*args)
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
        if ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'chebfun2v')):
            F = ml.ml_cell_get(varargin, 1)
            return F
        domain = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)
        for jj in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
            if ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, jj), 'double')) and ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_cell_get(varargin, jj)), 4)))):
                domain = ml.ml_cell_get(varargin, jj)
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), jj)
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, jj), 'chebfun2')):
                domain = ml.ml_getfield(ml.ml_cell_get(varargin, jj), 'domain')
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
                    newcheb = chebfun2(ml.ml_cell_get(varargin, jj), domain)
                else:
                    newcheb = chebfun2(ml.ml_cell_get(varargin, jj), domain, 'vectorize')
                fh = ml.ml_cell_set(fh, newcheb, jj)
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, jj), 'chebfun2')):
                fh = ml.ml_cell_set(fh, ml.ml_cell_get(varargin, jj), jj)
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, jj), 'double')):
                fh = ml.ml_cell_set(fh, chebfun2(ml.ml_cell_get(varargin, jj), domain), jj)
        if ml.ml_bool(ml.ml_gt(ml.numel(fh), 3)):
            ml.error('CHEBFUN:CHEBFUN2V:chebfun2v:arrayValued', 'More than three components is not supported.')
        if ml.ml_bool(ml.ml_eq(ml.numel(fh), 0)):
            ml.error('CHEBFUN:CHEBFUN2V:chebfun2v:empty', 'The Chebfun2 constructor needs to be given function handles or chebfun2 objects.')
        pass_ = ml.zeros(ml.ml_sub(ml.numel(fh), 1), 1)
        for jj in ml.ml_iter(ml.ml_colon(2, ml.numel(fh))):
            pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('domainCheck', ml.ml_cell_get(fh, 1), ml.ml_cell_get(fh, jj)), ml.ml_sub(jj, 1))
        if ml.ml_bool(ml.ml_not(ml.all(pass_))):
            ml.error('CHEBFUN:CHEBFUN2V:chebfun2v:domainCheck', 'All chebfun2 objects need to have the same domain.')
        F = ml.ml_setfield(F, 'components', fh)
        F = ml.ml_setfield(F, 'nComponents', ml.numel(fh))
        F = ml.ml_setfield(F, 'isTransposed', 0)
        return F

# --- Bound standalone @ClassName/*.m methods ---
from . import coeffs2 as _m_coeffs2
chebfun2v.coeffs2 = _m_coeffs2.coeffs2
from . import coeffs2chebfun2v as _m_coeffs2chebfun2v
chebfun2v.coeffs2chebfun2v = staticmethod(_m_coeffs2chebfun2v.coeffs2chebfun2v)
from . import coeffs2vals as _m_coeffs2vals
chebfun2v.coeffs2vals = staticmethod(_m_coeffs2vals.coeffs2vals)
from . import compose as _m_compose
chebfun2v.compose = _m_compose.compose
from . import conj as _m_conj
chebfun2v.conj = _m_conj.conj
from . import cross as _m_cross
chebfun2v.cross = _m_cross.cross
from . import ctranspose as _m_ctranspose
chebfun2v.ctranspose = _m_ctranspose.ctranspose
from . import curl as _m_curl
chebfun2v.curl = _m_curl.curl
from . import diff as _m_diff
chebfun2v.diff = _m_diff.diff
from . import diffx as _m_diffx
chebfun2v.diffx = _m_diffx.diffx
from . import diffy as _m_diffy
chebfun2v.diffy = _m_diffy.diffy
from . import div as _m_div
chebfun2v.div = _m_div.div
from . import divergence as _m_divergence
chebfun2v.divergence = _m_divergence.divergence
from . import divgrad as _m_divgrad
chebfun2v.divgrad = _m_divgrad.divgrad
from . import dot as _m_dot
chebfun2v.dot = _m_dot.dot
from . import feval as _m_feval
chebfun2v.feval = _m_feval.feval
from . import get as _m_get
chebfun2v.get = _m_get.get
from . import horzcat as _m_horzcat
chebfun2v.horzcat = _m_horzcat.horzcat
from . import imag as _m_imag
chebfun2v.imag = _m_imag.imag
from . import integral as _m_integral
chebfun2v.integral = _m_integral.integral
from . import isPeriodicTech as _m_isPeriodicTech
chebfun2v.isPeriodicTech = _m_isPeriodicTech.isPeriodicTech
from . import isempty as _m_isempty
chebfun2v.isempty = _m_isempty.isempty
from . import isreal as _m_isreal
chebfun2v.isreal = _m_isreal.isreal
from . import jacobian as _m_jacobian
chebfun2v.jacobian = _m_jacobian.jacobian
from . import laplacian as _m_laplacian
chebfun2v.laplacian = _m_laplacian.laplacian
from . import ldivide as _m_ldivide
chebfun2v.ldivide = _m_ldivide.ldivide
from . import minandmax2est as _m_minandmax2est
chebfun2v.minandmax2est = _m_minandmax2est.minandmax2est
from . import minus as _m_minus
chebfun2v.minus = _m_minus.minus
from . import mldivide as _m_mldivide
chebfun2v.mldivide = _m_mldivide.mldivide
from . import mrdivide as _m_mrdivide
chebfun2v.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
chebfun2v.mtimes = _m_mtimes.mtimes
from . import norm as _m_norm
chebfun2v.norm = _m_norm.norm
from . import normal as _m_normal
chebfun2v.normal = _m_normal.normal
from . import ode45 as _m_ode45
chebfun2v.ode45 = _m_ode45.ode45
from . import plus as _m_plus
chebfun2v.plus = _m_plus.plus
from . import power as _m_power
chebfun2v.power = _m_power.power
from . import rdivide as _m_rdivide
chebfun2v.rdivide = _m_rdivide.rdivide
from . import real as _m_real
chebfun2v.real = _m_real.real
from . import roots as _m_roots
chebfun2v.roots = _m_roots.roots
from . import size as _m_size
chebfun2v.size = _m_size.size
from . import subsref as _m_subsref
chebfun2v.subsref = _m_subsref.subsref
from . import times as _m_times
chebfun2v.times = _m_times.times
from . import transpose as _m_transpose
chebfun2v.transpose = _m_transpose.transpose
from . import uminus as _m_uminus
chebfun2v.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
chebfun2v.uplus = _m_uplus.uplus
from . import vals2coeffs as _m_vals2coeffs
chebfun2v.vals2coeffs = staticmethod(_m_vals2coeffs.vals2coeffs)
from . import vertcat as _m_vertcat
chebfun2v.vertcat = _m_vertcat.vertcat
from . import vscale as _m_vscale
chebfun2v.vscale = _m_vscale.vscale

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return chebfun2v.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return chebfun2v.plus(other, self)
chebfun2v.__add__ = _dunder_add
chebfun2v.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return chebfun2v.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return chebfun2v.minus(other, self)
chebfun2v.__sub__ = _dunder_sub
chebfun2v.__rsub__ = _dunder_rsub
chebfun2v.__neg__ = lambda self: chebfun2v.uminus(self)
chebfun2v.__pos__ = lambda self: chebfun2v.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, chebfun2v):
        return chebfun2v.times(self, other)
    return chebfun2v.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return chebfun2v.mtimes(other, self)
chebfun2v.__mul__ = _dunder_mul
chebfun2v.__rmul__ = _dunder_rmul
chebfun2v.__matmul__ = lambda self, other: chebfun2v.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, chebfun2v):
        return chebfun2v.rdivide(self, other)
    return chebfun2v.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return chebfun2v.rdivide(other, self)
chebfun2v.__truediv__ = _dunder_truediv
chebfun2v.__rtruediv__ = _dunder_rtruediv
chebfun2v.__mldivide__ = lambda self, other: chebfun2v.mldivide(self, other)
chebfun2v.__pow__ = lambda self, other: chebfun2v.power(self, other)
chebfun2v.__rpow__ = lambda self, other: chebfun2v.power(other, self)
chebfun2v.__call__ = lambda self, *args: chebfun2v.feval(self, *args)
