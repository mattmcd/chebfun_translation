"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_diffmat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigcolloc = LazySymbol('chebfun_target.translated.trigcolloc._class', 'trigcolloc')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_diffmat(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    testclass = trigtech()
    valsDiscretizationclass = trigcolloc()
    op = (lambda x: ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x))))
    f = testclass.make(op, ml.ml_empty(), pref)
    n = ml.length(f)
    if ml.ml_bool(ml.ml_not(ml.rem(n, 2))):
        n = ml.ml_add(n, 1)
        x = trigpts(n)
        v = ml.ml_get(op, x)
    else:
        x = trigpts(n)
        v = ml.get(f, 'values')
    D = valsDiscretizationclass.diffmat(n, 1)
    df = ml.ml_mtimes(D, v)
    df_exact = (lambda x: ml.ml_times(ml.ml_mtimes(ml.ml_neg(ml.pi), ml.sin(ml.ml_mtimes(ml.pi, x))), ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x)))))
    err = ml.ml_sub(ml.ml_get(df_exact, x), df)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.ml_dispatch('vscale', f)), ml.eps)), 1)
    a = 10
    b = 20
    f = testclass.make((lambda a=a, b=b: (lambda x: ml.cos(ml.ml_mtimes(ml.ml_mtimes(a, ml.pi), ml.sin(ml.ml_mtimes(ml.ml_mtimes(b, ml.pi), x))))))(), ml.ml_empty(), pref)
    n = ml.length(f)
    if ml.ml_bool(ml.ml_not(ml.rem(n, 2))):
        n = ml.ml_add(n, 1)
        x = trigpts(n)
        v = ml.ml_get(op, x)
    else:
        x = trigpts(n)
        v = ml.get(f, 'values')
    D = valsDiscretizationclass.diffmat(n, 1)
    df = ml.ml_mtimes(D, v)
    df_exact = (lambda a=a, b=b: (lambda x: ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(ml.ml_mpower(ml.pi, 2)), a), b), ml.cos(ml.ml_mtimes(ml.ml_mtimes(b, ml.pi), x))), ml.sin(ml.ml_mtimes(ml.ml_mtimes(a, ml.pi), ml.sin(ml.ml_mtimes(ml.ml_mtimes(b, ml.pi), x)))))))()
    err = ml.ml_sub(ml.ml_get(df_exact, x), df)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e7, ml.ml_dispatch('vscale', f)), ml.eps)), 2)
    op = (lambda x: ml.exp(ml.ml_mtimes(ml.ml_neg(50), ml.ml_power(x, 2))))
    f = testclass.make(op, ml.ml_empty(), pref)
    n = ml.length(f)
    if ml.ml_bool(ml.rem(n, 2)):
        n = ml.ml_add(n, 1)
        x = trigpts(n)
        v = ml.ml_get(op, x)
    else:
        x = trigpts(n)
        v = ml.get(f, 'values')
    D = valsDiscretizationclass.diffmat(n, 1)
    df = ml.ml_mtimes(D, v)
    df_exact = (lambda x: ml.ml_times(ml.ml_mtimes(ml.ml_neg(100), x), ml.exp(ml.ml_mtimes(ml.ml_neg(50), ml.ml_power(x, 2)))))
    err = ml.ml_sub(ml.ml_get(df_exact, x), df)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.ml_dispatch('vscale', f)), ml.eps)), 3)
    a1 = 4
    b1 = 3
    a2 = 6
    b2 = 4
    op = (lambda a1=a1, a2=a2, b1=b1, b2=b2: (lambda x: ml.ml_add(ml.cos(ml.ml_mtimes(ml.ml_mtimes(a1, ml.pi), ml.sin(ml.ml_mtimes(ml.ml_mtimes(b1, ml.pi), x)))), ml.ml_mtimes(1j, ml.cos(ml.ml_mtimes(ml.ml_mtimes(a2, ml.pi), ml.sin(ml.ml_mtimes(ml.ml_mtimes(b2, ml.pi), x))))))))()
    f = testclass.make(op, ml.ml_empty(), pref)
    n = ml.length(f)
    if ml.ml_bool(ml.rem(n, 2)):
        n = ml.ml_add(n, 1)
        x = trigpts(n)
        v = ml.ml_get(op, x)
    else:
        x = trigpts(n)
        v = ml.get(f, 'values')
    D = valsDiscretizationclass.diffmat(n, 1)
    df = ml.ml_mtimes(D, v)
    df_exact = (lambda a1=a1, a2=a2, b1=b1, b2=b2: (lambda x: ml.ml_sub(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(ml.ml_mpower(ml.pi, 2)), a1), b1), ml.cos(ml.ml_mtimes(ml.ml_mtimes(b1, ml.pi), x))), ml.sin(ml.ml_mtimes(ml.ml_mtimes(a1, ml.pi), ml.sin(ml.ml_mtimes(ml.ml_mtimes(b1, ml.pi), x))))), ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1j, ml.ml_mpower(ml.pi, 2)), a2), b2), ml.cos(ml.ml_mtimes(ml.ml_mtimes(b2, ml.pi), x))), ml.sin(ml.ml_mtimes(ml.ml_mtimes(a2, ml.pi), ml.sin(ml.ml_mtimes(ml.ml_mtimes(b2, ml.pi), x))))))))()
    err = ml.ml_sub(ml.ml_get(df_exact, x), df)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e5, ml.ml_dispatch('vscale', f)), ml.eps)), 4)
    op = (lambda x: ml.ml_sub(ml.exp(ml.cos(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), x))), 1))
    f = testclass.make(op, ml.ml_empty(), pref)
    n = ml.length(f)
    x = trigpts(n)
    v = ml.get(f, 'values')
    D2 = valsDiscretizationclass.diffmat(n, 2)
    df2 = ml.ml_mtimes(D2, v)
    df2_exact = (lambda x: ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(16), ml.ml_mpower(ml.pi, 2)), ml.exp(ml.cos(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), x)))), ml.ml_sub(ml.ml_add(ml.cos(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), x)), ml.ml_power(ml.cos(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), x)), 2)), 1)))
    err = ml.ml_sub(ml.ml_get(df2_exact, x), df2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(5e5, ml.ml_dispatch('vscale', f)), ml.eps)), 5)
    n = ml.ml_add(n, 1)
    x = trigpts(n)
    v = ml.ml_get(op, x)
    D2 = valsDiscretizationclass.diffmat(n, 2)
    df2 = ml.ml_mtimes(D2, v)
    err = ml.ml_sub(ml.ml_get(df2_exact, x), df2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(5e5, ml.ml_dispatch('vscale', f)), ml.eps)), 6)
    op = (lambda x: ml.sin(ml.ml_mtimes(ml.pi, x)))
    f = testclass.make(op, ml.ml_empty(), pref)
    n = ml.length(f)
    x = trigpts(n)
    v = ml.get(f, 'values')
    D5 = valsDiscretizationclass.diffmat(n, 5)
    df5 = ml.ml_mtimes(D5, v)
    df5_exact = (lambda x: ml.ml_mtimes(ml.ml_mpower(ml.pi, 5), ml.cos(ml.ml_mtimes(ml.pi, x))))
    err = ml.ml_sub(ml.ml_get(df5_exact, x), df5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.ml_dispatch('vscale', f)), ml.eps)), 7)
    n = ml.ml_add(n, 1)
    x = trigpts(n)
    v = ml.ml_get(op, x)
    D5 = valsDiscretizationclass.diffmat(n, 5)
    df5 = ml.ml_mtimes(D5, v)
    err = ml.ml_sub(ml.ml_get(df5_exact, x), df5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.ml_dispatch('vscale', f)), ml.eps)), 8)
    op = (lambda x: ml.sin(ml.ml_mtimes(ml.pi, x)))
    f = testclass.make(op, ml.ml_empty(), pref)
    n = ml.length(f)
    x = trigpts(n)
    v = ml.get(f, 'values')
    D6 = valsDiscretizationclass.diffmat(n, 6)
    df6 = ml.ml_mtimes(D6, v)
    df6_exact = (lambda x: ml.ml_mtimes(ml.ml_neg(ml.ml_mpower(ml.pi, 6)), ml.sin(ml.ml_mtimes(ml.pi, x))))
    err = ml.ml_sub(ml.ml_get(df6_exact, x), df6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e4, ml.ml_dispatch('vscale', f)), ml.eps)), 9)
    n = ml.ml_add(n, 1)
    x = trigpts(n)
    v = ml.ml_get(op, x)
    D6 = valsDiscretizationclass.diffmat(n, 6)
    df6 = ml.ml_mtimes(D6, v)
    err = ml.ml_sub(ml.ml_get(df6_exact, x), df6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e5, ml.ml_dispatch('vscale', f)), ml.eps)), 10)
    return pass_
