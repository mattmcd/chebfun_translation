"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@opDiscretization/opDiscretization.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class opDiscretization(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.source = ml.ml_empty()
        obj.domain = ml.ml_empty()
        obj.dimension = ml.ml_empty()
        obj.dimAdjust = ml.ml_empty()
        obj.projOrder = ml.ml_empty()
        obj.numIntervals = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return obj

    def get_numIntervals(disc: Any) -> Any:
        n = ml.ml_empty()
        n = ml.ml_sub(ml.length(ml.ml_getfield(disc, 'domain')), 1)
        return n

    def isempty(disc: Any) -> Any:
        t = ml.ml_empty()
        t = ml.isempty(ml.ml_getfield(disc, 'source'))
        return t

    def isFactored(disc: Any) -> Any:
        t = ml.ml_empty()
        t = ml.false
        return t

    def mldivide(disc: Any, A: Any = _UNSET, b: Any = _UNSET) -> Any:
        _nargout = ml.nargout()
        with ml.nargout_context(1):
            x = ml.ml_empty()
            x = ml.ml_mldivide(A, b)
            return ml.ml_return_n(_nargout, x, disc)

# --- Bound standalone @ClassName/*.m methods ---
from . import extractBlock as _m_extractBlock
opDiscretization.extractBlock = _m_extractBlock.extractBlock
from . import getConstraints as _m_getConstraints
opDiscretization.getConstraints = _m_getConstraints.getConstraints
from . import getDimAdjust as _m_getDimAdjust
opDiscretization.getDimAdjust = staticmethod(_m_getDimAdjust.getDimAdjust)
from . import getProjOrder as _m_getProjOrder
opDiscretization.getProjOrder = staticmethod(_m_getProjOrder.getProjOrder)
from . import mat2fun as _m_mat2fun
opDiscretization.mat2fun = _m_mat2fun.mat2fun
from . import mat2poly as _m_mat2poly
opDiscretization.mat2poly = _m_mat2poly.mat2poly
from . import matrix as _m_matrix
opDiscretization.matrix = _m_matrix.matrix
from . import merge as _m_merge
opDiscretization.merge = _m_merge.merge
from . import partition as _m_partition
opDiscretization.partition = _m_partition.partition
from . import testConvergence as _m_testConvergence
opDiscretization.testConvergence = _m_testConvergence.testConvergence
from . import whichInterval as _m_whichInterval
opDiscretization.whichInterval = _m_whichInterval.whichInterval

# --- Auto-wired Python operator dunders ---
opDiscretization.__mldivide__ = lambda self, other: opDiscretization.mldivide(self, other)
