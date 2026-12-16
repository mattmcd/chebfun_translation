"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc2/functionPoints.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
valsDiscretization = LazySymbol('chebfun_target.translated.valsDiscretization._class', 'valsDiscretization')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def functionPoints(disc: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        pointsFun = (lambda n: chebtech2.chebpts(n))
        varargout = ml.ml_cell_set(varargout, valsDiscretization.points(disc, pointsFun), ml.ml_colon(1, _nargout))
        return ml.ml_unpack_varargout(varargout, _nargout)
