"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_innerProduct.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_innerProduct(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    alpha = ml.ml_add(ml.ml_neg(0.194758928283640), 0.075474485412665j)
    beta = ml.ml_sub(ml.ml_neg(0.526634844879922), 0.685484380523668j)
    testclass = trigtech()
    f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.ml_empty(), pref)
    g = testclass.make((lambda x: ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.ml_empty(), pref)
    tol_f = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', f))
    tol_g = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', g))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_dispatch('innerProduct', f, g)), ml.max(tol_f, tol_g)), 1)
    g = testclass.make((lambda x: ml.cos(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), x))), ml.ml_empty(), pref)
    tol_g = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', g))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_dispatch('innerProduct', f, g)), ml.max(tol_f, tol_g)), 2)
    f = testclass.make((lambda x: ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x)))), ml.ml_empty(), pref)
    g = testclass.make((lambda x: ml.exp(ml.ml_neg(ml.cos(ml.ml_mtimes(ml.pi, x))))), ml.ml_empty(), pref)
    tol_f = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', f))
    tol_g = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', g))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('innerProduct', f, g), 2)), ml.max(tol_f, tol_g)), 3)
    f = testclass.make((lambda x: ml.ml_add(1, ml.ml_mtimes(0, x))), ml.ml_empty(), pref)
    g = testclass.make((lambda x: ml.ml_power(ml.sin(ml.ml_mtimes(ml.pi, x)), 4)), ml.ml_empty(), pref)
    tol_g = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', g))
    exact = ml.ml_mrdivide(3, 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('innerProduct', f, g), exact)), ml.max(tol_f, tol_g)), 4)
    f = testclass.make((lambda x: ml.ml_power(ml.sin(ml.ml_mtimes(ml.pi, x)), 4)))
    g = testclass.make((lambda x: ml.exp(ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))))
    h = testclass.make((lambda x: ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(1j, 4), ml.pi), x))))
    tol_f = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', f))
    tol_g = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', g))
    tol_h = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', h))
    ip1 = ml.ml_dispatch('innerProduct', ml.ml_mtimes(alpha, f), ml.ml_mtimes(beta, g))
    ip2 = ml.ml_mtimes(ml.ml_mtimes(ml.conj(alpha), beta), ml.ml_dispatch('innerProduct', f, g))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ip1, ip2)), ml.max(tol_f, tol_g)), 5)
    ip1 = ml.ml_dispatch('innerProduct', g, h)
    ip2 = ml.ml_dispatch('innerProduct', h, g)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ip1, ml.conj(ip2))), ml.max(tol_g, tol_h)), 6)
    ip1 = ml.ml_dispatch('innerProduct', ml.ml_add(f, g), h)
    ip2 = ml.ml_add(ml.ml_dispatch('innerProduct', f, h), ml.ml_dispatch('innerProduct', g, h))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ip1, ip2)), ml.max(ml.ml_horzcat(tol_f, tol_g, tol_h))), 7)
    ip1 = ml.ml_dispatch('innerProduct', f, ml.ml_add(g, h))
    ip2 = ml.ml_add(ml.ml_dispatch('innerProduct', f, g), ml.ml_dispatch('innerProduct', f, h))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ip1, ip2)), ml.max(ml.ml_horzcat(tol_f, tol_g, tol_h))), 8)
    nf2 = ml.ml_dispatch('innerProduct', f, f)
    ng2 = ml.ml_dispatch('innerProduct', g, g)
    nh2 = ml.ml_dispatch('innerProduct', h, h)
    n2vals = ml.ml_vertcat(nf2, ng2, nh2)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isreal(n2vals)) and ml.ml_bool(ml.all(ml.ml_ge(n2vals, 0)))), 9)
    f = testclass.make((lambda x: ml.ml_horzcat(ml.cos(ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))), ml.exp(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.sin(ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, x)))))))
    g = testclass.make((lambda x: ml.ml_horzcat(ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x))), ml.exp(ml.ml_neg(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))), ml.cos(ml.ml_mtimes(ml.pi, x)))))
    tol_f = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))
    tol_g = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))
    ip = ml.ml_dispatch('innerProduct', f, g)
    exact = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(0.765066454912991), ml.ml_neg(1.032310819204998), 0), ml.ml_horzcat(3.204359383938947, 2, 0), ml.ml_horzcat(0, 0, 0))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(ip, ml.ML_COLON), ml.ml_get(exact, ml.ML_COLON)), ml.inf), ml.max(tol_f, tol_g)), 10)
    try:
        ip = ml.ml_dispatch('innerProduct', f, 2)
        pass_ = ml.ml_set(pass_, ml.false, 11)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TRIGTECH:innerProduct:input'), 11)
    return pass_
