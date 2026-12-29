"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/prztrig.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def prztrig(zj: Any = _UNSET, fj: Any = _UNSET, wj: Any = _UNSET, form: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        pol = ml.ml_empty()
        res = ml.ml_empty()
        zer = ml.ml_empty()
        B = ml.ml_empty()
        Ep = ml.ml_empty()
        Ez = ml.ml_empty()
        m = ml.length(wj)
        if ml.ml_bool(ml.strcmp(form, 'even')):
            d = ml.ml_ne(zj, ml.pi)
            zjp = ml.tan(ml.ml_mrdivide(ml.ml_get(zj, d), 2))
            wjp = ml.ml_times(ml.ml_get(wj, d), ml.ml_add(1, ml.ml_power(zjp, 2)))
            if ml.ml_bool(ml.ml_gt(ml.abs(zjp), 1e5)):
                ml.warning('The transformation for finding the poles and zeros may be ill-conditioned.')
            B = ml.eye(ml.ml_add(m, 1))
            B = ml.ml_set_cow(B, 0, 1, 1)
            cd = ml.sum(ml.ml_times(zjp, ml.ml_get(wj, d)))
            if ml.ml_bool(ml.all(d)):
                Ep = ml.ml_vertcat(ml.ml_horzcat(cd, ml.ml_transpose(wjp)), ml.ml_horzcat(ml.ones(m, 1), ml.diag(zjp)))
            else:
                Ep = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(ml.ml_get(wj, ml.ml_not(d))), cd, ml.ml_transpose(wjp)), ml.ml_horzcat(1, ml.zeros(1, m)), ml.ml_horzcat(ml.zeros(ml.ml_sub(m, 1), 1), ml.ones(ml.ml_sub(m, 1), 1), ml.diag(zjp)))
                Ep = ml.ml_set_cow(Ep, 0, 2, 2)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, Ep, B)
            vpolp = _out_0
            polp = _out_1
            polp = ml.diag(polp)
            polp = ml.ml_get(polp, ml.ml_not(ml.isinf(polp)))
            pol = ml.ml_mtimes(2, ml.atan(polp))
            cn = ml.sum(ml.ml_times(ml.ml_times(ml.ml_get(fj, d), zjp), ml.ml_get(wj, d)))
            if ml.ml_bool(ml.all(d)):
                Ez = ml.ml_vertcat(ml.ml_horzcat(cn, ml.ml_times(ml.ml_transpose(ml.ml_get(fj, d)), ml.ml_transpose(wjp))), ml.ml_horzcat(ml.ones(m, 1), ml.diag(zjp)))
            else:
                Ez = ml.ml_vertcat(ml.ml_horzcat(ml.ml_mtimes(ml.ml_neg(ml.ml_get(fj, ml.ml_not(d))), ml.ml_get(wj, ml.ml_not(d))), cn, ml.ml_times(ml.ml_transpose(ml.ml_get(fj, d)), ml.ml_transpose(wjp))), ml.ml_horzcat(1, ml.zeros(1, m)), ml.ml_horzcat(ml.zeros(ml.ml_sub(m, 1), 1), ml.ones(ml.ml_sub(m, 1), 1), ml.diag(zjp)))
                Ez = ml.ml_set_cow(Ez, 0, 2, 2)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, Ez, B)
            vzerp = _out_0
            zerp = _out_1
            zerp = ml.diag(zerp)
            zerp = ml.ml_get(zerp, ml.ml_not(ml.isinf(zerp)))
            zer = ml.ml_mtimes(2, ml.atan(zerp))
            zer = ml.ml_set_cow(zer, ml.ml_mtimes(1j, ml.Inf), ml.ml_lt(ml.abs(ml.ml_sub(zerp, 1j)), 1e-10))
            zer = ml.ml_set_cow(zer, ml.ml_mtimes(ml.ml_neg(1j), ml.Inf), ml.ml_lt(ml.abs(ml.ml_add(zerp, 1j)), 1e-10))
            pol = ml.ml_set_cow(pol, ml.ml_mtimes(1j, ml.Inf), ml.ml_lt(ml.abs(ml.ml_sub(polp, 1j)), 1e-10))
            pol = ml.ml_set_cow(pol, ml.ml_mtimes(ml.ml_neg(1j), ml.Inf), ml.ml_lt(ml.abs(ml.ml_add(polp, 1j)), 1e-10))
        else:
            zjp = ml.exp(ml.ml_mtimes(1j, zj))
            wjp = ml.ml_times(wj, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(1j, zj), 2)))
            B = ml.eye(ml.ml_add(m, 1))
            B = ml.ml_set_cow(B, 0, 1, 1)
            Ep = ml.ml_vertcat(ml.ml_horzcat(0, ml.ml_transpose(wjp)), ml.ml_horzcat(ml.ones(m, 1), ml.diag(zjp)))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, Ep, B)
            vpolp = _out_0
            polp = _out_1
            polp = ml.diag(polp)
            polp = ml.ml_get(polp, ml.ml_not(ml.isinf(polp)))
            pol = ml.ml_mtimes(ml.ml_neg(1j), ml.log(polp))
            Ez = ml.ml_vertcat(ml.ml_horzcat(0, ml.ml_times(ml.ml_transpose(fj), ml.ml_transpose(wjp))), ml.ml_horzcat(ml.ones(m, 1), ml.diag(zjp)))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, Ez, B)
            vzerp = _out_0
            zerp = _out_1
            zerp = ml.diag(zerp)
            zerp = ml.ml_get(zerp, ml.ml_not(ml.isinf(zerp)))
            zer = ml.ml_mtimes(ml.ml_neg(1j), ml.log(zerp))
            zer = ml.ml_set_cow(zer, ml.ml_mtimes(1j, ml.Inf), ml.ml_lt(ml.abs(zerp), 1e-10))
            zer = ml.ml_set_cow(zer, ml.ml_mtimes(ml.ml_neg(1j), ml.Inf), ml.ml_gt(ml.abs(zerp), 1e10))
            pol = ml.ml_set_cow(pol, ml.ml_mtimes(1j, ml.Inf), ml.ml_lt(ml.abs(polp), 1e-10))
            pol = ml.ml_set_cow(pol, ml.ml_mtimes(ml.ml_neg(1j), ml.Inf), ml.ml_gt(ml.abs(polp), 1e10))
        zerPInf = ml.find(ml.ml_eq(zer, ml.ml_mtimes(1j, ml.Inf)))
        polPInf = ml.find(ml.ml_eq(pol, ml.ml_mtimes(1j, ml.Inf)))
        numPInf = ml.min(ml.length(zerPInf), ml.length(polPInf))
        zer = ml.ml_set_cow(zer, ml.ml_empty(), ml.ml_get(zerPInf, ml.ml_colon(1, numPInf)))
        pol = ml.ml_set_cow(pol, ml.ml_empty(), ml.ml_get(polPInf, ml.ml_colon(1, numPInf)))
        zerMInf = ml.find(ml.ml_eq(zer, ml.ml_mtimes(ml.ml_neg(1j), ml.Inf)))
        polMInf = ml.find(ml.ml_eq(pol, ml.ml_mtimes(ml.ml_neg(1j), ml.Inf)))
        numMInf = ml.min(ml.length(zerMInf), ml.length(polMInf))
        zer = ml.ml_set_cow(zer, ml.ml_empty(), ml.ml_get(zerMInf, ml.ml_colon(1, numMInf)))
        pol = ml.ml_set_cow(pol, ml.ml_empty(), ml.ml_get(polMInf, ml.ml_colon(1, numMInf)))
        pol = ml.ml_sub(pol, ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.floor(ml.real(ml.ml_mrdivide(pol, ml.ml_mtimes(2, ml.pi))))))
        zer = ml.ml_sub(zer, ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.floor(ml.real(ml.ml_mrdivide(zer, ml.ml_mtimes(2, ml.pi))))))
        if ml.ml_bool(ml.ml_not(ml.isempty(pol))):
            if ml.ml_bool(ml.strcmp(form, 'even')):
                N = (lambda fj=fj, wj=wj, zj=zj: (lambda t: ml.ml_mtimes(ml.cot(ml.ml_mrdivide(ml.bsxfun(ml.ml_sub, t, ml.ml_transpose(zj)), 2)), ml.ml_times(fj, wj))))()
                D = (lambda wj=wj, zj=zj: (lambda t: ml.ml_mtimes(ml.cot(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, P), ml.bsxfun(ml.ml_sub, t, ml.ml_transpose(zj))), 2)), wj)))()
                Ddiff = (lambda wj=wj, zj=zj: (lambda t: ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(1), 2), ml.ml_power(ml.csc(ml.ml_mrdivide(ml.bsxfun(ml.ml_sub, t, ml.ml_transpose(zj)), 2)), 2)), wj)))()
            elif ml.ml_bool(ml.strcmp(form, 'odd')):
                N = (lambda fj=fj, wj=wj, zj=zj: (lambda t: ml.ml_mtimes(ml.csc(ml.ml_mrdivide(ml.bsxfun(ml.ml_sub, t, ml.ml_transpose(zj)), 2)), ml.ml_times(fj, wj))))()
                D = (lambda wj=wj, zj=zj: (lambda t: ml.ml_mtimes(ml.csc(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, P), ml.bsxfun(ml.ml_sub, t, ml.ml_transpose(zj))), 2)), wj)))()
                Ddiff = (lambda wj=wj, zj=zj: (lambda t: ml.ml_mtimes(ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(1), 2), ml.csc(ml.ml_mrdivide(ml.bsxfun(ml.ml_sub, t, ml.ml_transpose(zj)), 2))), ml.cot(ml.ml_mrdivide(ml.bsxfun(ml.ml_sub, t, ml.ml_transpose(zj)), 2))), wj)))()
            res = ml.ml_rdivide(ml.ml_get(N, pol), ml.ml_get(Ddiff, pol))
        else:
            res = ml.ml_empty()
        return ml.ml_return_n(_nargout, pol, res, zer)
