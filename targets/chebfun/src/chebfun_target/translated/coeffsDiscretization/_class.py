"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@coeffsDiscretization/coeffsDiscretization.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.opDiscretization._class import opDiscretization as opDiscretization
from chebfun_target.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class coeffsDiscretization(opDiscretization):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'coeffsDiscretization'):
            return getattr(_arg0_cls, 'coeffsDiscretization')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(disc: Any, source: Any = _UNSET, dimension: Any = _UNSET, dom: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (source, dimension, dom) if _a is not _UNSET])
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 0)) or ml.ml_bool(ml.isempty(source)))):
            return disc
        disc = ml.ml_setfield(disc, 'source', source)
        disc = ml.ml_setfield(disc, 'domain', ml.ml_getfield(source, 'domain'))
        disc = ml.ml_setfield(disc, 'coeffs', disc.getCoeffs(source))
        disc = ml.ml_setfield(disc, 'dimAdjust', disc.getDimAdjust(source))
        disc = ml.ml_setfield(disc, 'projOrder', disc.getProjOrder(source))
        disc = ml.ml_setfield(disc, 'outputSpace', disc.getOutputSpace(source))
        if ml.ml_bool(ml.ml_gt(_nargin, 1)):
            disc = ml.ml_setfield(disc, 'dimension', dimension)
        if ml.ml_bool(ml.ml_gt(_nargin, 2)):
            disc = ml.ml_setfield(disc, 'domain', domain.merge(dom, ml.ml_getfield(disc, 'domain')))
        return disc

    @staticmethod
    def dimensionValues(pref: Any = _UNSET) -> Any:
        dimVals = ml.ml_empty()
        minPow = ml.log2(ml.ml_getfield(pref, 'minDimension'))
        maxPow = ml.log2(ml.ml_getfield(pref, 'maxDimension'))
        if ml.ml_bool(ml.ml_gt(minPow, maxPow)):
            ml.error('CHEBFUN:COEFFSDISCRETIZATION:dimensionValues', ml.ml_horzcat('Minimum discretiation specified is greater than ', 'maximum discretization specified'))
        powVec = ml.ml_colon(minPow, maxPow)
        dimVals = ml.round(ml.ml_power(2, powVec))
        return dimVals

    def convertOperator(*_varargin: Any) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            varargin = [list(_varargin)] if _varargin else []
            varargout = ml.ml_cell()
            ml.error('COEFFSDISCRETIZATION:instantiate:fail', ml.ml_horzcat('Cannot represent this operator. ', 'Suggest you use VALSDISCRETIZATION.'))
            return ml.ml_unpack_varargout(varargout, _nargout)

# --- Bound standalone @ClassName/*.m methods ---
from . import expm as _m_expm
coeffsDiscretization.expm = _m_expm.expm
from . import extractBlock as _m_extractBlock
coeffsDiscretization.extractBlock = _m_extractBlock.extractBlock
from . import getCoeffs as _m_getCoeffs
coeffsDiscretization.getCoeffs = staticmethod(_m_getCoeffs.getCoeffs)
from . import getOutputSpace as _m_getOutputSpace
coeffsDiscretization.getOutputSpace = staticmethod(_m_getOutputSpace.getOutputSpace)
from . import instantiate as _m_instantiate
coeffsDiscretization.instantiate = _m_instantiate.instantiate
from . import merge as _m_merge
coeffsDiscretization.merge = _m_merge.merge
from . import scale as _m_scale
coeffsDiscretization.scale = _m_scale.scale
from . import sptoeplitz as _m_sptoeplitz
coeffsDiscretization.sptoeplitz = staticmethod(_m_sptoeplitz.sptoeplitz)
