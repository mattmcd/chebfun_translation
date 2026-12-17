"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/simplifyDeltas.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def simplifyDeltas(f: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, pref) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(pref)))):
        pref = chebfunpref()
    elif ml.ml_bool(ml.ml_not(ml.isa(pref, 'chebfunpref'))):
        deltaTol = pref
        pref = chebfunpref()
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'deltaPrefs'), 'deltaTol', deltaTol)
        pref = ml.ml_setfield(pref, 'deltaPrefs', _nested_tmp)
    deltaLoc = ml.ml_getfield(f, 'deltaLoc')
    deltaMag = ml.ml_getfield(f, 'deltaMag')
    _out_0, _out_1 = ml.ml_call_nargout(2, deltafun.mergeColumns, deltaMag, deltaLoc, pref)
    deltaMag = _out_0
    deltaLoc = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, deltafun.cleanColumns, deltaMag, deltaLoc, pref)
    deltaMag = _out_0
    deltaLoc = _out_1
    deltaMag = deltafun.cleanRows(deltaMag, pref)
    if ml.ml_bool((ml.ml_bool(ml.isempty(deltaLoc)) or ml.ml_bool(ml.isempty(deltaMag)))):
        f = ml.ml_getfield(f, 'funPart')
        return f
    f = ml.ml_setfield(f, 'deltaLoc', deltaLoc)
    f = ml.ml_setfield(f, 'deltaMag', deltaMag)
    return f
