"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_pswfpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
pswf = LazySymbol('chebfun_target.translated.pswf', 'pswf')
pswfpts = LazySymbol('chebfun_target.translated.pswfpts', 'pswfpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_pswfpts(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    P = pswf(ml.ml_colon(0, 9), 4)
    _out_0, _out_1 = ml.ml_call_nargout(2, pswfpts, 9, 4)
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(x, ml.sort(ml.roots(ml.ml_get(P, ml.ML_COLON, ml.ml_end(P, 1, 2)))))), 1e-10), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(P), ml.ml_mtimes(w, ml.ml_get(P, x, ml.ML_COLON)))), 1e-10), 2)
    k = 51
    f = (lambda k=k: (lambda x: ml.cos(ml.ml_mtimes(k, x))))()
    I = ml.ml_mrdivide(ml.ml_mtimes(2, ml.sin(k)), k)
    _out_0, _out_1 = ml.ml_call_nargout(2, pswfpts, k, k)
    x = _out_0
    w = _out_1
    err = ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_get(f, x)), I))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, 1e-10), 3)
    _out_0, _out_1 = ml.ml_call_nargout(2, pswfpts, 5, 4, ml.ml_horzcat(ml.ml_neg(1), 1), 'ggq')
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(P), ml.ml_mtimes(w, ml.ml_get(P, x, ml.ML_COLON)))), 1e-10), 4)
    k = 51
    f = (lambda k=k: (lambda x: ml.cos(ml.ml_mtimes(k, x))))()
    I = ml.ml_mrdivide(ml.ml_mtimes(2, ml.sin(k)), k)
    _out_0, _out_1 = ml.ml_call_nargout(2, pswfpts, k, k, ml.ml_horzcat(ml.ml_neg(1), 1), 'ggq')
    x = _out_0
    w = _out_1
    err = ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_get(f, x)), I))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, 1e-10), 5)
    _out_0, _out_1 = ml.ml_call_nargout(2, pswfpts, 10, ml.pi, ml.ml_horzcat(ml.ml_neg(7), 7))
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_eq(ml.norm(ml.ml_sub(w, ml.fliplr(w))), 0), ml.ml_eq(ml.norm(ml.ml_add(x, ml.flipud(x))), 0)), 6)
    _out_0, _out_1 = ml.ml_call_nargout(2, pswfpts, 15, ml.sqrt(2), ml.ml_horzcat(ml.ml_neg(7), 7), 'ggq')
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_eq(ml.norm(ml.ml_sub(w, ml.fliplr(w))), 0), ml.ml_eq(ml.norm(ml.ml_add(x, ml.flipud(x))), 0)), 7)
    _out_0, _out_1 = ml.ml_call_nargout(2, pswfpts, 21, 80, 'ggq')
    x = _out_0
    w = _out_1
    P = pswf(40, 80)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(P), ml.ml_mtimes(w, ml.ml_get(P, x, ml.ML_COLON)))), 1e-10), 8)
    return pass_
