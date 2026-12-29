"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_separableFormat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_separableFormat(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2))), '@(x,y,u)diff(u,2,1)+diff(u,2,2)'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebop2.separableFormat, N)
    U = _out_0
    S = _out_1
    V = _out_2
    pass_ = ml.ml_set_cow(pass_, checkCoeffs(ml.ml_getfield(N, 'coeffs'), U, S, V), 1)
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_add(ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2)), ml.ml_mtimes(100, u))), '@(x,y,u)diff(u,2,1)+diff(u,2,2)+100*u'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebop2.separableFormat, N)
    U = _out_0
    S = _out_1
    V = _out_2
    pass_ = ml.ml_set_cow(pass_, checkCoeffs(ml.ml_getfield(N, 'coeffs'), U, S, V), 2)
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_add(ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2)), ml.ml_times(ml.ml_add(ml.ml_mtimes(10, x), y), u))), '@(x,y,u)diff(u,2,1)+diff(u,2,2)+(10*x+y).*u'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebop2.separableFormat, N)
    U = _out_0
    S = _out_1
    V = _out_2
    pass_ = ml.ml_set_cow(pass_, checkCoeffs(ml.ml_getfield(N, 'coeffs'), U, S, V), 3)
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_add(ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2)), ml.ml_times(ml.cos(ml.ml_mtimes(100, x)), u))), '@(x,y,u)diff(u,2,1)+diff(u,2,2)+cos(100*x).*u'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebop2.separableFormat, N)
    U = _out_0
    S = _out_1
    V = _out_2
    pass_ = ml.ml_set_cow(pass_, checkCoeffs(ml.ml_getfield(N, 'coeffs'), U, S, V), 4)
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_add(ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2)), ml.ml_times(ml.ml_add(10, y), u))), '@(x,y,u)diff(u,2,1)+diff(u,2,2)+(10+y).*u'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebop2.separableFormat, N)
    U = _out_0
    S = _out_1
    V = _out_2
    pass_ = ml.ml_set_cow(pass_, checkCoeffs(ml.ml_getfield(N, 'coeffs'), U, S, V), 5)
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_add(ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2)), ml.ml_times(ml.ml_add(10, y), u))), '@(x,y,u)diff(u,2,1)+diff(u,2,2)+(10+y).*u'), ml.ml_horzcat(ml.ml_neg(1), ml.ml_mrdivide(ml.pi, 3), ml.ml_mrdivide(ml.ml_neg(ml.sqrt(3)), 2), 1.1))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebop2.separableFormat, N)
    U = _out_0
    S = _out_1
    V = _out_2
    pass_ = ml.ml_set_cow(pass_, checkCoeffs(ml.ml_getfield(N, 'coeffs'), U, S, V), 6)
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_add(ml.ml_add(ml.ml_times(ml.ml_add(1, ml.ml_power(x, 2)), ml.diff(u, 2, 1)), ml.diff(u, 2, 2)), u)), '@(x,y,u)(1+x.^2).*diff(u,2,1)+diff(u,2,2)+u'), ml.ml_horzcat(ml.ml_neg(1), ml.ml_mrdivide(ml.pi, 3), ml.ml_mrdivide(ml.ml_neg(ml.sqrt(3)), 2), 1.1))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebop2.separableFormat, N)
    U = _out_0
    S = _out_1
    V = _out_2
    pass_ = ml.ml_set_cow(pass_, checkCoeffs(ml.ml_getfield(N, 'coeffs'), U, S, V), 7)
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_sub(ml.diff(u, 1, 1), ml.diff(u, 2, 2))), '@(x,y,u)diff(u,1,1)-diff(u,2,2)'), ml.ml_horzcat(ml.ml_neg(1), 1, 0, 10))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebop2.separableFormat, N)
    U = _out_0
    S = _out_1
    V = _out_2
    pass_ = ml.ml_set_cow(pass_, checkCoeffs(ml.ml_getfield(N, 'coeffs'), U, S, V), 8)
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_add(ml.ml_sub(ml.diff(u, 1, 2), ml.ml_times(ml.ml_power(x, 2), ml.diff(u, 2, 2))), ml.ml_times(y, u))), '@(x,y,u)diff(u,1,2)-x.^2.*diff(u,2,2)+y.*u'), ml.ml_horzcat(ml.ml_neg(1), 1, 0, 10))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebop2.separableFormat, N)
    U = _out_0
    S = _out_1
    V = _out_2
    pass_ = ml.ml_set_cow(pass_, checkCoeffs(ml.ml_getfield(N, 'coeffs'), U, S, V), 9)
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_mtimes(1j, ml.diff(u, 1, 1))), '@(x,y,u)1i*diff(u,1,1)'))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebop2.separableFormat, N)
    U = _out_0
    S = _out_1
    V = _out_2
    pass_ = ml.ml_set_cow(pass_, checkCoeffs(ml.ml_getfield(N, 'coeffs'), U, S, V), 10)
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_add(ml.ml_mtimes(1j, ml.diff(u, 1, 1)), ml.ml_mtimes(ml.ml_add(1, 1j), ml.diff(u, 1, 2)))), '@(x,y,u)1i*diff(u,1,1)+(1+1i)*diff(u,1,2)'))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebop2.separableFormat, N)
    U = _out_0
    S = _out_1
    V = _out_2
    pass_ = ml.ml_set_cow(pass_, checkCoeffs(ml.ml_getfield(N, 'coeffs'), U, S, V), 11)
    hb = 0.0256
    N = chebop2((lambda hb=hb: ml.ml_anon((lambda x, y, u: ml.ml_sub(ml.ml_add(ml.ml_mtimes(ml.ml_mtimes(1j, hb), ml.diff(u, 1, 1)), ml.ml_mtimes(ml.ml_mpower(hb, 2), ml.diff(u, 2, 2))), ml.ml_times(ml.ml_power(x, 2), u))), '@(x,y,u)1i*hb*diff(u,1,1)+hb^2*diff(u,2,2)-x.^2.*u'))(), ml.ml_horzcat(ml.ml_neg(1), 1, 0, 10))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebop2.separableFormat, N)
    U = _out_0
    S = _out_1
    V = _out_2
    pass_ = ml.ml_set_cow(pass_, checkCoeffs(ml.ml_getfield(N, 'coeffs'), U, S, V), 12)
    return pass_

