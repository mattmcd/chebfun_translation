"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/aaa.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def aaa(F: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        r = ml.ml_empty()
        pol = ml.ml_empty()
        res = ml.ml_empty()
        zer = ml.ml_empty()
        zj = ml.ml_empty()
        fj = ml.ml_empty()
        wj = ml.ml_empty()
        errvec = ml.ml_empty()
        wt = ml.ml_empty()
        A = ml.ml_empty()
        J = ml.ml_empty()
        R = ml.ml_empty()
        a = ml.ml_empty()
        r_output = ml.ml_empty()
        _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7, _out_8, _out_9, _out_10, _out_11, _out_12, _out_13, _out_14, _out_15 = ml.ml_call_nargout(16, parseInputs, F, *(varargin[0] if varargin else ()))
        F = _out_0
        Z = _out_1
        M = _out_2
        dom = _out_3
        tol = _out_4
        mmax = _out_5
        cleanup_flag = _out_6
        cleanup_tol = _out_7
        needZ = _out_8
        mmax_flag = _out_9
        nlawson = _out_10
        dampratio = _out_11
        degree_flag = _out_12
        degree = _out_13
        sign_flag = _out_14
        deriv_deg = _out_15
        if ml.ml_bool(needZ):
            _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7 = ml.ml_call_nargout(8, aaa_autoZ, F, dom, tol, mmax, cleanup_flag, cleanup_tol, mmax_flag, nlawson, dampratio, degree_flag, degree, sign_flag)
            r = _out_0
            pol = _out_1
            res = _out_2
            zer = _out_3
            zj = _out_4
            fj = _out_5
            wj = _out_6
            errvec = _out_7
            return ml.ml_return_n(_nargout, r, pol, res, zer, zj, fj, wj, errvec, wt)
        toKeep = ml.ml_and(ml.ml_not(ml.isinf(F)), ml.ml_not(ml.isnan(F)))
        F = ml.ml_get(F, toKeep)
        Z = ml.ml_get(Z, toKeep)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.unique, Z, 'stable')
        Z = _out_0
        uni = _out_1
        F = ml.ml_get(F, uni)
        M = ml.length(Z)
        abstol = ml.ml_mtimes(tol, ml.norm(F, ml.inf))
        J = ml.ml_ctranspose(ml.ml_colon(1, M))
        zj = ml.ml_empty()
        fj = ml.ml_empty()
        C = ml.ml_empty()
        A = ml.ml_empty()
        errvec = ml.ml_empty()
        R = ml.ml_mtimes(ml.mean(F), ml.ones(ml.size(J)))
        doscale = 0
        for m in ml.ml_iter(ml.ml_colon(1, mmax)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.ml_sub(ml.ml_get(F, J), ml.ml_get(R, J))))
            jj = _out_1
            zj = ml.ml_vertcat(zj, ml.ml_get(Z, ml.ml_get(J, jj)))
            fj = ml.ml_vertcat(fj, ml.ml_get(F, ml.ml_get(J, jj)))
            C = ml.ml_horzcat(C, ml.ml_rdivide(1, ml.ml_sub(Z, ml.ml_get(Z, ml.ml_get(J, jj)))))
            J = ml.ml_set_cow(J, ml.ml_empty(), jj)
            A = ml.ml_horzcat(A, ml.ml_times(ml.ml_sub(F, ml.ml_get(fj, ml.ml_end(fj, 0, 1))), ml.ml_get(C, ml.ML_COLON, ml.ml_end(C, 1, 2))))
            if ml.ml_bool(ml.ml_ge(ml.length(J), m)):
                if ml.ml_bool(ml.ml_eq(doscale, 0)):
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ml.ml_get(A, J, ml.ML_COLON), 0)
                    S = _out_1
                    V = _out_2
                    s = ml.diag(S)
                    if ml.ml_bool(ml.ml_gt(ml.ml_mrdivide(ml.ml_get(s, 1), ml.ml_get(s, ml.ml_end(s, 0, 1))), ml.ml_mrdivide(1, ml.ml_mtimes(3, ml.eps)))):
                        doscale = 1
                    else:
                        if ml.ml_bool(ml.ml_eq(sign_flag, 0)):
                            mm = ml.find(ml.ml_eq(s, ml.min(s)))
                            nm = ml.length(mm)
                            wj = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(V, ml.ML_COLON, mm), ml.ones(nm, 1)), ml.sqrt(nm))
                        else:
                            wj = ml.ml_get(V, ml.ML_COLON, ml.ml_end(V, 1, 2))
                            if ml.ml_bool(ml.ml_gt(ml.min(s), 0)):
                                wj = ml.ml_mtimes(V, ml.ml_rdivide(1, ml.ml_power(s, 2)))
                                wj = ml.ml_mrdivide(wj, ml.norm(wj))
                if ml.ml_bool(ml.ml_eq(doscale, 1)):
                    colvecA = ml.ml_ctranspose(ml.vecnorm(ml.ml_get(A, J, ml.ML_COLON)))
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ml.ml_rdivide(ml.ml_get(A, J, ml.ML_COLON), ml.ml_transpose(colvecA)), 0)
                    S = _out_1
                    V = _out_2
                    s = ml.diag(S)
                    if ml.ml_bool(ml.ml_eq(sign_flag, 0)):
                        mm = ml.find(ml.ml_eq(s, ml.min(s)))
                        nm = ml.length(mm)
                        wj = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(V, ml.ML_COLON, mm), ml.ones(nm, 1)), ml.sqrt(nm))
                    else:
                        wj = ml.ml_get(V, ml.ML_COLON, ml.ml_end(V, 1, 2))
                        if ml.ml_bool(ml.ml_gt(ml.min(s), 0)):
                            wj = ml.ml_mtimes(V, ml.ml_rdivide(1, ml.ml_power(s, 2)))
                            wj = ml.ml_mrdivide(wj, ml.norm(wj))
                    wj = ml.ml_rdivide(wj, colvecA)
                    wj = ml.ml_mrdivide(wj, ml.norm(wj))
            elif ml.ml_bool(ml.ml_ge(ml.length(J), 1)):
                V = ml.null(ml.ml_get(A, J, ml.ML_COLON))
                nm = ml.size(V, 2)
                wj = ml.ml_mrdivide(ml.ml_mtimes(V, ml.ones(nm, 1)), ml.sqrt(nm))
            else:
                wj = ml.ml_mrdivide(ml.ones(m, 1), ml.sqrt(m))
            i0 = ml.find(ml.ml_ne(wj, 0))
            N = ml.ml_mtimes(ml.ml_get(C, ml.ML_COLON, i0), ml.ml_times(ml.ml_get(wj, i0), ml.ml_get(fj, i0)))
            D = ml.ml_mtimes(ml.ml_get(C, ml.ML_COLON, i0), ml.ml_get(wj, i0))
            R = ml.ml_rdivide(N, D)
            Dinf = ml.isinf(D)
            R = ml.ml_set_cow(R, ml.ml_get(F, Dinf), Dinf)
            maxerr = ml.norm(ml.ml_sub(F, R), ml.inf)
            errvec = ml.ml_vertcat(errvec, maxerr)
            if ml.ml_bool(ml.ml_le(maxerr, abstol)):
                break
        maxerrAAA = maxerr
        wj0 = wj
        fj0 = fj
        wt = ml.ml_nan(M, 1)
        wt_new = ml.ones(M, 1)
        if ml.ml_bool(ml.ml_gt(nlawson, 0)):
            maxerrold = maxerrAAA
            maxerr = maxerrold
            nj = ml.length(zj)
            A = ml.ml_empty()
            for j in ml.ml_iter(ml.ml_colon(1, nj)):
                A = ml.ml_horzcat(A, ml.ml_rdivide(1, ml.ml_sub(Z, ml.ml_get(zj, j))), ml.ml_rdivide(F, ml.ml_sub(Z, ml.ml_get(zj, j))))
            for j in ml.ml_iter(ml.ml_colon(1, nj)):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.find, ml.ml_eq(Z, ml.ml_get(zj, j)))
                i = _out_0
                A = ml.ml_set_cow(A, 0, i, ml.ML_COLON)
                A = ml.ml_set_cow(A, 1, i, ml.ml_sub(ml.ml_mtimes(2, j), 1))
                A = ml.ml_set_cow(A, ml.ml_get(F, i), i, ml.ml_mtimes(2, j))
            stepno = 0
            while ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(nlawson, ml.inf)) and ml.ml_bool(ml.ml_lt(stepno, nlawson)))) or ml.ml_bool((ml.ml_bool(ml.ml_eq(nlawson, ml.inf)) and ml.ml_bool(ml.ml_lt(stepno, 20)))))) or ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(nlawson, ml.inf)) and ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(maxerr, maxerrold), 0.999)))) and ml.ml_bool(ml.ml_lt(stepno, 1000)))))):
                stepno = ml.ml_add(stepno, 1)
                wt = wt_new
                W = ml.spdiags(ml.sqrt(wt), 0, M, M)
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ml.ml_mtimes(W, A), 0)
                ss = _out_1
                V = _out_2
                ss = ml.diag(ss)
                c = ml.ml_get(V, ml.ML_COLON, ml.ml_end(V, 1, 2))
                if ml.ml_bool((ml.ml_bool(ml.ml_eq(sign_flag, 1)) and ml.ml_bool(ml.ml_gt(ml.min(ss), 0)))):
                    c = ml.ml_mtimes(V, ml.ml_rdivide(1, ml.ml_power(ss, 2)))
                    c = ml.ml_mrdivide(c, ml.norm(c))
                denom = ml.zeros(M, 1)
                num = ml.zeros(M, 1)
                for j in ml.ml_iter(ml.ml_colon(1, nj)):
                    denom = ml.ml_add(denom, ml.ml_rdivide(ml.ml_get(c, ml.ml_mtimes(2, j)), ml.ml_sub(Z, ml.ml_get(zj, j))))
                    num = ml.ml_sub(num, ml.ml_rdivide(ml.ml_get(c, ml.ml_sub(ml.ml_mtimes(2, j), 1)), ml.ml_sub(Z, ml.ml_get(zj, j))))
                R = ml.ml_rdivide(num, denom)
                for j in ml.ml_iter(ml.ml_colon(1, nj)):
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.find, ml.ml_eq(Z, ml.ml_get(zj, j)))
                    i = _out_0
                    R = ml.ml_set_cow(R, ml.ml_mrdivide(ml.ml_neg(ml.ml_get(c, ml.ml_sub(ml.ml_mtimes(2, j), 1))), ml.ml_get(c, ml.ml_mtimes(2, j))), i)
                err = ml.ml_sub(F, R)
                abserr = ml.abs(err)
                maxerrold = maxerr
                maxerr = ml.max(abserr)
                relerr = ml.ml_mrdivide(abserr, maxerr)
                wt_new = ml.ml_times(wt, ml.ml_add(ml.ml_sub(1, dampratio), ml.ml_mtimes(dampratio, relerr)))
                wt_new = ml.ml_mrdivide(wt_new, ml.norm(wt_new, ml.inf))
            wj = ml.ml_get(c, ml.ml_colon(2, ml.ml_end(c, 0, 1), 2))
            fj = ml.ml_rdivide(ml.ml_neg(ml.ml_get(c, ml.ml_colon(1, ml.ml_end(c, 0, 1), 2))), wj)
            if ml.ml_bool((ml.ml_bool(ml.ml_gt(maxerr, maxerrAAA)) and ml.ml_bool(ml.ml_eq(nlawson, ml.Inf)))):
                wj = wj0
                fj = fj0
        I = ml.find(ml.ml_eq(wj, 0))
        zj = ml.ml_set_cow(zj, ml.ml_empty(), I)
        wj = ml.ml_set_cow(wj, ml.ml_empty(), I)
        fj = ml.ml_set_cow(fj, ml.ml_empty(), I)
        r = (lambda fj=fj, wj=wj, zj=zj: (lambda zz: reval(zz, zj, fj, wj)))()
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, prz, zj, fj, wj)
        pol = _out_0
        res = _out_1
        zer = _out_2
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(cleanup_flag, 1)) and ml.ml_bool(ml.ml_eq(nlawson, 0)))):
            _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6 = ml.ml_call_nargout(7, cleanup, r, pol, res, zer, zj, fj, wj, Z, F, cleanup_tol)
            r = _out_0
            pol = _out_1
            res = _out_2
            zer = _out_3
            zj = _out_4
            fj = _out_5
            wj = _out_6
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(cleanup_flag, 2)) and ml.ml_bool(ml.ml_eq(nlawson, 0)))):
            a = ml.ml_setfield(a, 'zj', zj)
            a = ml.ml_setfield(a, 'fj', fj)
            a = ml.ml_setfield(a, 'wj', wj)
            a = ml.ml_setfield(a, 'Z', Z)
            a = ml.ml_setfield(a, 'F', F)
            a = ml.ml_setfield(a, 'cleanup_tol', ml.max(cleanup_tol, ml.eps))
            c = cleanup2(a)
            zj = ml.ml_getfield(c, 'zj')
            fj = ml.ml_getfield(c, 'fj')
            wj = ml.ml_getfield(c, 'wj')
            r = (lambda fj=fj, wj=wj, zj=zj: (lambda zz: reval(zz, zj, fj, wj)))()
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, prz, zj, fj, wj)
            pol = _out_0
            res = _out_1
            zer = _out_2
        if ml.ml_bool(ml.ml_ge(deriv_deg, 1)):
            r_output = ml.cell(1, ml.ml_add(deriv_deg, 1))
            r_output = ml.ml_cell_set(r_output, r, 1)
            for k in ml.ml_iter(ml.ml_colon(1, deriv_deg)):
                r_output = ml.ml_cell_set(r_output, (lambda fj=fj, k=k, wj=wj, zj=zj: (lambda x: diffbary(x, zj, fj, wj, k)))(), ml.ml_add(k, 1))
            r = r_output
        if ml.ml_bool(ml.ml_gt(_nargout, 2)):
            deg = ml.max(0, ml.ml_sub(ml.length(zer), ml.length(pol)))
            A = ml.ml_horzcat(ml.ml_power(Z, ml.ml_colon(0, deg)), ml.ml_rdivide(1, ml.ml_sub(Z, ml.ml_transpose(pol))))
            c = ml.ml_mldivide(A, F)
            res = ml.ml_get(c, ml.ml_colon(ml.ml_add(deg, 2), ml.ml_end(c, 0, 1)))
        return ml.ml_return_n(_nargout, r, pol, res, zer, zj, fj, wj, errvec, wt)

