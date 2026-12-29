"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/displayInfoInit.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def displayInfoInit(u0: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        displayFig = ml.ml_empty()
        displayTimer = ml.ml_empty()
        display = ml.ml_getfield(pref, 'display')
        plotMode = ml.ml_getfield(pref, 'plotting')
        if ml.ml_bool(ml.strcmpi(display, 'iter')):
            initString = ml.ml_horzcat('Iter.   || du ||   Contraction    ', 'stepsize   len(du)   len(u)')
            ml.fprintf(initString)
            dashString = ml.repmat('-', 1, 62)
            ml.fprintf('\\n%s\\n', dashString)
        if ml.ml_bool(ml.ml_not(ml.strcmpi(plotMode, 'off'))):
            displayFig = ml.figure('name', 'BVP solver convergence')
            ml.plot(chebfun(u0), '.-')
            ml.title('Initial guess of solution', 'Fontsize', 12)
            ml.drawnow()
            if ml.ml_bool(ml.strcmpi(plotMode, 'pause')):
                pause
        else:
            displayFig = ml.ml_empty()
        displayTimer = ml.tic()
        return ml.ml_return_n(_nargout, displayFig, displayTimer)
