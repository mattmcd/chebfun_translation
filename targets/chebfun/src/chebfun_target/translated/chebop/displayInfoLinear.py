"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/displayInfoLinear.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def displayInfoLinear(u: Any = _UNSET, normRes: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (u, normRes, pref) if _a is not _UNSET])
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            pref = cheboppref()
        display = ml.ml_getfield(pref, 'display')
        plotMode = ml.ml_getfield(pref, 'plotting')
        if ml.ml_bool((ml.ml_bool(ml.strcmp(display, 'iter')) or ml.ml_bool(ml.strcmp(display, 'final')))):
            dashString = ml.repmat('-', 1, 62)
            ml.fprintf('%s\\n', dashString)
            if ml.ml_bool(ml.isa(u, 'chebmatrix')):
                l = ml.max(ml.cellfun(ml.length, ml.ml_getfield(u, 'blocks')))
            else:
                l = ml.length(u)
            ml.fprintf('Linear equation detected. Converged in one step.\\n')
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmpi(ml.func2str(ml.ml_getfield(pref, 'discretization')), 'coeffs')) or ml.ml_bool(ml.isequal(ml.ml_getfield(pref, 'discretization'), ultraS)))) or ml.ml_bool(ml.isequal(ml.ml_getfield(pref, 'discretization'), trigspec)))):
                discString = 'Coefficients'
            else:
                discString = 'Values'
            ml.fprintf('Discretization basis used: %s. \\n', discString)
            ml.fprintf('Length of solution: %i.\\n', l)
            ml.fprintf('Norm of residual: %.2e.\\n', normRes)
            ml.fprintf('%s\\n', dashString)
        if ml.ml_bool(ml.ml_not(ml.strcmpi(plotMode, 'off'))):
            figure
            h = ml.plot(chebfun(u), '.-')
            ml.title('Solution of linear ODE')
        else:
            h = ml.ml_empty()
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            varargout = ml.ml_cell((h,))
        return ml.ml_unpack_varargout(varargout, _nargout)
