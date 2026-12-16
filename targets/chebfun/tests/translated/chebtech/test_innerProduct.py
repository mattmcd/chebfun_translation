"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_innerProduct.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_innerProduct(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    alpha = ml.ml_add(ml.ml_neg(0.194758928283640), 0.075474485412665j)
    beta = ml.ml_sub(ml.ml_neg(0.526634844879922), 0.685484380523668j)
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.ml_empty(), pref)
        g = testclass.make((lambda x: ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.ml_empty(), pref)
        tol_f = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', f))
        tol_g = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', g))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_dispatch('innerProduct', f, g)), ml.max(tol_f, tol_g)), n, 1)
        g = testclass.make((lambda x: ml.cos(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), x))), ml.ml_empty(), pref)
        tol_g = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', g))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_dispatch('innerProduct', f, g)), ml.max(tol_f, tol_g)), n, 2)
        f = testclass.make((lambda x: ml.exp(x)), ml.ml_empty(), pref)
        g = testclass.make((lambda x: ml.exp(ml.ml_neg(x))), ml.ml_empty(), pref)
        tol_f = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', f))
        tol_g = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', g))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('innerProduct', f, g), 2)), ml.max(tol_f, tol_g)), n, 3)
        g = testclass.make((lambda x: ml.sin(x)), ml.ml_empty(), pref)
        tol_g = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', g))
        exact = ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(ml.exp(1), ml.ml_sub(ml.sin(1), ml.cos(1))), 2), ml.ml_mrdivide(ml.ml_mtimes(ml.exp(ml.ml_neg(1)), ml.ml_sub(ml.sin(ml.ml_neg(1)), ml.cos(ml.ml_neg(1)))), 2))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('innerProduct', f, g), exact)), ml.max(tol_f, tol_g)), n, 4)
        f = testclass.make((lambda x: ml.ml_sub(ml.exp(x), 1)))
        g = testclass.make((lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(1j, ml.ml_power(x, 2))))))
        h = testclass.make((lambda x: ml.sinh(ml.ml_mtimes(x, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, 1j), 6))))))
        tol_f = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', f))
        tol_g = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', g))
        tol_h = ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.ml_dispatch('vscale', h))
        ip1 = ml.ml_dispatch('innerProduct', ml.ml_mtimes(alpha, f), ml.ml_mtimes(beta, g))
        ip2 = ml.ml_mtimes(ml.ml_mtimes(ml.conj(alpha), beta), ml.ml_dispatch('innerProduct', f, g))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ip1, ip2)), ml.max(tol_f, tol_g)), n, 5)
        ip1 = ml.ml_dispatch('innerProduct', g, h)
        ip2 = ml.ml_dispatch('innerProduct', h, g)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ip1, ml.conj(ip2))), ml.max(tol_g, tol_h)), n, 6)
        ip1 = ml.ml_dispatch('innerProduct', ml.ml_add(f, g), h)
        ip2 = ml.ml_add(ml.ml_dispatch('innerProduct', f, h), ml.ml_dispatch('innerProduct', g, h))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ip1, ip2)), ml.max(ml.ml_horzcat(tol_f, tol_g, tol_h))), n, 7)
        ip1 = ml.ml_dispatch('innerProduct', f, ml.ml_add(g, h))
        ip2 = ml.ml_add(ml.ml_dispatch('innerProduct', f, g), ml.ml_dispatch('innerProduct', f, h))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ip1, ip2)), ml.max(ml.ml_horzcat(tol_f, tol_g, tol_h))), n, 8)
        nf2 = ml.ml_dispatch('innerProduct', f, f)
        ng2 = ml.ml_dispatch('innerProduct', g, g)
        nh2 = ml.ml_dispatch('innerProduct', h, h)
        n2vals = ml.ml_vertcat(nf2, ng2, nh2)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isreal(n2vals)) and ml.ml_bool(ml.all(ml.ml_ge(n2vals, 0)))), n, 9)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))))
        g = testclass.make((lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2))), ml.airy(x))))
        tol_f = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)))
        tol_g = ml.ml_mtimes(10, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))
        ip = ml.ml_dispatch('innerProduct', f, g)
        exact = ml.ml_vertcat(ml.ml_horzcat(0.663493666631241, 0, ml.ml_neg(0.135033172317858)), ml.ml_horzcat(1.933421496200713, 1.365866063614065, 0.592109441404267))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(ip, ml.ML_COLON), ml.ml_get(exact, ml.ML_COLON)), ml.inf), ml.max(tol_f, tol_g)), n, 10)
        try:
            ip = ml.ml_dispatch('innerProduct', f, 2)
            pass_ = ml.ml_set(pass_, ml.false, n, 11)
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBTECH:innerProduct:input'), n, 11)
    return pass_
