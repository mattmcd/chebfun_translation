"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_ndf.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ndf() -> Any:
    pass_ = ml.ml_empty()
    f = chebfun3()
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_dispatch('ndf', f), 0), 1)
    ff = ml.ml_anon((lambda x, y, z: 10), '@(x,y,z)10')
    f = chebfun3(ff)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_dispatch('ndf', f), 4), 2)
    f = chebfun3(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), ml.pi, ml.ml_neg(3), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_dispatch('ndf', f), 5), 3)
    f = chebfun3(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_dispatch('ndf', f), 5), 4)
    f = chebfun3(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'), ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), ml.pi, ml.ml_neg(3), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_dispatch('ndf', f), 5), 5)
    ff = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_mtimes(ml.pi, ml.ml_add(ml.ml_add(x, y), z)))), '@(x,y,z)sin(pi*(x+y+z))')
    f = chebfun3(ff)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, f)
    rX = _out_0
    rY = _out_1
    rZ = _out_2
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, f)
    m = _out_0
    n = _out_1
    p = _out_2
    ndf_f = ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mtimes(rX, m), ml.ml_mtimes(rY, n)), ml.ml_mtimes(rZ, p)), ml.ml_mtimes(ml.ml_mtimes(rX, rY), rZ))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_dispatch('ndf', f), ndf_f), 6)
    return pass_
