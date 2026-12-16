"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_find.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_find(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    pass_ = ml.ml_set(pass_, ml.isempty(ml.find(chebfun())), 1)
    f = chebfun(ml.sin, ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)), pref)
    x = ml.ml_mrdivide(ml.find(ml.ml_eq(f, ml.ml_mrdivide(1, 2))), ml.pi)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(x, ml.ml_vertcat(ml.ml_mrdivide(1, 6), ml.ml_mrdivide(5, 6))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 2)
    f = chebfun(ml.exp, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    x = ml.find(ml.ml_eq(f, 1))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.length(x), 1)) and ml.ml_bool(ml.ml_lt(ml.abs(x), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)))), 3)
    x = ml.find(ml.ml_le(f, 0))
    pass_ = ml.ml_set(pass_, ml.isempty(x), 4)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), pref)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.find, ml.ml_not(ml.logical(ml.ml_sub(f, 0.5))))
    x = _out_0
    col = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.length(x), 3)) and ml.ml_bool(ml.ml_eq(ml.length(col), 3))), 5)
    fx = ml.feval(f, x)
    err = ml.ml_vertcat(ml.ml_get(fx, 1, ml.ml_get(col, 1)), ml.ml_get(fx, 2, ml.ml_get(col, 2)), ml.ml_get(fx, 3, ml.ml_get(col, 3)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(err, 0.5), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 6)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.find, ml.ml_not(ml.logical(ml.ml_sub(ml.ml_transpose(f), 0.5))))
    row = _out_0
    y = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isequal(row, col)) and ml.ml_bool(ml.isequal(x, y))), 7)
    try:
        x = ml.find(f)
        pass_ = ml.ml_set(pass_, ml.false, 8)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:find:arrout'), 8)
    try:
        f = chebfun(ml.sin, pref)
        g = ml.find(f)
        pass_ = ml.ml_set(pass_, ml.false, 9)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:find:infset'), 9)
    return pass_
