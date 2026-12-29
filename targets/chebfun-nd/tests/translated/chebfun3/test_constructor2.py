"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_constructor2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    exactCoeffs = ml.rand(3, 3, 3)
    constructorCoeffs = ml.ml_dispatch('chebcoeffs3', chebfun3(exactCoeffs, 'coeffs'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(exactCoeffs, ml.ML_COLON), ml.ml_get(constructorCoeffs, ml.ML_COLON))), ml.ml_mtimes(10, tol)), 1)
    exactCoeffs = ml.rand(4, 4, 4)
    constructorCoeffs = ml.ml_dispatch('chebcoeffs3', chebfun3(exactCoeffs, 'coeffs'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(exactCoeffs, ml.ML_COLON), ml.ml_get(constructorCoeffs, ml.ML_COLON))), ml.ml_mtimes(10, tol)), 2)
    f1 = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.sin(ml.ml_mtimes(ml.pi, y))), ml.cos(ml.ml_mtimes(ml.pi, z)))), '@(x,y,z)cos(pi*x).*sin(pi*y).*cos(pi*z)'), 'trig')
    f2 = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.sin(ml.ml_mtimes(ml.pi, y))), ml.cos(ml.ml_mtimes(ml.pi, z)))), '@(x,y,z)cos(pi*x).*sin(pi*y).*cos(pi*z)'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1, f2)), tol), 3)
    f1 = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, y)))), ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, z)))))), '@(x,y,z)cos(pi*cos(pi*x)+pi*sin(pi*y)+pi*cos(pi*z))'), 'trig')
    f2 = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, y)))), ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, z)))))), '@(x,y,z)cos(pi*cos(pi*x)+pi*sin(pi*y)+pi*cos(pi*z))'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1, f2)), ml.ml_mtimes(10, tol)), 4)
    colTech = ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f1, 'cols'), 'funs', False), 1), 'tech')
    rowTech = ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f1, 'rows'), 'funs', False), 1), 'tech')
    tubeTech = ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f1, 'tubes'), 'funs', False), 1), 'tech')
    pass_ = ml.ml_set_cow(pass_, ml.isa(colTech(), 'trigtech'), 5)
    pass_ = ml.ml_set_cow(pass_, ml.isa(rowTech(), 'trigtech'), 6)
    pass_ = ml.ml_set_cow(pass_, ml.isa(tubeTech(), 'trigtech'), 7)
    f1 = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, y)))), ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, z)))))), '@(x,y,z)cos(pi*cos(pi*x)+pi*sin(pi*y)+pi*cos(pi*z))'), 'periodic')
    f2 = chebfun3(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, x))), ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, y)))), ml.ml_mtimes(ml.pi, ml.cos(ml.ml_mtimes(ml.pi, z)))))), '@(x,y,z)cos(pi*cos(pi*x)+pi*sin(pi*y)+pi*cos(pi*z))'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, ml.ml_neg(1), 1), 'periodic')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f1, f2)), ml.ml_mtimes(10, tol)), 8)
    colTech = ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f1, 'cols'), 'funs', False), 1), 'tech')
    rowTech = ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f1, 'rows'), 'funs', False), 1), 'tech')
    tubeTech = ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f1, 'tubes'), 'funs', False), 1), 'tech')
    pass_ = ml.ml_set_cow(pass_, ml.isa(colTech(), 'trigtech'), 9)
    pass_ = ml.ml_set_cow(pass_, ml.isa(rowTech(), 'trigtech'), 10)
    pass_ = ml.ml_set_cow(pass_, ml.isa(tubeTech(), 'trigtech'), 11)
    f = chebfun3(1, 'coeffs')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, 1)), tol), 12)
    ff = ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_neg(x), ml.sin(ml.sqrt(ml.ml_add(ml.ml_add(ml.ml_add(x, 15), ml.ml_mtimes(2, y)), ml.ml_mtimes(3, z)))))), '@(x,y,z)-x.*sin(sqrt(x+15+2*y+3*z))')
    f = chebfun3(ff)
    fEps = chebfun3(ff, 'eps', 1e-8)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, f)
    m = _out_0
    n = _out_1
    p = _out_2
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.length, fEps)
    mEps = _out_0
    nEps = _out_1
    pEps = _out_2
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(mEps, m)) and ml.ml_bool(ml.ml_lt(nEps, n)))) and ml.ml_bool(ml.ml_lt(pEps, p))), 13)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, f)
    r1 = _out_0
    r2 = _out_1
    r3 = _out_2
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, fEps)
    r1Eps = _out_0
    r2Eps = _out_1
    r3Eps = _out_2
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_lt(r1Eps, r1)) and ml.ml_bool(ml.ml_lt(r2Eps, r2)))) and ml.ml_bool(ml.ml_lt(r3Eps, r3))), 14)
    f = chebfun3('pi')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_sub(ml.ml_get(f, 0, 0, 0), ml.pi), tol), 15)
    f = chebfun3('cos(alpha)')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_sub(ml.ml_get(f, 0, 0, 0), ml.cos(0)), tol), 16)
    f = chebfun3('x+y')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_sub(ml.ml_get(f, 0.25, 0.5, 0), 0.75), tol), 17)
    f = chebfun3('cos(x+y+z)')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_sub(ml.ml_get(f, 0.25, 0.5, ml.ml_neg(0.3)), ml.cos(ml.ml_sub(ml.ml_add(0.25, 0.5), 0.3))), tol), 18)
    try:
        f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(z, ml.ml_power(x, 2)), ml.exp(ml.sin(ml.ml_add(x, y))))), '@(x,y,z)z.*x.^2.*exp(sin(x+y))'), 'equi')
        pass_ = ml.ml_set_cow(pass_, ml.false, 19)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN3:constructor:equi'), 19)
    return pass_
