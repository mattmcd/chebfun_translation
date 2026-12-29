"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_partitionCombine.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_partitionCombine() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefun()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'partition', f)
    feven = _out_0
    fodd = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_and(ml.isempty(feven), ml.isempty(fodd)), 1)
    feven = spherefun()
    fodd = spherefun()
    f = ml.ml_dispatch('combine', feven, fodd)
    pass_ = ml.ml_set_cow(pass_, ml.isempty(f), 2)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y,z)sin(pi*x.*y)'))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'partition', f)
    feven = _out_0
    fodd = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.isequal(feven, f), 3)
    pass_ = ml.ml_set_cow(pass_, ml.isempty(fodd), 4)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), z))), '@(x,y,z)sin(pi*x.*z)'))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'partition', f)
    feven = _out_0
    fodd = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.isequal(fodd, f), 5)
    pass_ = ml.ml_set_cow(pass_, ml.isempty(feven), 6)
    fe = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y,z)sin(pi*x.*y)')
    fo = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), z))), '@(x,y,z)sin(pi*x.*z)')
    f = spherefun((lambda fe=fe, fo=fo: ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_get(fe, x, y, z), ml.ml_get(fo, x, y, z))), '@(x,y,z)fe(x,y,z)+fo(x,y,z)'))())
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'partition', f)
    feven = _out_0
    fodd = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(spherefun(fe), feven)), tol), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(spherefun(fo), fodd)), tol), 8)
    feven = spherefun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y,z)sin(pi*x.*y)'))
    fodd = spherefun()
    f = ml.ml_dispatch('combine', feven, fodd)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(feven, f)), tol), 9)
    feven = spherefun()
    fodd = spherefun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), z))), '@(x,y,z)sin(pi*x.*z)'))
    f = ml.ml_dispatch('combine', feven, fodd)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(fodd, f)), tol), 10)
    fe = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y,z)sin(pi*x.*y)')
    fo = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), z))), '@(x,y,z)sin(pi*x.*z)')
    fcombine = spherefun((lambda fe=fe, fo=fo: ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_get(fe, x, y, z), ml.ml_get(fo, x, y, z))), '@(x,y,z)fe(x,y,z)+fo(x,y,z)'))())
    f = ml.ml_dispatch('combine', spherefun(fe), spherefun(fo))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(fcombine, f)), tol), 11)
    try:
        f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y)), ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), z)))), '@(x,y,z)sin(pi*x.*y)+sin(pi*x.*z)'))
        g = ml.ml_dispatch('combine', f, f)
        pass_ = ml.ml_set_cow(pass_, ml.false, 12)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:SPHEREFUN:combine:parity'), 12)
    return pass_
