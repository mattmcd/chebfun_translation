"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_kronOp.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
quasimatrix = LazySymbol('chebfun_target.translated.quasimatrix', 'quasimatrix')
trigcolloc = LazySymbol('chebfun_target.translated.trigcolloc._class', 'trigcolloc')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_kronOp(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    options = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(pref, 'chebfuneps'))
    d = ml.ml_horzcat(0, 1)
    x = chebfun((lambda x: x), d)
    xx1 = chebpts(200, d, 1)
    xx2 = chebpts(200, d, 2)
    xxe = trigpts(200, d)
    f = ml.sin(x)
    g = ml.tanh(x)
    h = ml.cos(x)
    A = ml.kron(f, ml.ml_ctranspose(g), 'op')
    Ah = ml.ml_mtimes(f, ml.ml_mtimes(ml.ml_ctranspose(g), h))
    AC = chebmatrix(A)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Ah, ml.ml_mtimes(A, h))), tol), 1)
    options = cheboppref()
    options = ml.ml_setfield(options, 'discretization', chebcolloc1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(Ah, xx1), ml.ml_mtimes(ml.ml_dispatch('matrix', AC, 200, options), ml.ml_get(h, xx1)))), tol), 2)
    options = ml.ml_setfield(options, 'discretization', chebcolloc2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(Ah, xx2), ml.ml_mtimes(ml.ml_dispatch('matrix', AC, 200, options), ml.ml_get(h, xx2)))), tol), 3)
    f = ml.exp(ml.sin(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), x)))
    g = ml.tanh(ml.ml_mtimes(0.5, ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))))
    h = ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))
    A = ml.kron(f, ml.ml_ctranspose(g), 'op')
    Ah = ml.ml_mtimes(f, ml.ml_mtimes(ml.ml_ctranspose(g), h))
    AC = chebmatrix(A)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Ah, ml.ml_mtimes(A, h))), tol), 4)
    options = ml.ml_setfield(options, 'discretization', chebcolloc1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(Ah, xx1), ml.ml_mtimes(ml.ml_dispatch('matrix', AC, 200, options), ml.ml_get(h, xx1)))), tol), 5)
    options = ml.ml_setfield(options, 'discretization', chebcolloc2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(Ah, xx2), ml.ml_mtimes(ml.ml_dispatch('matrix', AC, 200, options), ml.ml_get(h, xx2)))), tol), 6)
    options = ml.ml_setfield(options, 'discretization', trigcolloc)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(Ah, xxe), ml.ml_mtimes(ml.ml_dispatch('matrix', AC, 200, options), ml.ml_get(h, xxe)))), tol), 7)
    f = ml.ml_horzcat(ml.exp(x), ml.tanh(x))
    g = ml.ml_horzcat(ml.exp(x), ml.ml_rdivide(x, ml.ml_add(1, ml.ml_power(x, 2))))
    u = x
    A = ml.kron(f, ml.ml_ctranspose(g), 'op')
    AC = chebmatrix(A)
    Au = ml.ml_add(ml.exp(x), ml.ml_mtimes(ml.ml_sub(1, ml.ml_mrdivide(ml.pi, 4)), ml.tanh(x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Au, ml.ml_mtimes(A, u))), tol), 8)
    options = ml.ml_setfield(options, 'discretization', chebcolloc1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(Au, xx1), ml.ml_mtimes(ml.ml_dispatch('matrix', AC, 200, options), ml.ml_get(u, xx1)))), tol), 9)
    options = ml.ml_setfield(options, 'discretization', chebcolloc2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(Au, xx2), ml.ml_mtimes(ml.ml_dispatch('matrix', AC, 200, options), ml.ml_get(u, xx2)))), tol), 10)
    try:
        ml.kron(f, g, 'invalid')
        pass_ = ml.ml_set(pass_, 0, 11)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:kron:sizes'), 11)
    try:
        ml.kron(ml.ml_transpose(f), g, 'op')
        pass_ = ml.ml_set(pass_, 0, 12)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:kron:columnsAndRows'), 12)
    try:
        ml.kron(quasimatrix(f), ml.ml_ctranspose(g), 'op')
        pass_ = ml.ml_set(pass_, 0, 13)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:kron:quasimatrix'), 13)
    return pass_
