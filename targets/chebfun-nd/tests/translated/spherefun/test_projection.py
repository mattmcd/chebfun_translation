"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_projection.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_projection() -> Any:
    pass_ = ml.ml_empty()
    f = ml.ml_empty()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(1, ml.ml_mtimes(0, x))), '@(x,y,z)1+0*x'))
    U = ml.ml_add(ml.ml_dispatch('sample', f, 16, 16), ml.ml_mtimes(ml.ml_sub(1, ml.ml_mtimes(2, ml.rand(16))), 1e-10))
    g = spherefun(U)
    m = 101
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.linspace(ml.ml_neg(ml.pi), ml.pi, m))
    lam = _out_0
    th = _out_1
    V = ml.ml_get(g, lam, th)
    pass_ = ml.ml_set_cow(pass_, ml.ml_le(ml.std(ml.ml_get(V, ml.ml_end(V, 0, 2), ml.ML_COLON)), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.std(ml.ml_get(V, ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1), ml.ML_COLON)), tol), 2)
    id1 = ml.ml_colon(1, ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1))
    id2 = ml.ml_colon(ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1), m)
    id3 = ml.ml_colon(m, ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1), ml.ml_neg(1))
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(V, id1, id1), ml.ml_get(V, id3, id2)), ml.inf), tol)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(V, id1, id2), ml.ml_get(V, id3, id1)), ml.inf), tol))), 3)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(ml.ml_times(ml.ml_mtimes(ml.pi, x), z)), ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y)))), '@(x,y,z)cos(pi*x.*z)+sin(pi*x.*y)'))
    U = ml.ml_add(ml.ml_dispatch('sample', f, 16, 16), ml.ml_mtimes(ml.ml_sub(1, ml.ml_mtimes(2, ml.rand(16))), 1e-10))
    g = spherefun(U)
    m = 101
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.linspace(ml.ml_neg(ml.pi), ml.pi, m))
    lam = _out_0
    th = _out_1
    V = ml.ml_get(g, lam, th)
    pass_ = ml.ml_set_cow(pass_, ml.ml_le(ml.std(ml.ml_get(V, ml.ml_end(V, 0, 2), ml.ML_COLON)), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.std(ml.ml_get(V, ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1), ml.ML_COLON)), tol), 5)
    id1 = ml.ml_colon(1, ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1))
    id2 = ml.ml_colon(ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1), m)
    id3 = ml.ml_colon(m, ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1), ml.ml_neg(1))
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(V, id1, id1), ml.ml_get(V, id3, id2)), ml.inf), ml.ml_mtimes(10, tol))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(V, id1, id2), ml.ml_get(V, id3, id1)), ml.inf), ml.ml_mtimes(10, tol)))), 6)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(ml.ml_times(ml.ml_mtimes(ml.pi, x), z)), ml.ml_times(x, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))))), '@(x,y,z)cos(pi*x.*z)+x.*sin(pi*x.*y)'))
    temp = ml.ml_getfield(f, 'idxPlus')
    f = ml.ml_setfield(f, 'idxPlus', ml.ml_getfield(f, 'idxMinus'))
    f = ml.ml_setfield(f, 'idxMinus', temp)
    g = ml.ml_dispatch('projectOntoBMCI', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(g, ml.inf), tol), 7)
    return pass_
