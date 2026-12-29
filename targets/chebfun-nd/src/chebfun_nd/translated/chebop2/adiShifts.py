"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/adiShifts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def adiShifts(a: Any = _UNSET, b: Any = _UNSET, c: Any = _UNSET, d: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        q = ml.ml_empty()
        gam = ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_sub(c, a), ml.ml_sub(d, b)), ml.ml_sub(c, b)), ml.ml_sub(d, a))
        alp = ml.ml_add(ml.ml_add(ml.ml_neg(1), ml.ml_mtimes(2, gam)), ml.ml_mtimes(2, ml.sqrt(ml.ml_sub(ml.ml_mpower(gam, 2), gam))))
        A = ml.det(ml.ml_vertcat(ml.ml_horzcat(ml.ml_mtimes(ml.ml_neg(a), alp), a, 1), ml.ml_horzcat(ml.ml_neg(b), b, 1), ml.ml_horzcat(c, c, 1)))
        B = ml.det(ml.ml_vertcat(ml.ml_horzcat(ml.ml_mtimes(ml.ml_neg(a), alp), ml.ml_neg(alp), a), ml.ml_horzcat(ml.ml_neg(b), ml.ml_neg(1), b), ml.ml_horzcat(c, 1, c)))
        C = ml.det(ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(alp), a, 1), ml.ml_horzcat(ml.ml_neg(1), b, 1), ml.ml_horzcat(1, c, 1)))
        D = ml.det(ml.ml_vertcat(ml.ml_horzcat(ml.ml_mtimes(ml.ml_neg(a), alp), ml.ml_neg(alp), 1), ml.ml_horzcat(ml.ml_neg(b), ml.ml_neg(1), 1), ml.ml_horzcat(c, 1, 1)))
        T = (lambda A=A, B=B, C=C, D=D: ml.ml_anon((lambda z: ml.ml_rdivide(ml.ml_add(ml.ml_mtimes(A, z), B), ml.ml_add(ml.ml_mtimes(C, z), D))), '@(z)(A*z+B)./(C*z+D)'))()
        J = ml.ceil(ml.ml_mrdivide(ml.ml_mtimes(ml.log(ml.ml_mtimes(16, gam)), ml.log(ml.ml_mrdivide(4, tol))), ml.ml_mpower(ml.pi, 2)))
        if ml.ml_bool(ml.ml_gt(alp, 1e7)):
            K = ml.ml_add(ml.ml_add(ml.ml_mtimes(2, ml.log(2)), ml.log(alp)), ml.ml_mrdivide(ml.ml_mrdivide(ml.ml_add(ml.ml_add(ml.ml_neg(1), ml.ml_mtimes(2, ml.log(2))), ml.log(alp)), ml.ml_mpower(alp, 2)), 4))
            m1 = ml.ml_mrdivide(1, ml.ml_mpower(alp, 2))
            u = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_colon(ml.ml_mrdivide(1, 2), ml.ml_sub(J, ml.ml_mrdivide(1, 2))), K), J)
            dn = ml.ml_add(ml.sech(u), ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(0.25, m1), ml.ml_add(ml.ml_times(ml.sinh(u), ml.cosh(u)), u)), ml.tanh(u)), ml.sech(u)))
        else:
            K = ml.ellipke(ml.ml_sub(1, ml.ml_mrdivide(1, ml.ml_mpower(alp, 2))))
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ellipj, ml.ml_mrdivide(ml.ml_mtimes(ml.ml_colon(ml.ml_mrdivide(1, 2), ml.ml_sub(J, ml.ml_mrdivide(1, 2))), K), J), ml.ml_sub(1, ml.ml_mrdivide(1, ml.ml_mpower(alp, 2))))
            dn = _out_2
        p = ml.ml_get(T, ml.ml_mtimes(ml.ml_neg(alp), dn))
        q = ml.ml_get(T, ml.ml_mtimes(alp, dn))
        return ml.ml_return_n(_nargout, p, q)