def parseInputs(F: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        Z = _UNSET
        M = ml.ml_empty()
        dom = ml.ml_empty()
        tol = ml.ml_empty()
        mmax = ml.ml_empty()
        cleanup_flag = ml.ml_empty()
        cleanup_tol = ml.ml_empty()
        needZ = ml.ml_empty()
        mmax_flag = ml.ml_empty()
        nlawson = ml.ml_empty()
        dampratio = ml.ml_empty()
        degree_flag = ml.ml_empty()
        degree = ml.ml_empty()
        sign_flag = ml.ml_empty()
        deriv_deg = ml.ml_empty()
        if ml.ml_bool(ml.isempty(F)):
            ml.error('AAA:emptyF', 'No function given.')
        elif ml.ml_bool(ml.isa(F, 'chebfun')):
            if ml.ml_bool(ml.ml_ne(ml.size(F, 2), 1)):
                ml.error('AAA:nColF', 'Input chebfun must have one column.')
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(varargin))) and ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 1))))):
            Z = ml.ml_cell_get(varargin, 1)
            if ml.ml_bool(ml.isempty(Z)):
                ml.error('AAA:emptyZ', 'If sample set is provided, it must be nonempty.')
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
        tol = 1e-13
        mmax = 100
        degree = ml.NaN
        cleanup_tol = 1e-13
        nlawson = ml.Inf
        dampratio = 1
        deriv_deg = 0
        if ml.ml_bool(ml.isa(F, 'chebfun')):
            dom = ml.ml_get(ml.ml_getfield(F, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(F, 'domain', False), 0, 1)))
        else:
            dom = ml.ml_horzcat(ml.ml_neg(1), 1)
        cleanup_flag = 1
        mmax_flag = 0
        degree_flag = 0
        cleanup_set = 0
        sign_flag = 0
        while ml.ml_bool(ml.ml_not(ml.isempty(varargin))):
            if ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'tol', 3)):
                if ml.ml_bool((ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))) and ml.ml_bool(ml.isequal(ml.size(ml.ml_cell_get(varargin, 2)), ml.ml_horzcat(1, 1))))):
                    tol = ml.ml_cell_get(varargin, 2)
                    if ml.ml_bool((ml.ml_bool(ml.ml_not(cleanup_set)) and ml.ml_bool(ml.ml_gt(tol, 0)))):
                        cleanup_tol = tol
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'degree', 6)):
                if ml.ml_bool((ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))) and ml.ml_bool(ml.isequal(ml.size(ml.ml_cell_get(varargin, 2)), ml.ml_horzcat(1, 1))))):
                    if ml.ml_bool((ml.ml_bool(ml.ml_eq(mmax_flag, 1)) and ml.ml_bool(ml.ml_ne(mmax, ml.ml_add(ml.ml_cell_get(varargin, 2), 1))))):
                        ml.error('AAA:degmmaxmismatch', ' mmax must equal degree+1.')
                    degree = ml.ml_cell_get(varargin, 2)
                    mmax = ml.ml_add(degree, 1)
                    mmax_flag = 1
                    degree_flag = 1
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'mmax', 4)):
                if ml.ml_bool((ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))) and ml.ml_bool(ml.isequal(ml.size(ml.ml_cell_get(varargin, 2)), ml.ml_horzcat(1, 1))))):
                    if ml.ml_bool((ml.ml_bool(ml.ml_eq(mmax_flag, 1)) and ml.ml_bool(ml.ml_ne(mmax, ml.ml_cell_get(varargin, 2))))):
                        ml.error('AAA:degmmaxmismatch', ' mmax must equal degree+1.')
                    mmax = ml.ml_cell_get(varargin, 2)
                    mmax_flag = 1
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'lawson', 6)):
                if ml.ml_bool((ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))) and ml.ml_bool(ml.isequal(ml.size(ml.ml_cell_get(varargin, 2)), ml.ml_horzcat(1, 1))))):
                    nlawson = ml.ml_cell_get(varargin, 2)
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'damping', 6)):
                dampratio = ml.ml_cell_get(varargin, 2)
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'dom', 3)):
                if ml.ml_bool((ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))) and ml.ml_bool(ml.isequal(ml.size(ml.ml_cell_get(varargin, 2)), ml.ml_horzcat(1, 2))))):
                    dom = ml.ml_cell_get(varargin, 2)
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
                if ml.ml_bool(ml.isa(F, 'chebfun')):
                    if ml.ml_bool(ml.ml_not(ml.isequal(dom, ml.ml_get(ml.ml_getfield(F, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(F, 'domain', False), 0, 1)))))):
                        ml.warning('AAA:dom', ml.ml_horzcat('Given domain does not match that of the chebfun.\\n', 'Results may be inaccurate.'))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'cleanuptol', 10)):
                if ml.ml_bool((ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))) and ml.ml_bool(ml.isequal(ml.size(ml.ml_cell_get(varargin, 2)), ml.ml_horzcat(1, 1))))):
                    cleanup_tol = ml.ml_cell_get(varargin, 2)
                    cleanup_set = 1
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'cleanup', 7)):
                if ml.ml_bool((ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 2), 'off', 3)) or ml.ml_bool(ml.ml_eq(ml.ml_cell_get(varargin, 2), 0)))):
                    cleanup_flag = 0
                elif ml.ml_bool(ml.ml_eq(ml.ml_cell_get(varargin, 2), 2)):
                    cleanup_flag = 2
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'sign', 4)):
                if ml.ml_bool((ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 2), 'on', 2)) or ml.ml_bool(ml.ml_eq(ml.ml_cell_get(varargin, 2), 1)))):
                    sign_flag = 1
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'deriv_deg', 9)):
                if ml.ml_bool((ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 2))) and ml.ml_bool(ml.isscalar(ml.ml_cell_get(varargin, 2))))):
                    deriv_deg = ml.ml_cell_get(varargin, 2)
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            else:
                ml.error('AAA:UnknownArg', 'Argument unknown.')
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.exist('Z', 'var'))) and ml.ml_bool(ml.isfloat(F)))):
            Z = ml.ml_transpose(ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), ml.length(F)))
        if ml.ml_bool(ml.exist('Z', 'var')):
            needZ = 0
            Z = ml.ml_get(Z, ml.ML_COLON)
            M = ml.length(Z)
            if ml.ml_bool((ml.ml_bool(ml.isa(F, 'function_handle')) or ml.ml_bool(ml.isa(F, 'chebfun')))):
                F = ml.ml_get(F, Z)
            elif ml.ml_bool(ml.isnumeric(F)):
                F = ml.ml_get(F, ml.ML_COLON)
                if ml.ml_bool(ml.ml_ne(ml.length(F), M)):
                    ml.error('AAA:lengthFZ', 'Inputs F and Z must have the same length.')
            elif ml.ml_bool(ml.ischar(F)):
                F = ml.inline(ml.vectorize(F))
                F = ml.ml_get(F, Z)
            else:
                ml.error('AAA:UnknownF', 'Input for F not recognized.')
        else:
            needZ = 1
            Z = ml.ml_empty()
            M = ml.length(Z)
        if ml.ml_bool((ml.ml_bool(ml.ml_not(degree_flag)) and ml.ml_bool(ml.ml_eq(nlawson, ml.Inf)))):
            nlawson = 0
        return ml.ml_return_n(_nargout, F, Z, M, dom, tol, mmax, cleanup_flag, cleanup_tol, needZ, mmax_flag, nlawson, dampratio, degree_flag, degree, sign_flag, deriv_deg)

