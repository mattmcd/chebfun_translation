"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_ellipj.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ellipj(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(6178)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    pass_ = ml.ml_set(pass_, do_test_ellipj((lambda x: ml.exp(x)), 0.6, xr, pref), 1)
    pass_ = ml.ml_set(pass_, do_test_ellipj((lambda x: ml.ml_horzcat(ml.exp(x), ml.sin(ml.ml_mtimes(ml.pi, x)))), 0.6, xr, pref), 2)
    pass_ = ml.ml_set(pass_, do_test_ellipj(0.3, (lambda x: ml.ml_mtimes(0.99, ml.abs(x))), xr, pref), 3)
    pass_ = ml.ml_set(pass_, do_test_ellipj(0.3, (lambda x: ml.ml_add(0.05, ml.abs(ml.ml_mtimes(0.9, ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x))))))), xr, pref), 4)
    pass_ = ml.ml_set(pass_, do_test_ellipj((lambda x: ml.exp(x)), (lambda x: ml.ml_mtimes(0.99, ml.abs(x))), xr, pref), 5)
    pass_ = ml.ml_set(pass_, do_test_ellipj((lambda x: ml.ml_horzcat(ml.exp(x), ml.sin(ml.ml_mtimes(ml.pi, x)))), (lambda x: ml.ml_add(0.05, ml.abs(ml.ml_mtimes(0.9, ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x))))))), xr, pref), 6)
    u = chebfun((lambda x: x), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'ellipj', u, 0.9, 1e-2)
    sn = _out_0
    cn = _out_1
    dn = _out_2
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'ellipj', xr, 0.9, 1e-2)
    sn_ex = _out_0
    cn_ex = _out_1
    dn_ex = _out_2
    sn_err = ml.ml_sub(ml.feval(sn, xr), sn_ex)
    cn_err = ml.ml_sub(ml.feval(cn, xr), cn_ex)
    dn_err = ml.ml_sub(ml.feval(dn, xr), dn_ex)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(sn_err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', sn)), ml.eps))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(cn_err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', cn)), ml.eps))))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(dn_err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', dn)), ml.eps)))), 7)
    return pass_

def do_test_ellipj(u_op: Any = _UNSET, m_op: Any = _UNSET, xr: Any = _UNSET, pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    u_is_fh = ml.isa(u_op, 'function_handle')
    m_is_fh = ml.isa(m_op, 'function_handle')
    if ml.ml_bool(u_is_fh):
        u = chebfun(u_op, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    else:
        u = u_op
    if ml.ml_bool(m_is_fh):
        m = chebfun(m_op, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1), pref)
    else:
        m = m_op
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'ellipj', u, m)
    sn = _out_0
    cn = _out_1
    dn = _out_2
    if ml.ml_bool((ml.ml_bool(u_is_fh) and ml.ml_bool(m_is_fh))):
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'ellipj', ml.ml_get(u_op, xr), ml.ml_get(m_op, xr))
        sn_ex = _out_0
        cn_ex = _out_1
        dn_ex = _out_2
    elif ml.ml_bool(u_is_fh):
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'ellipj', ml.ml_get(u_op, xr), m)
        sn_ex = _out_0
        cn_ex = _out_1
        dn_ex = _out_2
    elif ml.ml_bool(m_is_fh):
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'ellipj', u, ml.ml_get(m_op, xr))
        sn_ex = _out_0
        cn_ex = _out_1
        dn_ex = _out_2
    else:
        ml.error('Both u and m are scalars.')
    sn_err = ml.ml_sub(ml.feval(sn, xr), sn_ex)
    cn_err = ml.ml_sub(ml.feval(cn, xr), cn_ex)
    dn_err = ml.ml_sub(ml.feval(dn, xr), dn_ex)
    passtol_sn = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', sn)), ml.eps)
    passtol_cn = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', cn)), ml.eps)
    passtol_dn = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', dn)), ml.eps)
    pass_ = (ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(sn_err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', sn)), ml.eps))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(cn_err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', cn)), ml.eps))))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(dn_err, ml.ML_COLON), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.ml_dispatch('vscale', dn)), ml.eps))))
    return pass_