def checkCoeffs(A: Any = _UNSET, cellU: Any = _UNSET, S: Any = _UNSET, cellV: Any = _UNSET) -> Any:
    bol = ml.ml_empty()
    err = ml.ml_empty()
    store = ml.ml_empty()
    for jj in ml.ml_iter(ml.ml_colon(1, ml.size(cellU, 1))):
        for kk in ml.ml_iter(ml.ml_colon(1, ml.size(cellV, 1))):
            a = ml.ml_mtimes(ml.ml_mtimes(ml.ml_cell_get(cellU, jj, 1), ml.ml_get(S, 1, 1)), ml.ml_transpose(ml.ml_cell_get(cellV, kk, 1)))
            for r in ml.ml_iter(ml.ml_colon(2, ml.size(cellU, 2))):
                a = ml.ml_add(a, ml.ml_mtimes(ml.ml_mtimes(ml.ml_cell_get(cellU, jj, r), ml.ml_get(S, r, r)), ml.ml_transpose(ml.ml_cell_get(cellV, kk, r))))
            store = ml.ml_cell_set(store, a, jj, kk)
            err = ml.ml_set_cow(err, ml.norm(ml.ml_sub(a, ml.ml_cell_get(A, jj, kk))), jj, kk)
    if ml.ml_bool(ml.ml_lt(ml.norm(err), 1e-8)):
        bol = 1
    else:
        bol = err
    return bol
