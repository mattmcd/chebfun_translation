"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/determineDiscretization.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
trigcolloc = LazySymbol('chebfun_target.translated.trigcolloc._class', 'trigcolloc')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def determineDiscretization(N: Any = _UNSET, lengthDom: Any = _UNSET, pref: Any = _UNSET) -> Any:
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    if ml.ml_bool(ml.isa(ml.ml_getfield(pref, 'discretization'), 'char')):
        if ml.ml_bool(ml.strcmpi(ml.ml_getfield(pref, 'discretization'), 'values')):
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_getfield(N, 'bc'), 'char')) and ml.ml_bool(ml.strcmpi(ml.ml_getfield(N, 'bc'), 'periodic')))) and ml.ml_bool(ml.ml_lt(lengthDom, 3)))):
                pref = ml.ml_setfield(pref, 'discretization', trigcolloc)
            else:
                pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
        elif ml.ml_bool(ml.strcmpi(ml.ml_getfield(pref, 'discretization'), 'coeffs')):
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(ml.ml_getfield(N, 'bc'), 'char')) and ml.ml_bool(ml.strcmpi(ml.ml_getfield(N, 'bc'), 'periodic')))) and ml.ml_bool(ml.ml_lt(lengthDom, 3)))):
                pref = ml.ml_setfield(pref, 'discretization', trigspec)
            else:
                pref = ml.ml_setfield(pref, 'discretization', ultraS)
        else:
            ml.error('CHEBFUN:CHEBOP:solvebvp:determineDiscretization', 'PREF.DISCRETIZATION should be VALUES or COEFFS.\\n')
    else:
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isequal(ml.ml_getfield(pref, 'discretization'), trigcolloc)) or ml.ml_bool(ml.isequal(ml.ml_getfield(pref, 'discretization'), trigspec)))) and ml.ml_bool(ml.ml_gt(lengthDom, 2)))):
            ml.error('CHEBFUN:CHEBOP:solvebvp:breakpointsInDomain', ml.ml_horzcat('Problems with periodic boundary conditions where breakpoints \\n', 'are present cannot be solved with the TRIGCOLLOC/TRIGSPEC class.\\n', 'Please change the discretization to CHEBCOLLOC1/2 or ULTRAS.'))
    return pref
