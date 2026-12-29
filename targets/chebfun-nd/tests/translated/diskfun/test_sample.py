"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_sample.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sample() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y)sin(pi*x.*y)'))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, ml.ml_dispatch('sample', f))
    nn = _out_0
    mm = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_eq(m, mm)) and ml.ml_bool(ml.ml_eq(n, nn))), 1)
    m = 120
    n = 121
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, ml.ml_dispatch('sample', f, m, n))
    nn = _out_0
    mm = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_eq(m, mm)) and ml.ml_bool(ml.ml_eq(n, nn))), 2)
    m = 121
    n = 120
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, ml.ml_dispatch('sample', f, m, n))
    nn = _out_0
    mm = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_eq(m, mm)) and ml.ml_bool(ml.ml_eq(n, nn))), 3)
    m = 30
    n = ml.ml_add(ml.ml_mtimes(2, 20), 1)
    cp = chebpts(n)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, trigpts(m, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)), ml.ml_get(cp, ml.ml_colon(ml.ml_mrdivide(ml.ml_add(n, 1), 2), ml.ml_end(cp, 0, 1))))
    t = _out_0
    r = _out_1
    F = ml.ml_get(f, t, r, 'polar')
    G = ml.ml_dispatch('sample', f, m, ml.ml_mrdivide(ml.ml_add(n, 1), 2))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(G, ml.ML_COLON)), ml.inf), tol), 4)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'sample', f, m, ml.ml_mrdivide(ml.ml_add(n, 1), 2))
    U = _out_0
    D = _out_1
    V = _out_2
    G = ml.ml_mtimes(ml.ml_mtimes(U, D), ml.ml_transpose(V))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(G, ml.ML_COLON)), ml.inf), tol), 5)
    m = 31
    n = ml.ml_add(ml.ml_mtimes(2, 20), 1)
    cp = chebpts(n)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, trigpts(m, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)), ml.ml_get(cp, ml.ml_colon(ml.ml_mrdivide(ml.ml_add(n, 1), 2), ml.ml_end(cp, 0, 1))))
    t = _out_0
    r = _out_1
    F = ml.ml_get(f, t, r, 'polar')
    G = ml.ml_dispatch('sample', f, m, ml.ml_mrdivide(ml.ml_add(n, 1), 2))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(G, ml.ML_COLON)), ml.inf), tol), 6)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'sample', f, m, ml.ml_mrdivide(ml.ml_add(n, 1), 2))
    U = _out_0
    D = _out_1
    V = _out_2
    G = ml.ml_mtimes(ml.ml_mtimes(U, D), ml.ml_transpose(V))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(G, ml.ML_COLON)), ml.inf), tol), 7)
    m = 31
    n = ml.ml_sub(ml.ml_mtimes(2, 20), 1)
    cp = chebpts(n)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, trigpts(m, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)), ml.ml_get(cp, ml.ml_colon(ml.ml_mrdivide(ml.ml_add(n, 1), 2), ml.ml_end(cp, 0, 1))))
    t = _out_0
    r = _out_1
    F = ml.ml_get(f, t, r, 'polar')
    G = ml.ml_dispatch('sample', f, m, ml.ml_mrdivide(ml.ml_add(n, 1), 2))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(G, ml.ML_COLON)), ml.inf), tol), 8)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'sample', f, m, ml.ml_mrdivide(ml.ml_add(n, 1), 2))
    U = _out_0
    D = _out_1
    V = _out_2
    G = ml.ml_mtimes(ml.ml_mtimes(U, D), ml.ml_transpose(V))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(G, ml.ML_COLON)), ml.inf), tol), 9)
    m = 30
    n = ml.ml_sub(ml.ml_mtimes(2, 20), 1)
    cp = chebpts(n)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, trigpts(m, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)), ml.ml_get(cp, ml.ml_colon(ml.ml_mrdivide(ml.ml_add(n, 1), 2), ml.ml_end(cp, 0, 1))))
    t = _out_0
    r = _out_1
    F = ml.ml_get(f, t, r, 'polar')
    G = ml.ml_dispatch('sample', f, m, ml.ml_mrdivide(ml.ml_add(n, 1), 2))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(G, ml.ML_COLON)), ml.inf), tol), 10)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'sample', f, m, ml.ml_mrdivide(ml.ml_add(n, 1), 2))
    U = _out_0
    D = _out_1
    V = _out_2
    G = ml.ml_mtimes(ml.ml_mtimes(U, D), ml.ml_transpose(V))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(G, ml.ML_COLON)), ml.inf), tol), 11)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(1, ml.ml_mtimes(0, x))), '@(x,y)1+0*x'))
    F = ml.ml_dispatch('sample', f, 128, 128)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), 1), ml.inf), tol), 12)
    try:
        F = ml.ml_dispatch('sample', f, 0, 20)
        pass_ = ml.ml_set_cow(pass_, ml.false, 13)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:DISKFUN:sample:inputs'), 13)
    try:
        F = ml.ml_dispatch('sample', f, 20, 0)
        pass_ = ml.ml_set_cow(pass_, ml.false, 14)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:DISKFUN:sample:inputs'), 14)
    return pass_
