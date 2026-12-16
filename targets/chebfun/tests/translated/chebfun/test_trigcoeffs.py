"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_trigcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_trigcoeffs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f_test = (lambda x: ml.ml_add(ml.ml_add(1, ml.ml_mtimes(ml.ml_add(2, 2j), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1j, 2), ml.pi), x)))), ml.ml_mtimes(ml.ml_add(5, 5j), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), 5), ml.pi), x)))))
    f = chebfun(f_test, 'trig')
    c = ml.ml_dispatch('trigcoeffs', f)
    c_exact = ml.ml_transpose(ml.ml_horzcat(ml.ml_add(5, 5j), 0, 0, 0, 0, 1, 0, ml.ml_add(2, 2j), 0, 0, 0))
    err = ml.ml_sub(c, c_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', f)), ml.eps)), 1)
    f_test = (lambda x: ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_add(1, ml.ml_mtimes(5, ml.cos(ml.ml_mtimes(ml.ml_mtimes(5, ml.pi), x)))), ml.ml_mtimes(10, ml.cos(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x)))), ml.ml_mtimes(7, ml.sin(ml.ml_mtimes(ml.ml_mtimes(7, ml.pi), x)))), ml.ml_mtimes(8, ml.sin(ml.ml_mtimes(ml.ml_mtimes(8, ml.pi), x)))))
    f = chebfun(f_test, 'trig')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'trigcoeffs', f)
    a = _out_0
    b = _out_1
    a_exact = ml.ml_transpose(ml.ml_horzcat(1, 0, 0, 0, 0, 5, 0, 0, 0, 0, 10))
    b_exact = ml.ml_transpose(ml.ml_horzcat(0, 0, 0, 0, 0, 0, ml.ml_neg(7), 8, 0, 0))
    err = ml.ml_vertcat(ml.ml_sub(a, a_exact), ml.ml_sub(b, b_exact))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', f)), ml.eps)), 2)
    f_test = (lambda x: ml.ml_add(ml.ml_add(2, ml.ml_mtimes(2, ml.cos(ml.ml_mtimes(2, x)))), ml.sin(x)))
    dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    f = chebfun(f_test, dom, 'trig')
    c = ml.ml_dispatch('trigcoeffs', f)
    c_exact = ml.ml_transpose(ml.ml_horzcat(1, 0.5j, 2, ml.ml_neg(0.5j), 1))
    err = ml.ml_sub(c, c_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', f)), ml.eps)), 3)
    dom = ml.ml_horzcat(0.1, ml.ml_add(0.1, ml.ml_mtimes(2, ml.pi)))
    f = chebfun(f_test, dom, 'trig')
    c = ml.ml_dispatch('trigcoeffs', f)
    err = ml.ml_sub(c, c_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', f)), ml.eps)), 4)
    try:
        f = chebfun((lambda x: ml.exp(ml.cos(x))), dom)
        c = ml.ml_dispatch('trigcoeffs', f)
        pass_ = ml.ml_set(pass_, ml.false, 5)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:trigcoeffs:chebfun'), 5)
    return pass_
