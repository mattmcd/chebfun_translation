"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/classicfun/test_roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
unbndfun = LazySymbol('chebfun_target.translated.unbndfun._class', 'unbndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_roots(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    singData = ml.ml_empty()
    singPref = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    singPref = pref
    singPref = ml.ml_setfield(singPref, 'blowup', ml.true)
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_neg(2), 7))
    map = (lambda x: ml.ml_mrdivide(ml.ml_mtimes(ml.ml_add(x, 2), 100), 9))
    f = bndfun((lambda map=map: (lambda x: ml.besselj(0, ml.ml_get(map, x))))(), data, pref)
    r = ml.ml_get(map, ml.roots(f))
    exact = ml.ml_vertcat(2.40482555769577276862163, 5.52007811028631064959660, 8.65372791291101221695437, 11.7915344390142816137431, 14.9309177084877859477626, 18.0710639679109225431479, 21.2116366298792589590784, 24.3524715307493027370579, 27.4934791320402547958773, 30.6346064684319751175496, 33.7758202135735686842385, 36.9170983536640439797695, 40.0584257646282392947993, 43.1997917131767303575241, 46.3411883716618140186858, 49.4826098973978171736028, 52.6240518411149960292513, 55.7655107550199793116835, 58.9069839260809421328344, 62.0484691902271698828525, 65.1899648002068604406360, 68.3314693298567982709923, 71.4729816035937328250631, 74.6145006437018378838205, 77.7560256303880550377394, 80.8975558711376278637723, 84.0390907769381901578795, 87.1806298436411536512617, 90.3221726372104800557177, 93.4637187819447741711905, 96.6052679509962687781216, 99.7468198586805964702799)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, exact), ml.Inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.length(f)), ml.eps)), 1)
    k = 100
    f = bndfun((lambda k=k: (lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(ml.pi, k), x))))(), data, pref)
    r = ml.roots(f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, ml.ml_mrdivide(ml.ml_ctranspose(ml.ml_colon(ml.ml_mtimes(ml.ml_neg(2), k), ml.ml_mtimes(7, k))), k)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.get(f, 'vscale'))), 2)
    f = bndfun((lambda x: ml.ml_add(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_sub(x, 0.1), ml.ml_add(x, 0.9)), x), ml.ml_sub(x, 0.9)), ml.ml_mtimes(1e-14, ml.ml_power(x, 5)))), data, pref)
    r = ml.roots(f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.length(r), 4)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.feval(f, r), ml.inf), ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.get(f, 'vscale'))))), 3)
    f = bndfun((lambda x: x), data, pref)
    r = ml.roots(f)
    tol = ml.ml_mtimes(ml.eps, ml.get(f, 'vscale'))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(r), tol), 4)
    f = bndfun(ml.ml_vertcat(20.25, 0, 20.25))
    r = ml.roots(f)
    err = ml.norm(r, ml.inf)
    tol = ml.ml_mtimes(ml.eps, ml.get(f, 'vscale'))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.numel(r), 2)) and ml.ml_bool(ml.ml_lt(err, tol))), 5)
    f = bndfun((lambda x: ml.ml_add(1, ml.ml_power(x, 2))), data, pref)
    r = ml.roots(f, 'complex', 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, ml.ml_vertcat(1j, ml.ml_neg(1j))), ml.inf), ml.ml_mtimes(ml.eps, ml.get(f, 'vscale'))), 6)
    f = bndfun((lambda x: ml.ml_times(ml.ml_add(1, ml.ml_mtimes(25, ml.ml_power(x, 2))), ml.exp(x))), ml.struct('domain', ml.ml_horzcat(ml.ml_neg(1), 1)), pref)
    r = ml.roots(f, 'complex', 1, 'prune', 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(r, ml.ml_mrdivide(ml.ml_vertcat(1j, ml.ml_neg(1j)), 5)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), ml.get(f, 'vscale'))), 7)
    f = bndfun((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(10, ml.pi), x))), data, pref)
    r1 = ml.roots(f, 'complex', 1, 'recurse', 0)
    r2 = ml.roots(f, 'complex', 1)
    pass_ = ml.ml_set(pass_, ml.ml_ge(ml.numel(r2), ml.numel(r1)), 8)
    f = bndfun((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)), ml.ml_add(ml.ml_power(x, 2), 1))), data, pref)
    r = ml.roots(f)
    r2 = ml.ml_transpose(ml.ml_horzcat(ml.ml_colon(ml.ml_neg(2), 7), ml.ml_colon(ml.ml_neg(1.5), 6.5), ml.ml_nan(1, 11)))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_or(ml.ml_lt(ml.ml_sub(ml.ml_get(r, ml.ML_COLON), r2), ml.ml_mtimes(1e1, ml.max(ml.ml_mtimes(ml.eps, ml.get(f, 'vscale'))))), ml.isnan(r2))), 9)
    pow = ml.ml_neg(0.5)
    op = (lambda data=data, pow=pow: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(ml.ml_getfield(data, 'domain', False), 1)), pow), ml.cos(x))))()
    singData = data
    singData = ml.ml_setfield(singData, 'exponents', ml.ml_horzcat(pow, 0))
    f = bndfun(op, singData, singPref)
    r = ml.roots(f)
    r_exact = ml.ml_mtimes(ml.ml_vertcat(ml.ml_mrdivide(ml.ml_neg(1), 2), ml.ml_mrdivide(1, 2), ml.ml_mrdivide(3, 2)), ml.pi)
    err = ml.ml_sub(r, r_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.get(f, 'vscale')), ml.eps)), 10)
    data = ml.ml_setfield(data, 'domain', ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf))
    op = (lambda x: ml.ml_sub(ml.ml_times(ml.ml_power(x, 2), ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2))))), 2))
    singData = data
    singData = ml.ml_setfield(singData, 'exponents', ml.ml_horzcat(2, 2))
    f = unbndfun(op, singData, singPref)
    r = ml.roots(f)
    rExact = ml.ml_vertcat(ml.ml_neg(1.4962104914103104707), 1.4962104914103104707)
    err = ml.ml_sub(r, rExact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.get(f, 'vscale'))), 11)
    return pass_
