"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/displayInfoIter.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def displayInfoIter(u: Any = _UNSET, delta: Any = _UNSET, iterNo: Any = _UNSET, normDelta: Any = _UNSET, cFactor: Any = _UNSET, lenDelta: Any = _UNSET, lambda_: Any = _UNSET, lenu: Any = _UNSET, displayFig: Any = _UNSET, displayTimer: Any = _UNSET, pref: Any = _UNSET) -> Any:
    display = ml.ml_getfield(pref, 'display')
    plotMode = ml.ml_getfield(pref, 'plotting')
    if ml.ml_bool(ml.strcmpi(display, 'iter')):
        if ml.ml_bool(ml.ml_eq(lambda_, 1)):
            iterString = ml.sprintf(' %2.2d %12.2e %12.2e %11.4f %7i %9i ', iterNo, normDelta, cFactor, lambda_, lenDelta, lenu)
        else:
            iterString = ml.sprintf(' %2.2d %12.2e %12.2e %12.2e %6i %9i ', iterNo, normDelta, cFactor, lambda_, lenDelta, lenu)
        ml.fprintf(iterString)
        ml.fprintf('\\n')
    if ml.ml_bool(ml.ml_not(ml.strcmpi(plotMode, 'off'))):
        if ml.ml_bool(ml.strcmpi(plotMode, 'pause')):
            pause
        elif ml.ml_bool(ml.isnumeric(plotMode)):
            ml.pause(ml.ml_sub(plotMode, ml.toc(displayTimer)))
        ml.figure(displayFig)
        ml.subplot(2, 1, 1)
        ml.plot(chebfun(u), '.-')
        ml.title('Current solution', 'Fontsize', 12)
        ml.subplot(2, 1, 2)
        ml.plot(chebfun(delta), '.-')
        ml.title('Current correction step', 'Fontsize', 12)
        ml.drawnow()
        displayTimer = ml.tic()
    return displayTimer
