"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc2/equationPoints.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
valsDiscretization = LazySymbol('chebfun_target.translated.valsDiscretization._class', 'valsDiscretization')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def equationPoints(disc: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        pointsFun = (lambda n: chebtech1.chebpts(n))
        _cell_idx = ml.ml_colon(1, _nargout)
        varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), valsDiscretization.points, disc, pointsFun), _cell_idx)
        return ml.ml_unpack_varargout(varargout, _nargout)
