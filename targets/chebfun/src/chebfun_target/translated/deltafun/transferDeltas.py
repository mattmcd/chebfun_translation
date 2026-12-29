"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/transferDeltas.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
deltafun = LazySymbol('chebfun_target.translated.deltafun._class', 'deltafun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def transferDeltas(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if g is not _UNSET:
            g = ml.ml_copy(g)
        if ml.ml_bool(ml.isempty(ml.ml_getfield(f, 'deltaLoc'))):
            return ml.ml_return_n(_nargout, f, g)
        pref = chebfunpref()
        tol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'proximityTol')
        dom = ml.ml_getfield(f, 'domain')
        b = ml.ml_get(dom, ml.ml_end(dom, 0, 1))
        dom = ml.ml_getfield(g, 'domain')
        c = ml.ml_get(dom, 1)
        if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(c, b)), tol)):
            return ml.ml_return_n(_nargout, f, g)
        if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(ml.ml_get(ml.ml_getfield(f, 'deltaLoc', False), ml.ml_end(ml.ml_getfield(f, 'deltaLoc', False), 0, 1)), c)), tol)):
            return ml.ml_return_n(_nargout, f, g)
        deltaRight = ml.ml_get(ml.ml_getfield(f, 'deltaMag', False), ml.ML_COLON, ml.ml_end(ml.ml_getfield(f, 'deltaMag', False), 1, 2))
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'deltaMag'), ml.ml_empty(), ml.ML_COLON, ml.ml_end(ml.ml_getfield_or_empty(f, 'deltaMag'), 1, 2))
        f = ml.ml_setfield(f, 'deltaMag', _nested_tmp)
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'deltaLoc'), ml.ml_empty(), ml.ml_end(ml.ml_getfield_or_empty(f, 'deltaLoc'), 0, 1))
        f = ml.ml_setfield(f, 'deltaLoc', _nested_tmp)
        if ml.ml_bool(ml.isa(g, 'deltafun')):
            _out_0, _out_1 = ml.ml_call_nargout(2, deltafun.mergeDeltas, deltaRight, c, ml.ml_getfield(g, 'deltaMag'), ml.ml_getfield(g, 'deltaLoc'))
            g = ml.ml_setfield(g, 'deltaMag', _out_0)
            g = ml.ml_setfield(g, 'deltaLoc', _out_1)
        else:
            g = deltafun(g, ml.struct('deltaMag', deltaRight, 'deltaLoc', c))
        f = ml.ml_dispatch('simplifyDeltas', f)
        return ml.ml_return_n(_nargout, f, g)
