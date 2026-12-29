"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3t/test_ndf.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3t = LazySymbol('chebfun_nd.translated.chebfun3t._class', 'chebfun3t')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ndf() -> Any:
    pass_ = ml.ml_empty()
    f = chebfun3t()
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_dispatch('ndf', f), 0), 1)
    ff = ml.ml_anon((lambda x, y, z: 10), '@(x,y,z)10')
    f = chebfun3t(ff)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_dispatch('ndf', f), 1), 2)
    f = chebfun3t(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), ml.pi, ml.ml_neg(3), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_dispatch('ndf', f), 2), 3)
    f = chebfun3t(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'), ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), ml.pi, ml.ml_neg(3), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_dispatch('ndf', f), 2), 4)
    f = chebfun3t(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'), ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), ml.pi, ml.ml_neg(3), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_dispatch('ndf', f), 2), 5)
    ff = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_mtimes(ml.pi, ml.ml_add(ml.ml_add(x, y), z)))), '@(x,y,z)sin(pi*(x+y+z))')
    f = chebfun3t(ff)
    ndf_f = ml.prod(ml.size(ml.ml_getfield(f, 'coeffs')))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_dispatch('ndf', f), ndf_f), 6)
    return pass_
