"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_projection.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_projection() -> Any:
    pass_ = ml.ml_empty()
    f = ml.ml_empty()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(1, ml.ml_mtimes(0, x))), '@(x,y)1+0*x'))
    U = ml.ml_add(ml.ml_dispatch('sample', f, 16, 17), ml.ml_mtimes(ml.ml_sub(1, ml.ml_mtimes(2, ml.rand(17, 16))), 1e-10))
    g = diskfun(U)
    m = 101
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.linspace(ml.ml_neg(ml.pi), ml.pi, m), chebpts(m))
    t = _out_0
    r = _out_1
    V = ml.ml_get(g, t, r, 'polar')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.std(ml.ml_get(V, ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1), ml.ML_COLON)), tol), 1)
    id1 = ml.ml_colon(1, ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1))
    id2 = ml.ml_colon(ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1), m)
    id3 = ml.ml_colon(m, ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1), ml.ml_neg(1))
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(V, id1, id1), ml.ml_get(V, id3, id2)), ml.inf), tol)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(V, id1, id2), ml.ml_get(V, id3, id1)), ml.inf), tol))), 2)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(ml.ml_times(ml.ml_mtimes(ml.pi, x), y)), ml.sin(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), x)))), '@(x,y)cos(pi*x.*y)+sin(3*pi*x)'))
    U = ml.ml_add(ml.ml_dispatch('sample', f, 16, 17), ml.ml_mtimes(ml.ml_sub(1, ml.ml_mtimes(2, ml.rand(17, 16))), 1e-10))
    g = diskfun(U)
    m = 101
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.linspace(ml.ml_neg(ml.pi), ml.pi, m), chebpts(m))
    t = _out_0
    r = _out_1
    V = ml.ml_get(g, t, r, 'polar')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.std(ml.ml_get(V, ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1), ml.ML_COLON)), tol), 3)
    id1 = ml.ml_colon(1, ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1))
    id2 = ml.ml_colon(ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1), m)
    id3 = ml.ml_colon(m, ml.ml_add(ml.ml_mrdivide(ml.ml_sub(m, 1), 2), 1), ml.ml_neg(1))
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(V, id1, id1), ml.ml_get(V, id3, id2)), ml.inf), ml.ml_mtimes(10, tol))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(V, id1, id2), ml.ml_get(V, id3, id1)), ml.inf), ml.ml_mtimes(10, tol)))), 4)
    f = diskfun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(ml.ml_times(ml.ml_mtimes(ml.pi, x), y)), ml.ml_times(x, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))))), '@(x,y,z)cos(pi*x.*y)+x.*sin(pi*x.*y)'))
    temp = ml.ml_getfield(f, 'idxPlus')
    f = ml.ml_setfield(f, 'idxPlus', ml.ml_getfield(f, 'idxMinus'))
    f = ml.ml_setfield(f, 'idxMinus', temp)
    g = ml.ml_dispatch('projectOntoBMCII', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(g, ml.inf), tol), 5)
    return pass_
