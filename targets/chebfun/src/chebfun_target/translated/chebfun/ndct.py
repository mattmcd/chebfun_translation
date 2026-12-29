"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/ndct.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
legpts = LazySymbol('chebfun_target.translated.legpts', 'legpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ndct(x: Any = _UNSET, coeffs: Any = _UNSET, th: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (x, coeffs, th) if _a is not _UNSET])
    if coeffs is not _UNSET:
        coeffs = ml.ml_copy(coeffs)
    vals = ml.ml_empty()
    c = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        coeffs = x
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, legpts, ml.size(coeffs, 1))
        x = _out_0
        th = _out_3
        vals = chebfun.ndct(x, coeffs, th)
        return vals
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, coeffs)
    n = _out_0
    m = _out_1
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        th = ml.real(ml.ml_mrdivide(ml.ml_mrdivide(ml.acos(x), 2), ml.pi))
    else:
        th = ml.real(ml.ml_mrdivide(ml.ml_mrdivide(th, 2), ml.pi))
    if ml.ml_bool(ml.ml_gt(ml.size(th, 2), 1)):
        ml.warning('CHEBFUN:CHEBTECH:fastChebyshevEval:xDim', 'Evaluation points should be a column vector.')
        th = ml.ml_get(th, ml.ML_COLON)
    c = coeffs
    c = ml.ml_set_cow(c, ml.ml_mrdivide(ml.ml_get(c, ml.ml_colon(2, ml.ml_end(c, 0, 2)), ml.ML_COLON), 2), ml.ml_colon(2, ml.ml_end(c, 0, 2)), ml.ML_COLON)
    c = ml.ml_vertcat(ml.ml_get(c, ml.ml_colon(ml.ml_end(c, 0, 2), 2, ml.ml_neg(1)), ml.ML_COLON), c)
    N = ml.ml_sub(ml.ml_mtimes(2, n), 1)
    K = 16
    s = ml.round(ml.ml_mtimes(N, th))
    t = ml.ml_add(ml.mod(s, N), 1)
    ds = ml.ml_mtimes(2, ml.ml_sub(ml.ml_mtimes(N, th), s))
    U = ml.ml_mtimes(ChebP(ml.ml_sub(K, 1), ds), besselCoeffs(K))
    k = ml.ml_mrdivide(ml.ml_mtimes(2, ml.ml_ctranspose(ml.ml_colon(ml.ml_neg(ml.ml_sub(n, 1)), ml.ml_sub(n, 1)))), ml.ml_sub(ml.ml_mtimes(2, n), 1))
    V = ChebP(ml.ml_sub(K, 1), k)
    vals = ml.zeros(ml.numel(x), m)
    for l in ml.ml_iter(ml.ml_colon(1, m)):
        C = ml.repmat(ml.ml_get(c, ml.ML_COLON, l), 1, K)
        tmp1 = ml.ifftshift(ml.ml_times(C, V), 1)
        tmp2 = ml.fft(tmp1, ml.ml_empty(), 1)
        vals = ml.ml_set_cow(vals, ml.sum(ml.ml_times(U, ml.ml_get(tmp2, t, ml.ML_COLON)), 2), ml.ML_COLON, l)
    if ml.ml_bool(ml.isreal(coeffs)):
        vals = ml.real(vals)
    elif ml.ml_bool(ml.isreal(ml.ml_mtimes(1j, coeffs))):
        vals = ml.imag(vals)
    return vals

def ChebP(n: Any = _UNSET, x: Any = _UNSET) -> Any:
    T = ml.ml_empty()
    N = ml.size(x, 1)
    T = ml.zeros(N, ml.ml_add(n, 1))
    T = ml.ml_set_cow(T, 1, ml.ML_COLON, 1)
    if ml.ml_bool(ml.ml_eq(n, 0)):
        return T
    T = ml.ml_set_cow(T, x, ml.ML_COLON, 2)
    twoX = ml.ml_mtimes(2, x)
    for k in ml.ml_iter(ml.ml_colon(2, n)):
        T = ml.ml_set_cow(T, ml.ml_sub(ml.ml_times(twoX, ml.ml_get(T, ml.ML_COLON, k)), ml.ml_get(T, ml.ML_COLON, ml.ml_sub(k, 1))), ml.ML_COLON, ml.ml_add(k, 1))
    return T

