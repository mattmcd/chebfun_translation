"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/private/openFigInCurrentFigure.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def openFigInCurrentFigure(figfile: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    hgcf = ml.gcf()
    ml.clf()
    ml.set(hgcf, 'NextPlot', 'add')
    h = openfig(figfile, 'invisible')
    copyobj(allchild(h), hgcf)
    ml.delete(h)
    h = hgcf
    return h
