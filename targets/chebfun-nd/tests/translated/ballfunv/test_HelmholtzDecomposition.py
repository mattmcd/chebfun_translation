"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfunv/test_HelmholtzDecomposition.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_HelmholtzDecomposition(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e6, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        vx = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(x, y))), '@(x,y,z)cos(x.*y)'))
        vy = ballfun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(x, z))), '@(x,y,z)sin(x.*z)'))
        vz = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(y, z))), '@(x,y,z)cos(y.*z)'))
        v = ballfunv(vx, vy, vz)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'HelmholtzDecomposition', v)
        f = _out_0
        Ppsi = _out_1
        Tpsi = _out_2
        w = ml.ml_add(ml.ml_dispatch('grad', f), ballfunv.PT2ballfunv(Ppsi, Tpsi))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, w)), tol), 1)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(y, z))), '@(x,y,z)cos(y.*z)'))
        P = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(x, y))), '@(x,y,z)cos(x.*y)'))
        T = ballfun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(x, z))), '@(x,y,z)sin(x.*z)'))
        v = ml.ml_add(ml.ml_dispatch('grad', f), ballfunv.PT2ballfunv(P, T))
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'HelmholtzDecomposition', v)
        f = _out_0
        Ppsi = _out_1
        Tpsi = _out_2
        w = ml.ml_add(ml.ml_dispatch('grad', f), ballfunv.PT2ballfunv(Ppsi, Tpsi))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, w)), tol), 2)
        vx = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(x, y))), '@(x,y,z)cos(x.*y)'))
        vy = ballfun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(x, z))), '@(x,y,z)sin(x.*z)'))
        vz = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(y, z))), '@(x,y,z)cos(y.*z)'))
        v = ballfunv(vx, vy, vz)
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'HelmholtzDecomposition', v)
        f = _out_0
        Ppsi = _out_1
        Tpsi = _out_2
        phi = _out_3
        w = ml.ml_add(ml.ml_add(ml.ml_dispatch('grad', f), ml.ml_dispatch('curl', ballfunv.PT2ballfunv(Ppsi, Tpsi))), ml.ml_dispatch('grad', phi))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, w)), tol), 3)
        f = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(y, z))), '@(x,y,z)cos(y.*z)'))
        P = ballfun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(x, y))), '@(x,y,z)cos(x.*y)'))
        T = ballfun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(x, z))), '@(x,y,z)sin(x.*z)'))
        v = ml.ml_add(ml.ml_dispatch('grad', f), ballfunv.PT2ballfunv(P, T))
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'HelmholtzDecomposition', v)
        f = _out_0
        Ppsi = _out_1
        Tpsi = _out_2
        phi = _out_3
        w = ml.ml_add(ml.ml_add(ml.ml_dispatch('grad', f), ml.ml_dispatch('curl', ballfunv.PT2ballfunv(Ppsi, Tpsi))), ml.ml_dispatch('grad', phi))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, w)), tol), 4)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
