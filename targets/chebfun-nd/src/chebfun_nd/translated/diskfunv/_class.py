"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/diskfunv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class diskfunv(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.components = ml.ml_empty()
        obj.isTransposed = ml.ml_empty()
        obj.domain = ml.ml_empty()
        obj.nComponents = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'diskfunv'):
            return getattr(_arg0_cls, 'diskfunv')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(F: Any, *_varargin: Any) -> Any:
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        fh = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 0)) or ml.ml_bool(ml.isempty(varargin)))):
            return F
        if ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'diskfunv')):
            F = ml.ml_cell_get(varargin, 1)
            return F
        dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, 1)
        vectorize = 0
        for jj in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
            if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, jj), 'vectorize')):
                vectorize = 1
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), jj)
                break
        if ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'function_handle')) or ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 2), 'function_handle')))):
            coordset = 'cart'
            for jj in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
                if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, jj), 'polar')):
                    coordset = 'polar'
                    varargin = ml.ml_set_cow(varargin, ml.ml_empty(), jj)
                    break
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
        if ml.ml_bool(ml.ml_lt(ml.numel(fh), 2)):
            ml.error('CHEBFUN:DISKFUNV:diskfunv:arrayValued', 'Less than two components is not supported.')
        if ml.ml_bool(ml.ml_gt(ml.numel(fh), 2)):
            ml.error('CHEBFUN:DISKFUNV:diskfunv:arrayValued', 'More than two components is not supported.')
        for jj in ml.ml_iter(ml.ml_colon(1, 2)):
            if ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, jj), 'function_handle')):
                if ml.ml_bool(ml.ml_not(vectorize)):
                    newcheb = diskfun(ml.ml_cell_get(varargin, jj), coordset)
                else:
                    newcheb = diskfun(ml.ml_cell_get(varargin, jj), 'vectorize', coordset)
                fh = ml.ml_cell_set(fh, newcheb, jj)
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, jj), 'diskfun')):
                fh = ml.ml_cell_set(fh, ml.ml_cell_get(varargin, jj), jj)
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, jj), 'chebfun')):
                fh = ml.ml_cell_set(fh, diskfun(ml.ml_cell_get(varargin, jj)), jj)
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, jj), 'double')):
                fh = ml.ml_cell_set(fh, diskfun(ml.ml_cell_get(varargin, jj)), jj)
        F = ml.ml_setfield(F, 'components', fh)
        F = ml.ml_setfield(F, 'isTransposed', 0)
        F = ml.ml_setfield(F, 'domain', dom)
        F = ml.ml_setfield(F, 'nComponents', ml.numel(fh))
        return F

# --- Bound standalone @ClassName/*.m methods ---
from . import coeffs2 as _m_coeffs2
diskfunv.coeffs2 = _m_coeffs2.coeffs2
from . import coeffs2diskfunv as _m_coeffs2diskfunv
diskfunv.coeffs2diskfunv = staticmethod(_m_coeffs2diskfunv.coeffs2diskfunv)
from . import coeffs2vals as _m_coeffs2vals
diskfunv.coeffs2vals = staticmethod(_m_coeffs2vals.coeffs2vals)
from . import compose as _m_compose
diskfunv.compose = _m_compose.compose
from . import conj as _m_conj
diskfunv.conj = _m_conj.conj
from . import cross as _m_cross
diskfunv.cross = _m_cross.cross
from . import ctranspose as _m_ctranspose
diskfunv.ctranspose = _m_ctranspose.ctranspose
from . import curl as _m_curl
diskfunv.curl = _m_curl.curl
from . import diff as _m_diff
diskfunv.diff = _m_diff.diff
from . import diffx as _m_diffx
diskfunv.diffx = _m_diffx.diffx
from . import diffy as _m_diffy
diskfunv.diffy = _m_diffy.diffy
from . import div as _m_div
diskfunv.div = _m_div.div
from . import divergence as _m_divergence
diskfunv.divergence = _m_divergence.divergence
from . import divgrad as _m_divgrad
diskfunv.divgrad = _m_divgrad.divgrad
from . import dot as _m_dot
diskfunv.dot = _m_dot.dot
from . import feval as _m_feval
diskfunv.feval = _m_feval.feval
from . import get as _m_get
diskfunv.get = _m_get.get
from . import horzcat as _m_horzcat
diskfunv.horzcat = _m_horzcat.horzcat
from . import imag as _m_imag
diskfunv.imag = _m_imag.imag
from . import isempty as _m_isempty
diskfunv.isempty = _m_isempty.isempty
from . import jacobian as _m_jacobian
diskfunv.jacobian = _m_jacobian.jacobian
from . import laplacian as _m_laplacian
diskfunv.laplacian = _m_laplacian.laplacian
from . import ldivide as _m_ldivide
diskfunv.ldivide = _m_ldivide.ldivide
from . import minandmax2est as _m_minandmax2est
diskfunv.minandmax2est = _m_minandmax2est.minandmax2est
from . import minus as _m_minus
diskfunv.minus = _m_minus.minus
from . import mldivide as _m_mldivide
diskfunv.mldivide = _m_mldivide.mldivide
from . import mrdivide as _m_mrdivide
diskfunv.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
diskfunv.mtimes = _m_mtimes.mtimes
from . import norm as _m_norm
diskfunv.norm = _m_norm.norm
from . import plus as _m_plus
diskfunv.plus = _m_plus.plus
from . import power as _m_power
diskfunv.power = _m_power.power
from . import rdivide as _m_rdivide
diskfunv.rdivide = _m_rdivide.rdivide
from . import real as _m_real
diskfunv.real = _m_real.real
from . import roots as _m_roots
diskfunv.roots = _m_roots.roots
from . import size as _m_size
diskfunv.size = _m_size.size
from . import subsref as _m_subsref
diskfunv.subsref = _m_subsref.subsref
from . import times as _m_times
diskfunv.times = _m_times.times
from . import transpose as _m_transpose
diskfunv.transpose = _m_transpose.transpose
from . import uminus as _m_uminus
diskfunv.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
diskfunv.uplus = _m_uplus.uplus
from . import vals2coeffs as _m_vals2coeffs
diskfunv.vals2coeffs = staticmethod(_m_vals2coeffs.vals2coeffs)
from . import vscale as _m_vscale
diskfunv.vscale = _m_vscale.vscale

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return diskfunv.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return diskfunv.plus(other, self)
diskfunv.__add__ = _dunder_add
diskfunv.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return diskfunv.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return diskfunv.minus(other, self)
diskfunv.__sub__ = _dunder_sub
diskfunv.__rsub__ = _dunder_rsub
diskfunv.__neg__ = lambda self: diskfunv.uminus(self)
diskfunv.__pos__ = lambda self: diskfunv.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, diskfunv):
        return diskfunv.times(self, other)
    return diskfunv.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return diskfunv.mtimes(other, self)
diskfunv.__mul__ = _dunder_mul
diskfunv.__rmul__ = _dunder_rmul
diskfunv.__matmul__ = lambda self, other: diskfunv.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, diskfunv):
        return diskfunv.rdivide(self, other)
    return diskfunv.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return diskfunv.rdivide(other, self)
diskfunv.__truediv__ = _dunder_truediv
diskfunv.__rtruediv__ = _dunder_rtruediv
diskfunv.__mldivide__ = lambda self, other: diskfunv.mldivide(self, other)
diskfunv.__pow__ = lambda self, other: diskfunv.power(self, other)
diskfunv.__rpow__ = lambda self, other: diskfunv.power(other, self)
diskfunv.__call__ = lambda self, *args: diskfunv.feval(self, *args)
