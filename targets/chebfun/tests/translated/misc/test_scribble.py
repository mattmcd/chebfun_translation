"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_scribble.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_scribble(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.lastwarn)
    lastmsg = _out_0
    lastid = _out_1
    ml.lastwarn('')
    c = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.,;:?!\'"`_ )([]{}-+*/^=<>\\|%#~@$&'
    s = scribble(c)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.lastwarn)
    wmsg = _out_0
    wid = _out_1
    if ml.ml_bool(ml.strcmp(wid, 'CHEBFUN:scribble:unknownchar')):
        pass_ = ml.ml_set(pass_, ml.false, 1)
    else:
        pass_ = ml.ml_set(pass_, ml.true, 1)
        ml.lastwarn(lastmsg, lastid)
    return pass_