def cleanup(r: Any = _UNSET, pol: Any = _UNSET, res: Any = _UNSET, zer: Any = _UNSET, z: Any = _UNSET, f: Any = _UNSET, w: Any = _UNSET, Z: Any = _UNSET, F: Any = _UNSET, cleanup_tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if z is not _UNSET:
            z = ml.ml_copy(z)
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if Z is not _UNSET:
            Z = ml.ml_copy(Z)
        if F is not _UNSET:
            F = ml.ml_copy(F)
        Zdistances = ml.ml_empty()
        if ml.ml_bool(ml.any(F)):
            geometric_mean_of_absF = ml.exp(ml.mean(ml.log(ml.abs(ml.ml_get(F, ml.ml_ne(F, 0))))))
        else:
            geometric_mean_of_absF = 0
        Zdistances = ml.ml_nan(ml.size(pol))
        for j in ml.ml_iter(ml.ml_colon(1, ml.length(Zdistances))):
            Zdistances = ml.ml_set_cow(Zdistances, ml.min(ml.abs(ml.ml_sub(ml.ml_get(pol, j), Z))), j)
        ii = ml.find(ml.ml_lt(ml.ml_rdivide(ml.abs(res), Zdistances), ml.ml_mtimes(cleanup_tol, geometric_mean_of_absF)))
        ni = ml.length(ii)
        if ml.ml_bool(ml.ml_eq(ni, 0)):
            return ml.ml_return_n(_nargout, r, pol, res, zer, z, f, w)
        elif ml.ml_bool(ml.ml_eq(ni, 1)):
            ml.warning('AAA:Froissart', '1 Froissart doublet')
        else:
            ml.warning('AAA:Froissart', ml.ml_horzcat(ml.int2str(ni), ' Froissart doublets'))
        for j in ml.ml_iter(ml.ml_colon(1, ni)):
            azp = ml.abs(ml.ml_sub(z, ml.ml_get(pol, ml.ml_get(ii, j))))
            jj = ml.find(ml.ml_eq(azp, ml.min(azp)), 1)
            z = ml.ml_set_cow(z, ml.ml_empty(), jj)
            f = ml.ml_set_cow(f, ml.ml_empty(), jj)
        for jj in ml.ml_iter(ml.ml_colon(1, ml.length(z))):
            F = ml.ml_set_cow(F, ml.ml_empty(), ml.ml_eq(Z, ml.ml_get(z, jj)))
            Z = ml.ml_set_cow(Z, ml.ml_empty(), ml.ml_eq(Z, ml.ml_get(z, jj)))
        m = ml.length(z)
        M = ml.length(Z)
        SF = ml.spdiags(F, 0, M, M)
        Sf = ml.diag(f)
        C = ml.ml_rdivide(1, ml.ml_sub(Z, ml.ml_transpose(z)))
        A = ml.ml_sub(ml.ml_mtimes(SF, C), ml.ml_mtimes(C, Sf))
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, A, 0)
        V = _out_2
        w = ml.ml_get(V, ml.ML_COLON, m)
        r = (lambda f=f, w=w, z=z: (lambda zz: reval(zz, z, f, w)))()
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, prz, z, f, w)
        pol = _out_0
        res = _out_1
        zer = _out_2
        return ml.ml_return_n(_nargout, r, pol, res, zer, z, f, w)

