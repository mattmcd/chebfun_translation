"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_coeffs3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_coeffs3() -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        pass_ = ml.ml_empty()
        exact = ml.ml_empty()
        f = ballfun(ml.ml_anon((lambda r, lam, th: 1), '@(r,lam,th)1'))
        F = ml.ml_dispatch('coeffs3', f, 3, 4, 5)
        exact = ml.zeros(3, 4, 5)
        exact = ml.ml_set_cow(exact, 1, 1, 3, 3)
        pass_ = ml.ml_set_cow(pass_, ml.isequal(F, exact), 1)
        exact = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_add(ml.ml_mtimes(ml.ml_neg(2), ml.ml_add(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_mtimes(2, ml.ml_power(r, 2)), ml.ml_power(ml.cos(lam), 2)), ml.cos(ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.cos(lam), 2)), ml.ml_power(ml.sin(th), 2)))), ml.ml_power(ml.sin(th), 2)), ml.sin(ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.cos(lam), 2)), ml.ml_power(ml.sin(th), 2))))), ml.ml_mtimes(4, ml.cos(ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.sin(th), 2)), ml.ml_power(ml.cos(lam), 2)))))), '@(r,lam,th)-2*(2*r.^2.*cos(lam).^2.*cos(r.^2.*cos(lam).^2.*sin(th).^2).*sin(th).^2+sin(r.^2.*cos(lam).^2.*sin(th).^2))+4*cos(r.^2.*sin(th).^2.*cos(lam).^2)'), 'spherical')
        F = ml.ml_dispatch('coeffs3', exact, 50, 51, 52)
        f = ballfun(F, 'coeffs')
        pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.isequal(f, exact)) and ml.ml_bool(ml.isequal(ml.size(F), ml.ml_horzcat(50, 51, 52)))), 2)
        exact = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_add(ml.ml_mtimes(ml.ml_neg(2), ml.ml_add(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_mtimes(2, ml.ml_power(r, 2)), ml.ml_power(ml.cos(lam), 2)), ml.cos(ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.cos(lam), 2)), ml.ml_power(ml.sin(th), 2)))), ml.ml_power(ml.sin(th), 2)), ml.sin(ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.cos(lam), 2)), ml.ml_power(ml.sin(th), 2))))), ml.ml_mtimes(4, ml.cos(ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.sin(th), 2)), ml.ml_power(ml.cos(lam), 2)))))), '@(r,lam,th)-2*(2*r.^2.*cos(lam).^2.*cos(r.^2.*cos(lam).^2.*sin(th).^2).*sin(th).^2+sin(r.^2.*cos(lam).^2.*sin(th).^2))+4*cos(r.^2.*sin(th).^2.*cos(lam).^2)'), 'spherical')
        F = ml.ml_dispatch('coeffs3', exact)
        f = ballfun(F, 'coeffs')
        pass_ = ml.ml_set_cow(pass_, ml.isequal(f, exact), 3)
        exact = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_add(ml.ml_mtimes(ml.ml_neg(2), ml.ml_add(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_mtimes(2, ml.ml_power(r, 2)), ml.ml_power(ml.cos(lam), 2)), ml.cos(ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.cos(lam), 2)), ml.ml_power(ml.sin(th), 2)))), ml.ml_power(ml.sin(th), 2)), ml.sin(ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.cos(lam), 2)), ml.ml_power(ml.sin(th), 2))))), ml.ml_mtimes(4, ml.cos(ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.sin(th), 2)), ml.ml_power(ml.cos(lam), 2)))))), '@(r,lam,th)-2*(2*r.^2.*cos(lam).^2.*cos(r.^2.*cos(lam).^2.*sin(th).^2).*sin(th).^2+sin(r.^2.*cos(lam).^2.*sin(th).^2))+4*cos(r.^2.*sin(th).^2.*cos(lam).^2)'), 'spherical')
        F = ml.ml_dispatch('coeffs3', exact, 50)
        f = ballfun(F, 'coeffs')
        pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.isequal(f, exact)) and ml.ml_bool(ml.isequal(ml.size(F), ml.ml_horzcat(50, 50, 50)))), 4)
        exact = ballfun(ml.ml_anon((lambda r, lam, th: ml.ml_add(ml.ml_mtimes(ml.ml_neg(2), ml.ml_add(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_mtimes(2, ml.ml_power(r, 2)), ml.ml_power(ml.cos(lam), 2)), ml.cos(ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.cos(lam), 2)), ml.ml_power(ml.sin(th), 2)))), ml.ml_power(ml.sin(th), 2)), ml.sin(ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.cos(lam), 2)), ml.ml_power(ml.sin(th), 2))))), ml.ml_mtimes(4, ml.cos(ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.ml_power(ml.sin(th), 2)), ml.ml_power(ml.cos(lam), 2)))))), '@(r,lam,th)-2*(2*r.^2.*cos(lam).^2.*cos(r.^2.*cos(lam).^2.*sin(th).^2).*sin(th).^2+sin(r.^2.*cos(lam).^2.*sin(th).^2))+4*cos(r.^2.*sin(th).^2.*cos(lam).^2)'), 'spherical')
        F = ml.ml_dispatch('coeffs3', exact, 50, 51)
        f = ballfun(F, 'coeffs')
        pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.isequal(f, exact)) and ml.ml_bool(ml.isequal(ml.size(F), ml.ml_horzcat(50, 51, 51)))), 5)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
