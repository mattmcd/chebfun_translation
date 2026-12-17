"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_zerothOrder.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_zerothOrder(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    p = ml.ml_empty()
    x = chebfun('x')
    f = ml.ml_add(ml.sin(x), 2)
    u = ml.ml_mtimes(0, x)
    op = (lambda f=f: (lambda u: ml.ml_sub(ml.ml_add(ml.ml_add(ml.ml_power(u, 2), ml.sin(u)), ml.exp(u)), f)))()
    p = cheboppref()
    p = ml.ml_setfield(p, 'discretization', chebcolloc2)
    normdel = ml.inf
    while ml.ml_bool(ml.ml_gt(normdel, 1e-10)):
        uad = adchebfun(u)
        res = ml.ml_get(op, uad)
        del_ = ml.linsolve(linop(ml.ml_getfield(res, 'jacobian')), ml.ml_getfield(res, 'func'), p)
        normdel = ml.norm(del_)
        u = chebfun(u)
        u = ml.ml_sub(u, del_)
    pass_ = ml.ml_set(pass_, ml.ml_lt(normdel, 1e-10), 1)
    x = chebfun('x')
    f = ml.ml_add(ml.sin(ml.ml_mtimes(4, x)), 2)
    N = chebop((lambda x=x: (lambda u: ml.ml_add(ml.ml_add(ml.ml_sub(ml.ml_mtimes(4, ml.ml_power(u, 2)), x), 0.1), ml.sin(u))))())
    u = ml.ml_mldivide(N, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(N, u), f)), 1e-10), 2)
    x = chebfun('x')
    f = ml.ml_add(ml.sin(ml.ml_mtimes(4, x)), 2)
    N = chebop((lambda x, u, v: ml.ml_vertcat(ml.ml_add(ml.ml_add(ml.ml_sub(ml.ml_power(u, 2), x), 0.1), ml.sin(v)), ml.ml_add(ml.ml_add(v, ml.exp(v)), u))))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_mldivide, N, ml.ml_vertcat(f, f))
    u = _out_0
    v = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(N, u, v), ml.ml_vertcat(f, f))), 1e-10), 3)
    return pass_