def cleanup2(a: Any = _UNSET) -> Any:
    c = ml.ml_empty()
    F = ml.ml_empty()
    Z = ml.ml_empty()
    f = ml.ml_empty()
    z = ml.ml_empty()
    z = ml.ml_getfield(a, 'zj')
    f = ml.ml_getfield(a, 'fj')
    w = ml.ml_getfield(a, 'wj')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, prz, z, f, w)
    pol = _out_0
    res = _out_1
    zer = _out_2
    cleanup_tol = ml.ml_getfield(a, 'cleanup_tol')
    niter = 0
    while ml.ml_bool(ml.true):
        niter = ml.ml_add(niter, 1)
        Z = ml.ml_getfield(a, 'Z')
        F = ml.ml_getfield(a, 'F')
        ii = ml.ml_empty()
        for jj in ml.ml_iter(ml.ml_colon(1, ml.length(pol))):
            dz = ml.min(ml.abs(ml.ml_sub(zer, ml.ml_get(pol, jj))))
            if ml.ml_bool(ml.isempty(dz)):
                dz = 1e100
            dS = ml.abs(ml.ml_sub(Z, ml.ml_get(pol, jj)))
            ds = ml.min(dS)
            if ml.ml_bool(ml.any(F)):
                q = ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), ml.abs(F)), dS)
                Q = ml.mean(q)
            else:
                Q = 0
            R = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(8, cleanup_tol), Q), ml.ml_mtimes(4, ml.pi))
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(ds, 0)) or ml.ml_bool(ml.ml_eq(dz, 0)))):
                ii = ml.ml_vertcat(ii, jj)
            elif ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isreal(Z)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.imag(ml.ml_get(pol, jj))), ml.eps)))) and ml.ml_bool(ml.ml_ge(ml.real(ml.ml_get(pol, jj)), ml.min(Z))))) and ml.ml_bool(ml.ml_le(ml.real(ml.ml_get(pol, jj)), ml.max(Z))))):
                ii = ml.ml_vertcat(ii, jj)
            elif ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.abs(Z), 1))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.abs(ml.ml_get(pol, jj)), 1)), ml.eps)))):
                ii = ml.ml_vertcat(ii, jj)
            elif ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(dz, ds), 1)) and ml.ml_bool(ml.ml_lt(dz, ml.max(ml.ml_mpower(cleanup_tol, 2), ml.eps))))):
                ii = ml.ml_vertcat(ii, jj)
            elif ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(dz, ds), ml.sqrt(cleanup_tol))):
                if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.any(ml.imag(F)))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.real(ml.ml_get(res, jj))), R)))):
                    ii = ml.ml_vertcat(ii, jj)
                elif ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_get(res, jj)), R)):
                    ii = ml.ml_vertcat(ii, jj)
        ii = ml.unique(ii)
        ni = ml.length(ii)
        if ml.ml_bool(ml.ml_eq(ni, 0)):
            break
        elif ml.ml_bool(ml.ml_eq(ni, 1)):
            ml.warning('AAA:Froissart', ml.ml_horzcat('1 Froissart doublet, niter = ', ml.int2str(niter)))
        else:
            ml.warning('AAA:Froissart', ml.ml_horzcat(ml.int2str(ni), ' Froissart doublets, niter = ', ml.int2str(niter)))
        for j in ml.ml_iter(ml.ml_colon(1, ni)):
            azp = ml.abs(ml.ml_sub(z, ml.ml_get(pol, ml.ml_get(ii, j))))
            jj = ml.find(ml.ml_eq(azp, ml.min(azp)), 1)
            z = ml.ml_set_cow(z, ml.ml_empty(), jj)
            f = ml.ml_set_cow(f, ml.ml_empty(), jj)
        for jj in ml.ml_iter(ml.ml_colon(1, ml.length(z))):
            F = ml.ml_set_cow(F, ml.ml_empty(), ml.ml_eq(Z, ml.ml_get(z, jj)))
            Z = ml.ml_set_cow(Z, ml.ml_empty(), ml.ml_eq(Z, ml.ml_get(z, jj)))
        m = ml.length(z)
        M = ml.length(Z)
        SF = ml.spdiags(F, 0, M, M)
        Sf = ml.diag(f)
        C = ml.ml_rdivide(1, ml.ml_sub(Z, ml.ml_transpose(z)))
        A = ml.ml_sub(ml.ml_mtimes(SF, C), ml.ml_mtimes(C, Sf))
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, A, 0)
        V = _out_2
        w = ml.ml_get(V, ml.ML_COLON, m)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, prz, z, f, w)
        pol = _out_0
        res = _out_1
        zer = _out_2
    c = ml.ml_setfield(c, 'zj', z)
    c = ml.ml_setfield(c, 'fj', f)
    c = ml.ml_setfield(c, 'wj', w)
    return c

