"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebmatrix/test_deal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_deal(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    prefs = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    x = chebfun((lambda x: x))
    f = x
    g = ml.sin(x)
    D = ml.ml_getfield(operatorBlock, 'diff')
    LD = linop(D)
    A = ml.ml_vertcat(ml.ml_horzcat(D, f), ml.ml_horzcat(ml.ml_ctranspose(g), 2))
    a = ml.deal(A)
    La = linop(a)
    prefs = cheboppref()
    prefs = ml.ml_setfield(prefs, 'discretization', chebcolloc2)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_dispatch('matrix', LD, 6, prefs), ml.ml_dispatch('matrix', La, 6, prefs))), 0), 1)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.deal, A)
    a = _out_0
    b = _out_1
    c = _out_2
    d = _out_3
    La = linop(a)
    err = ml.ml_add(ml.ml_add(ml.ml_add(ml.norm(ml.ml_sub(ml.ml_dispatch('matrix', LD, 6, prefs), ml.ml_dispatch('matrix', La, 6, prefs))), ml.norm(ml.ml_sub(f, b))), ml.norm(ml.ml_sub(ml.ml_ctranspose(g), c))), ml.norm(ml.ml_sub(d, 2)))
    pass_ = ml.ml_set(pass_, ml.ml_eq(err, 0), 2)
    B = ml.ml_vertcat(f, ml.ml_mtimes(2, f), ml.ml_mtimes(3, f), ml.ml_mtimes(4, f))
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.deal, B)
    a = _out_0
    b = _out_1
    c = _out_2
    d = _out_3
    abcd = ml.ml_vertcat(a, b, c, d)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(B, abcd)), 0), 3)
    pass_ = ml.ml_set(pass_, 0, 4)
    try:
        _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, ml.deal, A)
        a = _out_0
        b = _out_1
        c = _out_2
        d = _out_3
        e = _out_4
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        if ml.ml_bool(ml.ml_eq(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBMATRIX:deal:tooManyOutputs')):
            pass_ = ml.ml_set(pass_, 1, 4)
    return pass_
