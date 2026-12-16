"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/bndfun/test_innerProduct.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bndfun = LazySymbol('chebfun_target.translated.bndfun._class', 'bndfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_innerProduct(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(10, ml.eps)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    alpha = ml.ml_add(ml.ml_neg(0.194758928283640), 0.075474485412665j)
    beta = ml.ml_sub(ml.ml_neg(0.526634844879922), 0.685484380523668j)
    f = bndfun((lambda x: ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.struct('domain', dom), pref)
    g = bndfun((lambda x: ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.struct('domain', dom), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_dispatch('innerProduct', f, g)), ml.ml_mtimes(10, ml.eps)), 1)
    g = bndfun((lambda x: ml.cos(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), x))), ml.struct('domain', dom), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_dispatch('innerProduct', f, g)), ml.ml_mtimes(10, ml.eps)), 2)
    f = bndfun((lambda x: ml.exp(x)), ml.struct('domain', dom), pref)
    g = bndfun((lambda x: ml.exp(ml.ml_neg(x))), ml.struct('domain', dom), pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('innerProduct', f, g), 9)), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.max(ml.get(f, 'vscale'), ml.get(g, 'vscale'))), ml.eps)), 3)
    g = bndfun((lambda x: ml.sin(x)), ml.struct('domain', dom), pref)
    exact = ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(ml.exp(7), ml.ml_sub(ml.sin(7), ml.cos(7))), 2), ml.ml_mrdivide(ml.ml_mtimes(ml.exp(ml.ml_neg(2)), ml.ml_sub(ml.sin(ml.ml_neg(2)), ml.cos(ml.ml_neg(2)))), 2))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('innerProduct', f, g), exact)), ml.ml_mtimes(ml.ml_mtimes(ml.max(ml.get(f, 'vscale'), ml.get(g, 'vscale')), 10), ml.eps)), 4)
    f = bndfun((lambda x: ml.ml_sub(ml.exp(ml.ml_mtimes(1j, x)), 1)), ml.struct('domain', dom), pref)
    g = bndfun((lambda x: ml.ml_rdivide(1, ml.ml_add(1, ml.ml_mtimes(1j, ml.ml_power(x, 2))))), ml.struct('domain', dom), pref)
    h = bndfun((lambda x: ml.sinh(ml.ml_mtimes(x, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, 1j), 6))))), ml.struct('domain', dom), pref)
    ip1 = ml.ml_dispatch('innerProduct', ml.ml_mtimes(alpha, f), ml.ml_mtimes(beta, g))
    ip2 = ml.ml_mtimes(ml.ml_mtimes(ml.conj(alpha), beta), ml.ml_dispatch('innerProduct', f, g))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ip1, ip2)), ml.ml_mtimes(10, tol)), 5)
    ip1 = ml.ml_dispatch('innerProduct', g, h)
    ip2 = ml.ml_dispatch('innerProduct', h, g)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ip1, ml.conj(ip2))), tol), 6)
    ip1 = ml.ml_dispatch('innerProduct', ml.ml_add(f, g), h)
    ip2 = ml.ml_add(ml.ml_dispatch('innerProduct', f, h), ml.ml_dispatch('innerProduct', g, h))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ip1, ip2)), ml.ml_mtimes(ml.max(ml.ml_add(ml.get(f, 'vscale'), ml.get(g, 'vscale')), ml.get(h, 'vscale')), tol)), 7)
    ip1 = ml.ml_dispatch('innerProduct', f, ml.ml_add(g, h))
    ip2 = ml.ml_add(ml.ml_dispatch('innerProduct', f, g), ml.ml_dispatch('innerProduct', f, h))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ip1, ip2)), ml.ml_mtimes(ml.max(ml.ml_add(ml.get(g, 'vscale'), ml.get(h, 'vscale')), ml.get(f, 'vscale')), tol)), 8)
    nf2 = ml.ml_dispatch('innerProduct', f, f)
    ng2 = ml.ml_dispatch('innerProduct', g, g)
    nh2 = ml.ml_dispatch('innerProduct', h, h)
    n2vals = ml.ml_vertcat(nf2, ng2, nh2)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isreal(n2vals)) and ml.ml_bool(ml.all(ml.ml_ge(n2vals, 0)))), 9)
    f = bndfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x))), ml.struct('domain', dom), pref)
    g = bndfun((lambda x: ml.ml_horzcat(ml.exp(x), ml.ml_rdivide(1, ml.ml_add(1, ml.ml_power(x, 2))), ml.airy(x))), ml.struct('domain', dom), pref)
    ip = ml.ml_dispatch('innerProduct', f, g)
    exact = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(53.1070904269318222), 0.0025548835039100, ml.ml_neg(0.4683303433821355)), ml.ml_horzcat(773.70343924989359096771, 1.3148120368924471, 0.6450791915572742))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(ip, ml.ML_COLON), ml.ml_get(exact, ml.ML_COLON)), ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.max(ml.ml_horzcat(ml.eps, ml.eps))), ml.max(ml.ml_horzcat(ml.get(f, 'vscale'), ml.get(g, 'vscale'))))), 10)
    try:
        ip = ml.ml_dispatch('innerProduct', f, 2)
        pass_ = ml.ml_set(pass_, ml.false, 11)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:BNDFUN:innerProduct:input'), 11)
    pow1 = ml.ml_neg(0.3)
    pow2 = ml.ml_neg(0.5)
    op1 = (lambda dom=dom, pow1=pow1: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), pow1), ml.sin(x))))()
    op2 = (lambda dom=dom, pow2=pow2: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), pow2), ml.cos(ml.ml_mtimes(3, x)))))()
    pref = ml.ml_setfield(pref, 'blowup', ml.true)
    data = ml.ml_setfield(data, 'domain', dom)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(0, pow1))
    f = bndfun(op1, data, pref)
    data = ml.ml_setfield(data, 'domain', dom)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(0, pow2))
    g = bndfun(op2, data, pref)
    I = ml.ml_dispatch('innerProduct', f, g)
    I_exact = ml.ml_add(ml.ml_neg(0.65182492763883119), 0.47357853074362785j)
    err = ml.abs(ml.ml_sub(I, I_exact))
    tol = ml.ml_mtimes(ml.ml_mtimes(5e2, ml.eps), ml.abs(I_exact))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 12)
    return pass_
