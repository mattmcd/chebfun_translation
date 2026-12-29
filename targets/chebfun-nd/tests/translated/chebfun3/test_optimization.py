"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_optimization.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_optimization(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    dom = ml.ml_horzcat(0, 1, 0, 1, 0, 1)
    Battery = ml.ml_cell((ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.pi, x), y), z))), '@(x,y,z)cos(pi*x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x), y), z))), '@(x,y,z)cos(2*pi*x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), x), y), z))), '@(x,y,z)cos(3*pi*x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), x), y), z))), '@(x,y,z)cos(4*pi*x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(5, ml.pi), x), y), z))), '@(x,y,z)cos(5*pi*x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(6, ml.pi), x), y), z))), '@(x,y,z)cos(6*pi*x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(7, ml.pi), x), y), z))), '@(x,y,z)cos(7*pi*x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.pi, x), y), z))), '@(x,y,z)sin(pi*x.*y.*z)'), ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_mtimes(ml.ml_mtimes(0, ml.pi), ml.ml_power(ml.ml_sub(ml.ml_sub(x, y), z), 2)))), '@(x,y,z)cos(0*pi*(x-y-z).^2)'), ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_add(ml.ml_add(x, y), z))), '@(x,y,z)sin(x+y+z)')))
    maxima = ml.ml_vertcat(1, 1, 1, 1, 1, 1, 1, 1, 1, 1)
    minima = ml.ml_vertcat(ml.ml_neg(1), ml.ml_neg(1), ml.ml_neg(1), ml.ml_neg(1), ml.ml_neg(1), ml.ml_neg(1), ml.ml_neg(1), 0, ml.ml_pos(1), 0)
    for j in ml.ml_iter(ml.ml_colon(1, ml.length(Battery))):
        f = ml.ml_cell_get(Battery, j)
        g = chebfun3(f, dom)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'minandmax3', g)
        Y = _out_0
        ignored = _out_1
        err = ml.ml_set_cow(err, ml.ml_add(ml.norm(ml.ml_sub(ml.ml_get(Y, 1), ml.ml_get(minima, j))), ml.norm(ml.ml_sub(ml.ml_get(Y, 2), ml.ml_get(maxima, j)))), j)
    pass_ = ml.ml_lt(err, tol)
    return pass_