def aaa_autoZ(F: Any = _UNSET, dom: Any = _UNSET, tol: Any = _UNSET, mmax: Any = _UNSET, cleanup_flag: Any = _UNSET, cleanup_tol: Any = _UNSET, mmax_flag: Any = _UNSET, nlawson: Any = _UNSET, dampratio: Any = _UNSET, degree_flag: Any = _UNSET, degree: Any = _UNSET, sign_flag: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        r = ml.ml_empty()
        pol = ml.ml_empty()
        res = ml.ml_empty()
        zer = ml.ml_empty()
        zj = ml.ml_empty()
        fj = ml.ml_empty()
        wj = ml.ml_empty()
        errvec = ml.ml_empty()
        err = ml.ml_empty()
        isResolved = 0
        for n in ml.ml_iter(ml.ml_colon(5, 14)):
            Z = ml.ml_transpose(ml.linspace(ml.ml_add(ml.ml_get(dom, 1), ml.ml_mtimes(1.37e-8, ml.diff(dom))), ml.ml_sub(ml.ml_get(dom, 2), ml.ml_mtimes(3.08e-9, ml.diff(dom))), ml.ml_add(1, ml.ml_mpower(2, n))))
            if ml.ml_bool(degree_flag):
                _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7 = ml.ml_call_nargout(8, aaa, F, Z, 'tol', tol, 'mmax', mmax, 'cleanup', cleanup_flag, 'cleanuptol', cleanup_tol, 'lawson', nlawson, 'sign', sign_flag, 'damping', dampratio, 'degree', degree)
                r = _out_0
                pol = _out_1
                res = _out_2
                zer = _out_3
                zj = _out_4
                fj = _out_5
                wj = _out_6
                errvec = _out_7
            else:
                _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7 = ml.ml_call_nargout(8, aaa, F, Z, 'tol', tol, 'mmax', mmax, 'cleanup', cleanup_flag, 'cleanuptol', cleanup_tol, 'lawson', nlawson, 'sign', sign_flag, 'damping', dampratio)
                r = _out_0
                pol = _out_1
                res = _out_2
                zer = _out_3
                zj = _out_4
                fj = _out_5
                wj = _out_6
                errvec = _out_7
            abstol = ml.ml_mtimes(tol, ml.norm(ml.ml_get(F, Z), ml.inf))
            err = ml.ml_set_cow(err, ml.norm(ml.ml_sub(ml.ml_get(F, Z), ml.ml_get(r, Z)), ml.inf), 1, 1)
            Zrefined = ml.ml_transpose(ml.linspace(ml.ml_add(ml.ml_get(dom, 1), ml.ml_mtimes(1.37e-8, ml.diff(dom))), ml.ml_sub(ml.ml_get(dom, 2), ml.ml_mtimes(3.08e-9, ml.diff(dom))), ml.round(ml.ml_mtimes(1.5, ml.ml_add(1, ml.ml_mpower(2, ml.ml_add(n, 1)))))))
            err = ml.ml_set_cow(err, ml.norm(ml.ml_sub(ml.ml_get(F, Zrefined), ml.ml_get(r, Zrefined)), ml.inf), 2, 1)
            if ml.ml_bool(ml.all(ml.ml_lt(err, abstol))):
                xeval = ml.ml_vertcat(ml.ml_neg(0.357998918959666), 0.036785641195074)
                xeval = ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(ml.ml_get(dom, 2), ml.ml_get(dom, 1)), 2), xeval), ml.ml_mrdivide(ml.ml_add(ml.ml_get(dom, 2), ml.ml_get(dom, 1)), 2))
                if ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, xeval), ml.ml_get(r, xeval)), ml.inf), abstol)):
                    isResolved = 1
                    break
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(isResolved, 0)) and ml.ml_bool(ml.ml_not(mmax_flag)))):
            ml.warning('AAA:notResolved', 'Function not resolved using %d pts.', ml.length(Z))
        return ml.ml_return_n(_nargout, r, pol, res, zer, zj, fj, wj, errvec)

