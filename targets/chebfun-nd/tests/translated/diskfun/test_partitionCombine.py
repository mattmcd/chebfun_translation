"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_partitionCombine.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_partitionCombine() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'partition', f)
    feven = _out_0
    fodd = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_and(ml.isempty(feven), ml.isempty(fodd)), 1)
    feven = diskfun()
    fodd = diskfun()
    f = ml.ml_dispatch('combine', feven, fodd)
    pass_ = ml.ml_set_cow(pass_, ml.isempty(f), 2)
    f = diskfun(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y)sin(pi*x.*y)'))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'partition', f)
    feven = _out_0
    fodd = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.isequal(feven, f), 3)
    pass_ = ml.ml_set_cow(pass_, ml.isempty(fodd), 4)
    f = diskfun(ml.ml_anon((lambda x, y: ml.sin(ml.ml_mtimes(ml.pi, x))), '@(x,y)sin(pi*x)'))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'partition', f)
    feven = _out_0
    fodd = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.isequal(fodd, f), 5)
    pass_ = ml.ml_set_cow(pass_, ml.isempty(feven), 6)
    fe = ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y)sin(pi*x.*y)')
    fo = ml.ml_anon((lambda x, y: ml.sin(ml.ml_mtimes(ml.pi, x))), '@(x,y)sin(pi*x)')
    f = diskfun((lambda fe=fe, fo=fo: ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_get(fe, x, y), ml.ml_get(fo, x, y))), '@(x,y)fe(x,y)+fo(x,y)'))())
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'partition', f)
    feven = _out_0
    fodd = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(diskfun(fe), feven)), tol), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(diskfun(fo), fodd)), tol), 8)
    feven = diskfun(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y)sin(pi*x.*y)'))
    fodd = diskfun()
    f = ml.ml_dispatch('combine', feven, fodd)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(feven, f)), tol), 9)
    feven = diskfun()
    fodd = diskfun(ml.ml_anon((lambda x, y: ml.sin(ml.ml_mtimes(ml.pi, x))), '@(x,y)sin(pi*x)'))
    f = ml.ml_dispatch('combine', feven, fodd)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(fodd, f)), tol), 10)
    fe = ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y)sin(pi*x.*y)')
    fo = ml.ml_anon((lambda x, y: ml.sin(ml.ml_mtimes(ml.pi, x))), '@(x,y)sin(pi*x)')
    fcombine = diskfun((lambda fe=fe, fo=fo: ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_get(fe, x, y), ml.ml_get(fo, x, y))), '@(x,y)fe(x,y)+fo(x,y)'))())
    f = ml.ml_dispatch('combine', diskfun(fe), diskfun(fo))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(fcombine, f)), tol), 11)
    try:
        f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y)), ml.sin(ml.ml_mtimes(ml.pi, x)))), '@(x,y)sin(pi*x.*y)+sin(pi*x)'))
        g = ml.ml_dispatch('combine', f, f)
        pass_ = ml.ml_set_cow(pass_, ml.false, 12)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:DISKFUN:combine:parity'), 12)
    return pass_
