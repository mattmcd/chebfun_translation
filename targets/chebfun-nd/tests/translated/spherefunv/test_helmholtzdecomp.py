"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefunv/test_helmholtzdecomp.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_helmholtzdecomp() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefunv(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_add(ml.ml_add(x, ml.ml_mtimes(0.1, y)), ml.ml_mtimes(5, ml.ml_power(z, 2))))), '@(x,y,z)sin(x+.1*y+5*z.^2)'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(x, y), z)), '@(x,y,z)x.*y.*z'))
    f = ml.ml_dispatch('tangent', f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'helmholtzdecomp', f)
    u = _out_0
    v = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(f, ml.ml_dispatch('grad', u)), ml.ml_dispatch('curl', v))), tol), 1)
    f = spherefunv(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(ml.ml_sub(x, 0.1), y), z))), '@(x,y,z)sin((x-.1).*y.*z)'), ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_sub(ml.ml_add(x, ml.ml_mtimes(0.50, y)), ml.ml_mtimes(1, ml.ml_power(z, 2))))), '@(x,y,z)cos(x+.50*y-1*z.^2)'), ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_neg(x), ml.ml_power(y, 2)), z)), '@(x,y,z)-x.*y.^2.*z'))
    f = ml.ml_dispatch('tangent', f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'helmholtzdecomp', f)
    u = _out_0
    v = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(f, ml.ml_dispatch('grad', u)), ml.ml_dispatch('curl', v))), tol), 2)
    f = spherefunv(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(ml.ml_sub(x, 0.1), y), z))), '@(x,y,z)sin((x-.1).*y.*z)'), ml.ml_anon((lambda x, y, z: ml.ml_add(1, ml.ml_mtimes(0, x))), '@(x,y,z)1+0*x'), ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'))
    f = ml.ml_dispatch('tangent', f)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'helmholtzdecomp', f)
    u = _out_0
    v = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(f, ml.ml_dispatch('grad', u)), ml.ml_dispatch('curl', v))), tol), 3)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'helmholtzdecomp', spherefunv())
    u = _out_0
    v = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.isempty(u)) and ml.ml_bool(ml.isempty(v))), 4)
    return pass_
