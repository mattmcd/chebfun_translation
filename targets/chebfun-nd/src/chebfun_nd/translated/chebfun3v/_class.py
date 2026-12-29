"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/chebfun3v.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class chebfun3v(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.components = ml.ml_empty()
        obj.nComponents = ml.ml_empty()
        obj.isTransposed = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'chebfun3v'):
            return getattr(_arg0_cls, 'chebfun3v')(*args)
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
        if ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'chebfun3v')):
            F = ml.ml_cell_get(varargin, 1)
            return F
        domain = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1)
        for jj in ml.ml_iter(ml.ml_colon(1, ml.numel(varargin))):
            if ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, jj), 'double')) and ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_cell_get(varargin, jj)), 6)))):
                domain = ml.ml_cell_get(varargin, jj)
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), jj)
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, jj), 'chebfun3')):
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
                    newcheb = chebfun3(ml.ml_cell_get(varargin, jj), domain)
                else:
                    newcheb = chebfun3(ml.ml_cell_get(varargin, jj), domain, 'vectorize')
                fh = ml.ml_cell_set(fh, newcheb, jj)
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, jj), 'chebfun3')):
                fh = ml.ml_cell_set(fh, ml.ml_cell_get(varargin, jj), jj)
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, jj), 'double')):
                fh = ml.ml_cell_set(fh, chebfun3(ml.ml_cell_get(varargin, jj), domain), jj)
        if ml.ml_bool(ml.ml_gt(ml.numel(fh), 3)):
            ml.error('CHEBFUN:CHEBFUN3V:arrayValued', 'More than three components is not supported.')
        if ml.ml_bool(ml.ml_eq(ml.numel(fh), 0)):
            ml.error('CHEBFUN:CHEBFUN3V:empty', ml.ml_horzcat('The Chebfun3 constructor needs to be given function ', 'handles or chebfun3 objects.'))
        pass_ = ml.zeros(ml.ml_sub(ml.numel(fh), 1), 1)
        for jj in ml.ml_iter(ml.ml_colon(2, ml.numel(fh))):
            pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('domainCheck', ml.ml_cell_get(fh, 1), ml.ml_cell_get(fh, jj)), ml.ml_sub(jj, 1))
        if ml.ml_bool(ml.ml_not(ml.all(pass_))):
            ml.error('CHEBFUN:CHEBFUN3V:domainCheck', 'All chebfun3 objects need to have the same domain.')
        F = ml.ml_setfield(F, 'components', fh)
        F = ml.ml_setfield(F, 'nComponents', ml.numel(fh))
        F = ml.ml_setfield(F, 'isTransposed', 0)
        return F

