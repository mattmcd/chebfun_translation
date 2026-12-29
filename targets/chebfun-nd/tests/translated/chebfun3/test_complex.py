"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_complex.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_complex(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)sin(x.*y.*z)'))
    g = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
    h = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.sin(ml.ml_times(ml.ml_times(x, y), z)), ml.ml_mtimes(1j, ml.cos(ml.ml_times(ml.ml_times(x, y), z))))), '@(x,y,z)sin(x.*y.*z)+1i*cos(x.*y.*z)'))
    pass_ = ml.ml_lt(ml.norm(ml.ml_sub(h, ml.complex(f, g))), tol)
    return pass_