def prz(zj: Any = _UNSET, fj: Any = _UNSET, wj: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        pol = ml.ml_empty()
        res = ml.ml_empty()
        zer = ml.ml_empty()
        B = ml.ml_empty()
        m = ml.length(wj)
        B = ml.eye(ml.ml_add(m, 1))
        B = ml.ml_set_cow(B, 0, 1, 1)
        E = ml.ml_vertcat(ml.ml_horzcat(0, ml.ml_transpose(wj)), ml.ml_horzcat(ml.ones(m, 1), ml.diag(zj)))
        pol = ml.eig(E, B)
        pol = ml.ml_get(pol, ml.ml_not(ml.isinf(pol)))
        N = (lambda fj=fj, wj=wj, zj=zj: (lambda t: ml.ml_mtimes(ml.ml_rdivide(1, ml.ml_sub(t, ml.ml_transpose(zj))), ml.ml_times(fj, wj))))()
        Ddiff = (lambda wj=wj, zj=zj: (lambda t: ml.ml_mtimes(ml.ml_neg(ml.ml_power(ml.ml_rdivide(1, ml.ml_sub(t, ml.ml_transpose(zj))), 2)), wj)))()
        res = ml.ml_rdivide(ml.ml_get(N, pol), ml.ml_get(Ddiff, pol))
        E = ml.ml_vertcat(ml.ml_horzcat(0, ml.ml_transpose(ml.ml_times(wj, fj))), ml.ml_horzcat(ml.ones(m, 1), ml.diag(zj)))
        zer = ml.eig(E, B)
        zer = ml.ml_get(zer, ml.ml_not(ml.isinf(zer)))
        return ml.ml_return_n(_nargout, pol, res, zer)

def reval(zz: Any = _UNSET, zj: Any = _UNSET, fj: Any = _UNSET, wj: Any = _UNSET) -> Any:
    r = ml.ml_empty()
    zv = ml.ml_get(zz, ml.ML_COLON)
    CC = ml.ml_rdivide(1, ml.ml_sub(zv, ml.ml_transpose(zj)))
    r = ml.ml_rdivide(ml.ml_mtimes(CC, ml.ml_times(wj, fj)), ml.ml_mtimes(CC, wj))
    r = ml.ml_set_cow(r, ml.ml_rdivide(ml.sum(ml.ml_times(wj, fj)), ml.sum(wj)), ml.isinf(zv))
    ii = ml.find(ml.isnan(r))
    for jj in ml.ml_iter(ml.ml_colon(1, ml.length(ii))):
        if ml.ml_bool((ml.ml_bool(ml.isnan(ml.ml_get(zv, ml.ml_get(ii, jj)))) or ml.ml_bool(ml.ml_not(ml.any(ml.ml_eq(ml.ml_get(zv, ml.ml_get(ii, jj)), zj)))))):
            pass
        else:
            r = ml.ml_set_cow(r, ml.ml_get(fj, ml.ml_eq(ml.ml_get(zv, ml.ml_get(ii, jj)), zj)), ml.ml_get(ii, jj))
    r = ml.reshape(r, ml.size(zz))
    return r

def diffbary(x: Any = _UNSET, zj: Any = _UNSET, fj: Any = _UNSET, wj: Any = _UNSET, k: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (x, zj, fj, wj, k) if _a is not _UNSET])
    if zj is not _UNSET:
        zj = ml.ml_copy(zj)
    if fj is not _UNSET:
        fj = ml.ml_copy(fj)
    dRx = ml.ml_empty()
    fjnow = ml.ml_empty()
    gam = ml.ml_empty()
    zjnow = ml.ml_empty()
    if ml.ml_bool(ml.ml_le(ml.length(zj), 1)):
        dRx = 0
        return dRx
    if ml.ml_bool(ml.ml_lt(_nargin, 4)):
        ml.error('not enough inputs')
    if ml.ml_bool(ml.ml_lt(_nargin, 5)):
        k = 1
    D = (lambda x: 0)
    for ii in ml.ml_iter(ml.ml_colon(1, ml.length(zj))):
        D = (lambda D=D, ii=ii, wj=wj, zj=zj: (lambda x: ml.ml_add(ml.ml_get(D, x), ml.ml_rdivide(ml.ml_get(wj, ii), ml.ml_sub(x, ml.ml_get(zj, ii))))))()
    xx = ml.ml_get(x, ml.ML_COLON)
    for ixx in ml.ml_iter(ml.ml_colon(1, ml.length(xx))):
        if ml.ml_bool(ml.ml_gt(ml.min(ml.abs(ml.ml_sub(ml.ml_get(xx, ixx), zj))), 0)):
            gam = ml.ml_mrdivide(ml.ml_rdivide(wj, ml.ml_sub(ml.ml_get(xx, ixx), zj)), ml.ml_get(D, ml.ml_get(xx, ixx)))
            delk = fj
            for ii in ml.ml_iter(ml.ml_colon(0, k)):
                phik = ml.ml_mtimes(ml.ml_transpose(gam), delk)
                delk = ml.ml_rdivide(ml.ml_sub(delk, phik), ml.ml_sub(zj, ml.ml_get(xx, ixx)))
            dRx = ml.ml_set_cow(dRx, ml.ml_mtimes(phik, ml.factorial(k)), ixx)
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.abs(ml.ml_sub(ml.ml_get(xx, ixx), zj)))
            pos = _out_1
            gam = ml.ml_mrdivide(ml.ml_neg(wj), ml.ml_get(wj, pos))
            gam = ml.ml_set_cow(gam, ml.ml_empty(), pos)
            zjnow = zj
            zjnow = ml.ml_set_cow(zjnow, ml.ml_empty(), pos)
            fjnow = fj
            fjnow = ml.ml_set_cow(fjnow, ml.ml_empty(), pos)
            del_ = ml.ml_rdivide(ml.ml_sub(fjnow, ml.ml_get(fj, pos)), ml.ml_sub(zjnow, ml.ml_get(xx, ixx)))
            delk = del_
            phik = ml.ml_mtimes(ml.ml_transpose(gam), delk)
            for ii in ml.ml_iter(ml.ml_colon(1, k)):
                phik = ml.ml_mtimes(ml.ml_transpose(gam), delk)
                delk = ml.ml_rdivide(ml.ml_sub(delk, phik), ml.ml_sub(zjnow, ml.ml_get(xx, ixx)))
            dRx = ml.ml_set_cow(dRx, ml.ml_mtimes(phik, ml.factorial(k)), ixx)
    dRx = ml.reshape(dRx, ml.size(x))
    return dRx
