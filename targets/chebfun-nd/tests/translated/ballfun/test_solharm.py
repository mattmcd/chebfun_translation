"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_solharm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_solharm(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e6, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        n = 10
        Max_difference = 0
        Max_norm = 0
        Max_laplacian = 0
        for l in ml.ml_iter(ml.ml_colon(0, n)):
            for m in ml.ml_iter(ml.ml_colon(ml.ml_neg(l), l)):
                Yml = ballfun.solharm(l, m)
                Y = ml.ml_mrdivide(ml.ml_get(Yml, 1, ml.ML_COLON, ml.ML_COLON, 'spherical'), ml.sqrt(ml.ml_add(ml.ml_mtimes(2, l), 3)))
                Z = spherefun.sphharm(l, m)
                Max_difference = ml.max(ml.norm(ml.ml_sub(Y, Z)), Max_difference)
                Max_norm = ml.max(ml.abs(ml.ml_sub(ml.norm(Yml), 1)), Max_norm)
                Max_laplacian = ml.max(ml.norm(ml.ml_dispatch('laplacian', Yml)), Max_laplacian)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(Max_difference, tol), 1)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(Max_norm, tol), 2)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(Max_laplacian, tol), 3)
        m = 0
        l = 0
        Normalization = ml.sqrt(ml.ml_add(ml.ml_mtimes(2, l), 3))
        Exact = ballfun((lambda Normalization=Normalization: ml.ml_anon((lambda r, lam, th: ml.ml_mtimes(ml.ml_mtimes(0.5, ml.sqrt(ml.ml_mrdivide(1, ml.pi))), Normalization)), '@(r,lam,th)0.5*sqrt(1/pi)*Normalization'))(), 'spherical')
        f = ballfun.solharm(l, m, 'complex')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Exact, f)), tol), 4)
        m = ml.ml_neg(1)
        l = 1
        Normalization = ml.sqrt(ml.ml_add(ml.ml_mtimes(2, l), 3))
        Exact = ballfun((lambda Normalization=Normalization, l=l, m=m: ml.ml_anon((lambda r, lam, th: ml.ml_mtimes(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(0.5, ml.sqrt(ml.ml_mrdivide(3, ml.ml_mtimes(2, ml.pi)))), ml.ml_power(r, l)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, m), lam))), ml.sin(th)), Normalization)), '@(r,lam,th)0.5*sqrt(3/(2*pi))*r.^l.*exp(1i*m*lam).*sin(th)*Normalization'))(), 'spherical')
        f = ballfun.solharm(l, m, 'complex')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Exact, f)), tol), 5)
        m = 0
        l = 1
        Normalization = ml.sqrt(ml.ml_add(ml.ml_mtimes(2, l), 3))
        Exact = ballfun((lambda Normalization=Normalization, l=l, m=m: ml.ml_anon((lambda r, lam, th: ml.ml_mtimes(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(0.5, ml.sqrt(ml.ml_mrdivide(3, ml.pi))), ml.ml_power(r, l)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, m), lam))), ml.cos(th)), Normalization)), '@(r,lam,th)0.5*sqrt(3/pi)*r.^l.*exp(1i*m*lam).*cos(th)*Normalization'))(), 'spherical')
        f = ballfun.solharm(l, m, 'complex')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Exact, f)), tol), 6)
        m = 1
        l = 1
        Normalization = ml.sqrt(ml.ml_add(ml.ml_mtimes(2, l), 3))
        Exact = ballfun((lambda Normalization=Normalization, l=l, m=m: ml.ml_anon((lambda r, lam, th: ml.ml_mtimes(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(0.5), ml.sqrt(ml.ml_mrdivide(3, ml.ml_mtimes(2, ml.pi)))), ml.ml_power(r, l)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, m), lam))), ml.sin(th)), Normalization)), '@(r,lam,th)-0.5*sqrt(3/(2*pi))*r.^l.*exp(1i*m*lam).*sin(th)*Normalization'))(), 'spherical')
        f = ballfun.solharm(l, m, 'complex')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Exact, f)), tol), 7)
        m = ml.ml_neg(2)
        l = 2
        Normalization = ml.sqrt(ml.ml_add(ml.ml_mtimes(2, l), 3))
        Exact = ballfun((lambda Normalization=Normalization, l=l, m=m: ml.ml_anon((lambda r, lam, th: ml.ml_mtimes(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(0.25, ml.sqrt(ml.ml_mrdivide(15, ml.ml_mtimes(2, ml.pi)))), ml.ml_power(r, l)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, m), lam))), ml.ml_power(ml.sin(th), 2)), Normalization)), '@(r,lam,th)0.25*sqrt(15/(2*pi))*r.^l.*exp(1i*m*lam).*sin(th).^2*Normalization'))(), 'spherical')
        f = ballfun.solharm(l, m, 'complex')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Exact, f)), tol), 8)
        m = ml.ml_neg(1)
        l = 2
        Normalization = ml.sqrt(ml.ml_add(ml.ml_mtimes(2, l), 3))
        Exact = ballfun((lambda Normalization=Normalization, l=l, m=m: ml.ml_anon((lambda r, lam, th: ml.ml_mtimes(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(0.5, ml.sqrt(ml.ml_mrdivide(15, ml.ml_mtimes(2, ml.pi)))), ml.ml_power(r, l)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, m), lam))), ml.sin(th)), ml.cos(th)), Normalization)), '@(r,lam,th)0.5*sqrt(15/(2*pi))*r.^l.*exp(1i*m*lam).*sin(th).*cos(th)*Normalization'))(), 'spherical')
        f = ballfun.solharm(l, m, 'complex')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Exact, f)), tol), 9)
        m = 0
        l = 2
        Normalization = ml.sqrt(ml.ml_add(ml.ml_mtimes(2, l), 3))
        Exact = ballfun((lambda Normalization=Normalization, l=l, m=m: ml.ml_anon((lambda r, lam, th: ml.ml_mtimes(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(0.25, ml.sqrt(ml.ml_mrdivide(5, ml.pi))), ml.ml_power(r, l)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, m), lam))), ml.ml_sub(ml.ml_mtimes(3, ml.ml_power(ml.cos(th), 2)), 1)), Normalization)), '@(r,lam,th)0.25*sqrt(5/pi)*r.^l.*exp(1i*m*lam).*(3*cos(th).^2-1)*Normalization'))(), 'spherical')
        f = ballfun.solharm(l, m, 'complex')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Exact, f)), tol), 10)
        m = 1
        l = 2
        Normalization = ml.sqrt(ml.ml_add(ml.ml_mtimes(2, l), 3))
        Exact = ballfun((lambda Normalization=Normalization, l=l, m=m: ml.ml_anon((lambda r, lam, th: ml.ml_mtimes(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(0.5), ml.sqrt(ml.ml_mrdivide(15, ml.ml_mtimes(2, ml.pi)))), ml.ml_power(r, l)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, m), lam))), ml.sin(th)), ml.cos(th)), Normalization)), '@(r,lam,th)-0.5*sqrt(15/(2*pi))*r.^l.*exp(1i*m*lam).*sin(th).*cos(th)*Normalization'))(), 'spherical')
        f = ballfun.solharm(l, m, 'complex')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Exact, f)), tol), 11)
        m = 2
        l = 2
        Normalization = ml.sqrt(ml.ml_add(ml.ml_mtimes(2, l), 3))
        Exact = ballfun((lambda Normalization=Normalization, l=l, m=m: ml.ml_anon((lambda r, lam, th: ml.ml_mtimes(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(0.25, ml.sqrt(ml.ml_mrdivide(15, ml.ml_mtimes(2, ml.pi)))), ml.ml_power(r, l)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, m), lam))), ml.ml_power(ml.sin(th), 2)), Normalization)), '@(r,lam,th)0.25*sqrt(15/(2*pi))*r.^l.*exp(1i*m*lam).*sin(th).^2*Normalization'))(), 'spherical')
        f = ballfun.solharm(l, m, 'complex')
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(Exact, f)), tol), 12)
        f = ballfun.solharm(3, 2)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f), 1)), tol), 13)
        f = ballfun.solharm(5, 0)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f), 1)), tol), 14)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