# --- Bound standalone @ClassName/*.m methods ---
from . import compose as _m_compose
chebfun3v.compose = _m_compose.compose
from . import conj as _m_conj
chebfun3v.conj = _m_conj.conj
from . import cross as _m_cross
chebfun3v.cross = _m_cross.cross
from . import ctranspose as _m_ctranspose
chebfun3v.ctranspose = _m_ctranspose.ctranspose
from . import curl as _m_curl
chebfun3v.curl = _m_curl.curl
from . import diff as _m_diff
chebfun3v.diff = _m_diff.diff
from . import diffx as _m_diffx
chebfun3v.diffx = _m_diffx.diffx
from . import diffy as _m_diffy
chebfun3v.diffy = _m_diffy.diffy
from . import diffz as _m_diffz
chebfun3v.diffz = _m_diffz.diffz
from . import div as _m_div
chebfun3v.div = _m_div.div
from . import divergence as _m_divergence
chebfun3v.divergence = _m_divergence.divergence
from . import divgrad as _m_divgrad
chebfun3v.divgrad = _m_divgrad.divgrad
from . import dot as _m_dot
chebfun3v.dot = _m_dot.dot
from . import feval as _m_feval
chebfun3v.feval = _m_feval.feval
from . import get as _m_get
chebfun3v.get = _m_get.get
from . import horzcat as _m_horzcat
chebfun3v.horzcat = _m_horzcat.horzcat
from . import imag as _m_imag
chebfun3v.imag = _m_imag.imag
from . import integral as _m_integral
chebfun3v.integral = _m_integral.integral
from . import integral2 as _m_integral2
chebfun3v.integral2 = _m_integral2.integral2
from . import isPeriodicTech as _m_isPeriodicTech
chebfun3v.isPeriodicTech = _m_isPeriodicTech.isPeriodicTech
from . import isempty as _m_isempty
chebfun3v.isempty = _m_isempty.isempty
from . import isreal as _m_isreal
chebfun3v.isreal = _m_isreal.isreal
from . import jacobian as _m_jacobian
chebfun3v.jacobian = _m_jacobian.jacobian
from . import lap as _m_lap
chebfun3v.lap = _m_lap.lap
from . import laplacian as _m_laplacian
chebfun3v.laplacian = _m_laplacian.laplacian
from . import ldivide as _m_ldivide
chebfun3v.ldivide = _m_ldivide.ldivide
from . import minandmax3est as _m_minandmax3est
chebfun3v.minandmax3est = _m_minandmax3est.minandmax3est
from . import minus as _m_minus
chebfun3v.minus = _m_minus.minus
from . import mldivide as _m_mldivide
chebfun3v.mldivide = _m_mldivide.mldivide
from . import mrdivide as _m_mrdivide
chebfun3v.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
chebfun3v.mtimes = _m_mtimes.mtimes
from . import norm as _m_norm
chebfun3v.norm = _m_norm.norm
from . import plus as _m_plus
chebfun3v.plus = _m_plus.plus
from . import power as _m_power
chebfun3v.power = _m_power.power
from . import rdivide as _m_rdivide
chebfun3v.rdivide = _m_rdivide.rdivide
from . import real as _m_real
chebfun3v.real = _m_real.real
from . import root as _m_root
chebfun3v.root = _m_root.root
from . import roots as _m_roots
chebfun3v.roots = _m_roots.roots
from . import size as _m_size
chebfun3v.size = _m_size.size
from . import subsref as _m_subsref
chebfun3v.subsref = _m_subsref.subsref
from . import times as _m_times
chebfun3v.times = _m_times.times
from . import transpose as _m_transpose
chebfun3v.transpose = _m_transpose.transpose
from . import uminus as _m_uminus
chebfun3v.uminus = _m_uminus.uminus
from . import uplus as _m_uplus
chebfun3v.uplus = _m_uplus.uplus
from . import vertcat as _m_vertcat
chebfun3v.vertcat = _m_vertcat.vertcat
from . import vscale as _m_vscale
chebfun3v.vscale = _m_vscale.vscale

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return chebfun3v.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return chebfun3v.plus(other, self)
chebfun3v.__add__ = _dunder_add
chebfun3v.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return chebfun3v.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return chebfun3v.minus(other, self)
chebfun3v.__sub__ = _dunder_sub
chebfun3v.__rsub__ = _dunder_rsub
chebfun3v.__neg__ = lambda self: chebfun3v.uminus(self)
chebfun3v.__pos__ = lambda self: chebfun3v.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, chebfun3v):
        return chebfun3v.times(self, other)
    return chebfun3v.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return chebfun3v.mtimes(other, self)
chebfun3v.__mul__ = _dunder_mul
chebfun3v.__rmul__ = _dunder_rmul
chebfun3v.__matmul__ = lambda self, other: chebfun3v.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, chebfun3v):
        return chebfun3v.rdivide(self, other)
    return chebfun3v.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return chebfun3v.rdivide(other, self)
chebfun3v.__truediv__ = _dunder_truediv
chebfun3v.__rtruediv__ = _dunder_rtruediv
chebfun3v.__mldivide__ = lambda self, other: chebfun3v.mldivide(self, other)
chebfun3v.__pow__ = lambda self, other: chebfun3v.power(self, other)
chebfun3v.__rpow__ = lambda self, other: chebfun3v.power(other, self)
chebfun3v.__call__ = lambda self, *args: chebfun3v.feval(self, *args)
