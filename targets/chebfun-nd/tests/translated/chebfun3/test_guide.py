"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_guide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_guide(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_rdivide(1, ml.ml_add(ml.ml_add(ml.ml_add(1, ml.ml_power(x, 2)), ml.ml_power(y, 2)), ml.ml_power(z, 2)))), '@(x,y,z)1./(1+x.^2+y.^2+z.^2)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, 0, 0.5, 0.5), ml.ml_mrdivide(2, 3))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum3', f), 4.28685406230184188268)), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('mean3', f), ml.ml_mtimes(ml.ml_mrdivide(1, 8), 4.28685406230184188268))), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('max3', f), 1)), tol), 4)
    f1 = chebfun(ml.ml_anon((lambda x: ml.exp(x)), '@(x)exp(x)'))
    len1D = ml.length(f1)
    f3 = chebfun3(ml.ml_anon((lambda x, y, z: ml.exp(x)), '@(x,y,z)exp(x)'))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, f3)
    m3 = _out_0
    n3 = _out_1
    p3 = _out_2
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(m3, ml.ml_mtimes(2, len1D))) and ml.ml_bool(ml.ml_eq(n3, 1)))) and ml.ml_bool(ml.ml_eq(p3, 1))), 5)
    f3 = chebfun3(ml.ml_anon((lambda x, y, z: ml.exp(y)), '@(x,y,z)exp(y)'))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, f3)
    m3 = _out_0
    n3 = _out_1
    p3 = _out_2
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(m3, 1)) and ml.ml_bool(ml.ml_lt(n3, ml.ml_mtimes(2, len1D))))) and ml.ml_bool(ml.ml_eq(p3, 1))), 6)
    f3 = chebfun3(ml.ml_anon((lambda x, y, z: ml.exp(z)), '@(x,y,z)exp(z)'))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, f3)
    m3 = _out_0
    n3 = _out_1
    p3 = _out_2
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_eq(m3, 1)) and ml.ml_bool(ml.ml_eq(n3, 1)))) and ml.ml_bool(ml.ml_lt(p3, ml.ml_mtimes(2, len1D)))), 7)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_add(x, ml.ml_times(y, z)))), '@(x,y,z)sin(x+y.*z)'))
    g = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_rdivide(ml.cos(ml.ml_mtimes(15, ml.exp(z))), ml.ml_add(ml.ml_add(ml.ml_add(5, ml.ml_power(x, 3)), ml.ml_mtimes(2, ml.ml_power(y, 2))), z))), '@(x,y,z)cos(15*exp(z))./(5+x.^3+2*y.^2+z)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_le(ml.ml_dispatch('max3', ml.ml_times(f, g)), ml.ml_mtimes(ml.ml_dispatch('max3', f), ml.ml_dispatch('max3', g))), 8)
    curve = chebfun(ml.ml_anon((lambda t: ml.ml_horzcat(ml.cos(t), ml.sin(t), ml.ml_mrdivide(t, ml.ml_mtimes(8, ml.pi)))), '@(t)[cos(t)sin(t)t/(8*pi)]'), ml.ml_horzcat(0, ml.ml_mtimes(8, ml.pi)))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(x, ml.ml_times(y, z))), '@(x,y,z)x+y.*z'))
    I = ml.integral(f, curve)
    exact = ml.ml_mrdivide(ml.ml_neg(ml.sqrt(ml.ml_add(1, ml.ml_mpower(ml.ml_mtimes(8, ml.pi), 2)))), ml.ml_mtimes(8, ml.pi))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(I, exact)), tol), 9)
    ff = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_sub(ml.tanh(ml.ml_mtimes(3, ml.sin(x))), ml.ml_power(ml.sin(ml.ml_add(y, ml.ml_mrdivide(1, 2))), 2)), ml.cos(ml.ml_mtimes(6, z)))), '@(x,y,z)tanh(3*sin(x))-(sin(y+1/2)).^2+cos(6*z)')
    dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, ml.ml_neg(ml.pi), ml.pi, ml.ml_neg(ml.pi), ml.pi)
    fTrig = chebfun3(ff, dom, 'trig')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, fTrig)
    m = _out_0
    n = _out_1
    p = _out_2
    fCheb = chebfun3(ff, dom)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, fCheb)
    m_fCheb = _out_0
    n_fCheb = _out_1
    p_fCheb = _out_2
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_le(m, m_fCheb)) and ml.ml_bool(ml.ml_le(n, n_fCheb)))) and ml.ml_bool(ml.ml_le(p, p_fCheb))), 10)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_add(ml.ml_add(x, ml.ml_mtimes(2, y)), ml.ml_mtimes(3, z)))), '@(x,y,z)sin(x+2*y+3*z)'))
    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, ml.ml_dispatch, 'hosvd', f)
    sv = _out_0
    Score = _out_1
    Scols = _out_2
    Srows = _out_3
    Stubes = _out_4
    sv1 = ml.ml_cell_get(sv, 1)
    sv2 = ml.ml_cell_get(sv, 2)
    sv3 = ml.ml_cell_get(sv, 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_le(ml.ml_get(sv1, 2), ml.ml_get(sv1, 2)), 11)
    pass_ = ml.ml_set_cow(pass_, ml.ml_le(ml.ml_get(sv2, 2), ml.ml_get(sv2, 2)), 12)
    pass_ = ml.ml_set_cow(pass_, ml.ml_le(ml.ml_get(sv3, 2), ml.ml_get(sv3, 2)), 13)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.eye(ml.size(Scols, 2)), ml.ml_mtimes(ml.ml_ctranspose(Scols), Scols))), tol), 14)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.eye(ml.size(Srows, 2)), ml.ml_mtimes(ml.ml_ctranspose(Srows), Srows))), tol), 15)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.eye(ml.size(Stubes, 2)), ml.ml_mtimes(ml.ml_ctranspose(Stubes), Stubes))), tol), 16)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.squeeze(ml.ml_times(ml.ml_get(Score, 1, ml.ML_COLON, ml.ML_COLON), ml.ml_get(Score, 2, ml.ML_COLON, ml.ML_COLON)))), tol), 17)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.squeeze(ml.ml_times(ml.ml_get(Score, ml.ML_COLON, 1, ml.ML_COLON), ml.ml_get(Score, ml.ML_COLON, 2, ml.ML_COLON)))), tol), 18)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_times(ml.ml_get(Score, ml.ML_COLON, ml.ML_COLON, 1), ml.ml_get(Score, ml.ML_COLON, ml.ML_COLON, 2))), tol), 19)
    return pass_