def besselCoeffs(K: Any = _UNSET) -> Any:
    cfs = ml.ml_empty()
    cfs = ml.ml_vertcat(ml.ml_horzcat(0.725276916440514, 0, ml.ml_neg(0.263810811846140), 0, 0.010721845410224, 0, ml.ml_neg(0.000188568764214), 0, 0.000001845983729, 0, ml.ml_neg(0.000000011505371), 0, 0.000000000049650, 0, ml.ml_neg(0.000000000000157), 0), ml.ml_horzcat(0, ml.ml_neg(1.237209415222620j), 0, 0.106368016662154j, 0, ml.ml_neg(0.002843803888523j), 0, 0.000037314601460j, 0, ml.ml_neg(0.000000291470262j), 0, 0.000000001511615j, 0, ml.ml_neg(0.000000000005586j), 0, 0.000000000000015j), ml.ml_horzcat(ml.ml_neg(0.263810811846140), 0, ml.ml_neg(0.249420239398158), 0, 0.014106236744931, 0, ml.ml_neg(0.000281370589589), 0, 0.000002945880969, 0, ml.ml_neg(0.000000019147182), 0, 0.000000000085036, 0, ml.ml_neg(0.000000000000275), 0), ml.ml_horzcat(0, 0.106368016662154j, 0, 0.033077433013562j, 0, ml.ml_neg(0.001395694044102j), 0, 0.000022213402600j, 0, ml.ml_neg(0.000000193519978j), 0, 0.000000001077127j, 0, ml.ml_neg(0.000000000004183j), 0, 0.000000000000012j), ml.ml_horzcat(0.010721845410224, 0, 0.014106236744931, 0, 0.003272735109015, 0, ml.ml_neg(0.000110186049486), 0, 0.000001459236547, 0, ml.ml_neg(0.000000010886489), 0, 0.000000000052987, 0, ml.ml_neg(0.000000000000183), 0), ml.ml_horzcat(0, ml.ml_neg(0.002843803888523j), 0, ml.ml_neg(0.001395694044102j), 0, ml.ml_neg(0.000258373068366j), 0, 0.000007238310730j, 0, ml.ml_neg(0.000000082089523j), 0, 0.000000000535538j, 0, ml.ml_neg(0.000000000002316j), 0, 0.000000000000007j), ml.ml_horzcat(ml.ml_neg(1.885687642135953e-04), 0, ml.ml_neg(2.813705895892196e-04), 0, ml.ml_neg(1.101860494855995e-04), 0, ml.ml_neg(1.697297037000288e-05), 0, 4.071920170840575e-07, 0, ml.ml_neg(4.038224124439603e-09), 0, 2.340743035825754e-11, 0, ml.ml_neg(9.107573296934322e-14), 0), ml.ml_horzcat(0, 3.731460145969448e-05j, 0, 2.221340260014939e-05j, 0, 7.238310730031504e-06j, 0, 9.548164341984993e-07j, 0, ml.ml_neg(2.003096829508016e-08j), 0, 1.765036265437698e-10j, 0, ml.ml_neg(9.204996298527833e-13j), 0, 3.255202808838026e-15j), ml.ml_horzcat(1.845983728936490e-06, 0, 2.945880968932915e-06, 0, 1.459236547111028e-06, 0, 4.071920170840575e-07, 0, 4.697021778082508e-08, 0, ml.ml_neg(8.755181580605211e-10), 0, 6.941023444886516e-12, 0, ml.ml_neg(3.290023459530936e-14), 0), ml.ml_horzcat(0, ml.ml_neg(2.914702622193488e-07j), 0, ml.ml_neg(1.935199775867226e-07j), 0, ml.ml_neg(8.208952270529682e-08j), 0, ml.ml_neg(2.003096829508016e-08j), 0, ml.ml_neg(2.052985055408922e-09j), 0, 3.442984249400081e-11j, 0, ml.ml_neg(2.480840754980324e-13j), 0, 1.077723939077946e-15j), ml.ml_horzcat(ml.ml_neg(1.150537142155097e-08), 0, ml.ml_neg(1.914718184703716e-08), 0, ml.ml_neg(1.088648898321836e-08), 0, ml.ml_neg(4.038224124439603e-09), 0, ml.ml_neg(8.755181580605211e-10), 0, ml.ml_neg(8.073385051984342e-11), 0, 1.230581586777325e-12, 0, ml.ml_neg(8.126572662991549e-15), 0), ml.ml_horzcat(0, 1.511615196341062e-09j, 0, 1.077126955246971e-09j, 0, 5.355382878799667e-10j, 0, 1.765036265437698e-10j, 0, 3.442984249400081e-11j, 0, 2.885566203117638e-12j, 0, ml.ml_neg(4.031057077166038e-14j), 0, 2.456927663965262e-16j), ml.ml_horzcat(4.965029850164547e-11, 0, 8.503608974664060e-11, 0, 5.298703065162090e-11, 0, 2.340743035825754e-11, 0, 6.941023444886516e-12, 0, 1.230581586777325e-12, 0, 9.452345289165531e-14, 0, ml.ml_neg(1.218719878432285e-15), 0), ml.ml_horzcat(0, ml.ml_neg(5.586166703739336e-12j), 0, ml.ml_neg(4.183174389936338e-12j), 0, ml.ml_neg(2.315969292837316e-12j), 0, ml.ml_neg(9.204996298527833e-13j), 0, ml.ml_neg(2.480840754980324e-13j), 0, ml.ml_neg(4.031057077166038e-14j), 0, 2.857751919953105e-15j, 0, 0), ml.ml_horzcat(ml.ml_neg(1.571252307825089e-13), 0, ml.ml_neg(2.747999062823869e-13), 0, ml.ml_neg(1.828391460048661e-13), 0, ml.ml_neg(9.107573296934322e-14), 0, ml.ml_neg(3.290023459530936e-14), 0, ml.ml_neg(8.126572662991549e-15), 0, ml.ml_neg(1.218719878432285e-15), 0, 0, 0), ml.ml_horzcat(0, 1.545890088268538e-14j, 0, 1.201101735269839e-14j, 0, 7.190168405679147e-15j, 0, 3.255202808838026e-15j, 0, 1.077723939077946e-15j, 0, 2.456927663965262e-16j, 0, 0, 0, 0))
    cfs = ml.ml_get(cfs, ml.ml_colon(1, K), ml.ml_colon(1, K))
    return cfs
