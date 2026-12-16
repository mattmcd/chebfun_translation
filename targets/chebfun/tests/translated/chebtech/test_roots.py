"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_roots(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    for n in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(n, 1)):
            testclass = chebtech1()
        else:
            testclass = chebtech2()
        map = (lambda x: ml.ml_mtimes(ml.ml_add(x, 1), 50))
        f = testclass.make((lambda map=map: (lambda x: ml.besselj(0, ml.ml_get(map, x))))(), ml.ml_empty(), pref)
        r = ml.ml_get(map, ml.roots(f))
        exact = ml.ml_vertcat(2.40482555769577276862163, 5.52007811028631064959660, 8.65372791291101221695437, 11.7915344390142816137431, 14.9309177084877859477626, 18.0710639679109225431479, 21.2116366298792589590784, 24.3524715307493027370579, 27.4934791320402547958773, 30.6346064684319751175496, 33.7758202135735686842385, 36.9170983536640439797695, 40.0584257646282392947993, 43.1997917131767303575241, 46.3411883716618140186858, 49.4826098973978171736028, 52.6240518411149960292513, 55.7655107550199793116835, 58.9069839260809421328344, 62.0484691902271698828525, 65.1899648002068604406360, 68.3314693298567982709923, 71.4729816035937328250631, 74.6145006437018378838205, 77.7560256303880550377394, 80.8975558711376278637723, 84.0390907769381901578795, 87.1806298436411536512617, 90.3221726372104800557177, 93.4637187819447741711905, 96.6052679509962687781216, 99.7468198586805964702799)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, exact), ml.Inf), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.length(f)), ml.eps)), n, 1)
        k = 500
        f = testclass.make((lambda k=k: (lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(ml.pi, k), x))))(), ml.ml_empty(), pref)
        r = ml.roots(f)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, ml.ml_mrdivide(ml.ml_ctranspose(ml.ml_colon(ml.ml_neg(k), k)), k)), ml.inf), ml.ml_mtimes(ml.length(f), ml.eps)), n, 2)
        f = testclass.make((lambda x: ml.ml_add(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_sub(x, 0.1), ml.ml_add(x, 0.9)), x), ml.ml_sub(x, 0.9)), ml.ml_mtimes(1e-14, ml.ml_power(x, 5)))), ml.ml_empty(), pref)
        r = ml.roots(f)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.length(r), 4)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.feval(f, r), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.length(f)), ml.eps)))), n, 3)
        f = testclass.make(ml.ml_vertcat(ml.ml_neg(1), 1), ml.ml_empty(), pref)
        r = ml.roots(f)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(r, 0)), n, 4)
        f = testclass.make(ml.ml_vertcat(1, 0, 1))
        r = ml.roots(f)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(r), 2)) and ml.ml_bool(ml.ml_lt(ml.norm(r, ml.inf), ml.eps))), n, 5)
        f = testclass.make((lambda x: ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(x, 2)))), ml.ml_empty(), pref)
        r = ml.roots(f, 'complex', 1)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, ml.ml_mrdivide(ml.ml_vertcat(1j, ml.ml_neg(1j)), 5)), ml.inf), ml.ml_mtimes(10, ml.eps)), n, 6)
        f = testclass.make((lambda x: ml.ml_times(ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(x, 2))), ml.exp(x))), ml.ml_empty(), pref)
        r = ml.roots(f, 'complex', 1, 'prune', 1)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, ml.ml_mrdivide(ml.ml_vertcat(1j, ml.ml_neg(1j)), 5)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.length(f)), ml.eps)), n, 7)
        f = testclass.make((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(100, ml.pi), x))))
        r1 = ml.roots(f, 'complex', 1, 'recurse', 0)
        r2 = ml.roots(f, 'complex', 1)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(r1), 201)) and ml.ml_bool(ml.ml_ge(ml.numel(r2), 213))), n, 8)
        f = testclass.make((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)))), ml.ml_empty(), pref)
        r = ml.roots(f)
        r2 = ml.ml_transpose(ml.ml_horzcat(ml.ml_neg(1), 0, 1, ml.ml_neg(0.5), 0.5, ml.NaN))
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_or(ml.ml_lt(ml.ml_sub(ml.ml_get(r, ml.ML_COLON), r2), ml.ml_mtimes(ml.ml_mtimes(10, ml.length(f)), ml.eps)), ml.isnan(r2))), n, 9)
        f = testclass.make((lambda x: ml.ml_sub(ml.ml_add(ml.ml_mtimes(1e-10, ml.ml_power(x, 3)), ml.ml_power(x, 2)), 1e-12)), ml.ml_empty(), pref)
        r = ml.roots(f, 'qz', 1)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.isempty(r)), n, 10)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.feval(f, r), ml.inf), ml.ml_mtimes(10, ml.eps)), n, 11)
        f = testclass.make((lambda x: ml.ml_times(ml.ml_sub(x, 0.5), ml.ml_sub(x, ml.ml_mrdivide(1, 3)))), ml.ml_empty(), pref)
        r = ml.roots(f, 'qz', 1)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.feval(f, r), ml.inf), ml.eps), n, 12)
    return pass_
