"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/displayInfoFinal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def displayInfoFinal(u: Any = _UNSET, delta: Any = _UNSET, iterNo: Any = _UNSET, errEstDE: Any = _UNSET, errEstBC: Any = _UNSET, displayFig: Any = _UNSET, displayTimer: Any = _UNSET, pref: Any = _UNSET) -> Any:
    display = ml.ml_getfield(pref, 'display')
    plotMode = ml.ml_getfield(pref, 'plotting')
    if ml.ml_bool((ml.ml_bool(ml.strcmp(display, 'iter')) or ml.ml_bool(ml.strcmp(display, 'final')))):
        dashString = ml.repmat('-', 1, 62)
        ml.fprintf('%s\\n', dashString)
        if ml.ml_bool(ml.ml_eq(iterNo, 1)):
            ml.fprintf("Newton's method converged in 1 iteration.\\n")
        else:
            ml.fprintf("Newton's method converged in %i iterations.\\n", iterNo)
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmpi(ml.func2str(ml.ml_getfield(pref, 'discretization')), 'coeffs')) or ml.ml_bool(ml.isequal(ml.ml_getfield(pref, 'discretization'), ultraS)))) or ml.ml_bool(ml.isequal(ml.ml_getfield(pref, 'discretization'), trigspec)))):
            discString = 'Coefficients'
        else:
            discString = 'Values'
        ml.fprintf('Discretization basis used: %s. \\n', discString)
        ml.fprintf(ml.ml_horzcat('Final error estimate: %.2e (differential equation) \\n', '%30.2e (boundary conditions). \\n\\n'), errEstDE, errEstBC)
    if ml.ml_bool(ml.ml_not(ml.strcmpi(plotMode, 'off'))):
        ml.figure(displayFig)
        ml.subplot(2, 1, 1)
        ml.plot(chebfun(u), '.-')
        ml.title('Solution at the end of Newton iteration')
        ml.subplot(2, 1, 2)
        ml.plot(chebfun(delta), '.-')
        ml.title('Final correction step')
    return None
