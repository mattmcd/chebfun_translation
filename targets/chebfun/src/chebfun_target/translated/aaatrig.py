"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/aaatrig.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
prztrig = LazySymbol('chebfun_target.translated.prztrig', 'prztrig')
revaltrig = LazySymbol('chebfun_target.translated.revaltrig', 'revaltrig')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def aaatrig(F: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if F is not _UNSET:
            F = ml.ml_copy(F)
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
        Z = ml.ml_empty()
        _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7, _out_8, _out_9, _out_10, _out_11 = ml.ml_call_nargout(12, parseInputs, F, *(varargin[0] if varargin else ()))
        F = _out_0
        Z = _out_1
        M = _out_2
        form = _out_3
        dom = _out_4
        tol = _out_5
        mmax = _out_6
        cleanup_flag = _out_7
        cleanup_tol = _out_8
        needZ = _out_9
        mmax_flag = _out_10
        nlawson = _out_11
        if ml.ml_bool(needZ):
            _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7 = ml.ml_call_nargout(8, aaatrig_autoZ, F, form, dom, tol, mmax, cleanup_flag, cleanup_tol, mmax_flag, nlawson)
            r = _out_0
            pol = _out_1
            res = _out_2
            zer = _out_3
            zj = _out_4
            fj = _out_5
            wj = _out_6
            errvec = _out_7
            return ml.ml_return_n(_nargout, r, pol, res, zer, zj, fj, wj, errvec, wt)
        toKeep = ml.ml_not(ml.isinf(F))
        F = ml.ml_get(F, toKeep)
        Z = ml.ml_get(Z, toKeep)
        toKeep = ml.ml_not(ml.isnan(F))
        F = ml.ml_get(F, toKeep)
        Z = ml.ml_get(Z, toKeep)
        infP = ml.find(ml.ml_eq(Z, ml.ml_mtimes(ml.ml_pos(1j), ml.Inf)))
        infM = ml.find(ml.ml_eq(Z, ml.ml_mtimes(ml.ml_neg(1j), ml.Inf)))
        finfP = ml.ml_get(F, infP)
        finfM = ml.ml_get(F, infM)
        F = ml.ml_set_cow(F, ml.ml_empty(), ml.ml_horzcat(infP, infM))
        Z = ml.ml_set_cow(Z, ml.ml_empty(), ml.ml_horzcat(infP, infM))
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmp(form, 'even')) and ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_horzcat(finfP, finfM)), 2)))) and ml.ml_bool(ml.ml_ne(finfP, finfM)))):
            ml.error('The even representation must take the same values at +/-i*Inf.')
        if ml.ml_bool(ml.strcmp(form, 'even')):
            cst = (lambda x: ml.cot(x))
        elif ml.ml_bool(ml.strcmp(form, 'odd')):
            cst = (lambda x: ml.csc(x))
        Z = ml.ml_sub(Z, ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.floor(ml.real(ml.ml_mrdivide(Z, ml.ml_mtimes(2, ml.pi))))))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.unique, Z, 'stable')
        Z = _out_0
        uni = _out_1
        F = ml.ml_get(F, uni)
        M = ml.length(Z)
        reltol = ml.ml_mtimes(tol, ml.norm(F, ml.inf))
        SF = ml.spdiags(F, 0, M, M)
        J = ml.ml_colon(1, M)
        zj = ml.ml_empty()
        fj = ml.ml_empty()
        C = ml.ml_empty()
        errvec = ml.ml_empty()
        R = ml.mean(F)
        for m in ml.ml_iter(ml.ml_colon(1, mmax)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.ml_sub(F, R)))
            jj = _out_1
            zj = ml.ml_vertcat(zj, ml.ml_get(Z, jj))
            fj = ml.ml_vertcat(fj, ml.ml_get(F, jj))
            J = ml.ml_set_cow(J, ml.ml_empty(), ml.ml_eq(J, jj))
            C = ml.ml_horzcat(C, ml.ml_get(cst, ml.ml_mrdivide(ml.ml_sub(Z, ml.ml_get(Z, jj)), 2)))
            Sf = ml.diag(fj)
            A = ml.ml_sub(ml.ml_mtimes(SF, C), ml.ml_mtimes(C, Sf))
            Jv = J
            if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_horzcat(finfP, finfM)))):
                if ml.ml_bool(ml.strcmp(form, 'odd')):
                    if ml.ml_bool(ml.ml_not(ml.isempty(finfP))):
                        A = ml.ml_vertcat(A, ml.ml_times(ml.ml_sub(finfP, ml.ml_transpose(fj)), ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(1j), ml.ml_transpose(zj)), 2))))
                        Jv = ml.ml_horzcat(Jv, ml.size(A, 1))
                    if ml.ml_bool(ml.ml_not(ml.isempty(finfM))):
                        A = ml.ml_vertcat(A, ml.ml_times(ml.ml_sub(finfM, ml.ml_transpose(fj)), ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_pos(1j), ml.ml_transpose(zj)), 2))))
                        Jv = ml.ml_horzcat(Jv, ml.size(A, 1))
                elif ml.ml_bool(ml.strcmp(form, 'even')):
                    A = ml.ml_vertcat(A, ml.ml_sub(finfP, ml.ml_transpose(fj)))
                    Jv = ml.ml_horzcat(Jv, ml.size(A, 1))
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ml.ml_get(A, Jv, ml.ML_COLON), 0)
            V = _out_2
            wj = ml.ml_get(V, ml.ML_COLON, m)
            N = ml.ml_mtimes(C, ml.ml_times(wj, fj))
            D = ml.ml_mtimes(C, wj)
            R = F
            R = ml.ml_set_cow(R, ml.ml_rdivide(ml.ml_get(N, J), ml.ml_get(D, J)), J)
            err = ml.ml_sub(F, R)
            if ml.ml_bool(ml.isempty(ml.ml_horzcat(finfP, finfM))):
                maxerr = ml.norm(1, ml.inf)
            else:
                if ml.ml_bool(ml.strcmp(form, 'odd')):
                    if ml.ml_bool(ml.ml_not(ml.isempty(finfP))):
                        errInfP = ml.ml_sub(finfP, ml.ml_rdivide(ml.ml_mtimes(ml.ml_times(ml.ml_transpose(fj), ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(1j), ml.ml_transpose(zj)), 2))), wj), ml.ml_mtimes(ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(1j), ml.ml_transpose(zj)), 2)), wj)))
                        err = ml.ml_vertcat(err, errInfP)
                    if ml.ml_bool(ml.ml_not(ml.isempty(finfM))):
                        errInfM = ml.ml_sub(finfM, ml.ml_rdivide(ml.ml_mtimes(ml.ml_times(ml.ml_transpose(fj), ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_pos(1j), ml.ml_transpose(zj)), 2))), wj), ml.ml_mtimes(ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_pos(1j), ml.ml_transpose(zj)), 2)), wj)))
                        err = ml.ml_vertcat(err, errInfM)
                elif ml.ml_bool(ml.strcmp(form, 'even')):
                    errInf = ml.ml_sub(finfP, ml.ml_rdivide(ml.ml_mtimes(ml.ml_transpose(fj), wj), ml.sum(wj)))
                    err = ml.ml_vertcat(err, errInf)
            maxerr = ml.norm(err, ml.inf)
            errvec = ml.ml_vertcat(errvec, maxerr)
            if ml.ml_bool(ml.ml_le(maxerr, reltol)):
                break
        maxerrAAA = maxerr
        if ml.ml_bool(ml.ml_eq(M, 2)):
            zj = Z
            fj = F
            wj = ml.ml_vertcat(1, ml.ml_neg(1))
            wj = ml.ml_mrdivide(wj, ml.norm(wj))
            errvec = ml.ml_set_cow(errvec, 0, 2)
            maxerrAAA = 0
        wj0 = wj
        fj0 = fj
        wt = ml.ml_nan(M, 1)
        wt_new = ml.ones(M, 1)
        if ml.ml_bool(ml.ml_gt(nlawson, 0)):
            if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_horzcat(finfP, finfM)))):
                ml.warning('Specifying the function values at infinity is not currently compatible with Lawson iteration.')
            maxerrold = maxerrAAA
            maxerr = maxerrold
            nj = ml.length(zj)
            A = ml.ml_empty()
            for j in ml.ml_iter(ml.ml_colon(1, nj)):
                A = ml.ml_horzcat(A, ml.ml_get(cst, ml.ml_mrdivide(ml.ml_sub(Z, ml.ml_get(zj, j)), 2)), ml.ml_times(F, ml.ml_get(cst, ml.ml_mrdivide(ml.ml_sub(Z, ml.ml_get(zj, j)), 2))))
            for j in ml.ml_iter(ml.ml_colon(1, nj)):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.find, ml.ml_eq(Z, ml.ml_get(zj, j)))
                i = _out_0
                A = ml.ml_set_cow(A, 0, i, ml.ML_COLON)
                A = ml.ml_set_cow(A, 2, i, ml.ml_sub(ml.ml_mtimes(2, j), 1))
                A = ml.ml_set_cow(A, ml.ml_mtimes(2, ml.ml_get(F, i)), i, ml.ml_mtimes(2, j))
            stepno = 0
            while ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(nlawson, ml.inf)) and ml.ml_bool(ml.ml_lt(stepno, nlawson)))) or ml.ml_bool((ml.ml_bool(ml.ml_eq(nlawson, ml.inf)) and ml.ml_bool(ml.ml_lt(stepno, 20)))))) or ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(nlawson, ml.inf)) and ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(maxerr, maxerrold), 0.999)))) and ml.ml_bool(ml.ml_lt(stepno, 1000)))))):
                stepno = ml.ml_add(stepno, 1)
                wt = wt_new
                W = ml.spdiags(ml.sqrt(wt), 0, M, M)
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ml.ml_mtimes(W, A), 0)
                U = _out_0
                S = _out_1
                V = _out_2
                c = ml.ml_get(V, ml.ML_COLON, ml.ml_end(V, 1, 2))
                denom = ml.zeros(M, 1)
                num = ml.zeros(M, 1)
                for j in ml.ml_iter(ml.ml_colon(1, nj)):
                    denom = ml.ml_add(denom, ml.ml_times(ml.ml_get(c, ml.ml_mtimes(2, j)), ml.ml_get(cst, ml.ml_mrdivide(ml.ml_sub(Z, ml.ml_get(zj, j)), 2))))
                    num = ml.ml_sub(num, ml.ml_times(ml.ml_get(c, ml.ml_sub(ml.ml_mtimes(2, j), 1)), ml.ml_get(cst, ml.ml_mrdivide(ml.ml_sub(Z, ml.ml_get(zj, j)), 2))))
                R = ml.ml_rdivide(num, denom)
                for j in ml.ml_iter(ml.ml_colon(1, nj)):
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.find, ml.ml_eq(Z, ml.ml_get(zj, j)))
                    i = _out_0
                    R = ml.ml_set_cow(R, ml.ml_mrdivide(ml.ml_neg(ml.ml_get(c, ml.ml_sub(ml.ml_mtimes(2, j), 1))), ml.ml_get(c, ml.ml_mtimes(2, j))), i)
                err = ml.ml_sub(F, R)
                abserr = ml.abs(err)
                wt_new = ml.ml_times(wt, abserr)
                wt_new = ml.ml_mrdivide(wt_new, ml.norm(wt_new, ml.inf))
                maxerrold = maxerr
                maxerr = ml.max(abserr)
            wj = ml.ml_get(c, ml.ml_colon(2, ml.ml_end(c, 0, 1), 2))
            fj = ml.ml_rdivide(ml.ml_neg(ml.ml_get(c, ml.ml_colon(1, ml.ml_end(c, 0, 1), 2))), wj)
            if ml.ml_bool((ml.ml_bool(ml.ml_gt(maxerr, maxerrAAA)) and ml.ml_bool(ml.ml_eq(nlawson, ml.Inf)))):
                wj = wj0
                fj = fj0
        I = ml.find(ml.ml_eq(wj, 0))
        zj = ml.ml_set_cow(zj, ml.ml_empty(), I)
        wj = ml.ml_set_cow(wj, ml.ml_empty(), I)
        fj = ml.ml_set_cow(fj, ml.ml_empty(), I)
        r = (lambda fj=fj, form=form, wj=wj, zj=zj: (lambda zz: revaltrig(zz, zj, fj, wj, form)))()
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, prztrig, zj, fj, wj, form)
        pol = _out_0
        res = _out_1
        zer = _out_2
        if ml.ml_bool((ml.ml_bool(cleanup_flag) and ml.ml_bool(ml.ml_eq(nlawson, 0)))):
            _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6 = ml.ml_call_nargout(7, cleanuptrig, r, form, finfP, finfM, pol, res, zer, zj, fj, wj, Z, F, cleanup_tol)
            r = _out_0
            pol = _out_1
            res = _out_2
            zer = _out_3
            zj = _out_4
            fj = _out_5
            wj = _out_6
        return ml.ml_return_n(_nargout, r, pol, res, zer, zj, fj, wj, errvec, wt)

def parseInputs(F: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        Z = _UNSET
        M = ml.ml_empty()
        form = ml.ml_empty()
        dom = ml.ml_empty()
        tol = ml.ml_empty()
        mmax = ml.ml_empty()
        cleanup_flag = ml.ml_empty()
        cleanup_tol = ml.ml_empty()
        needZ = ml.ml_empty()
        mmax_flag = ml.ml_empty()
        nlawson = ml.ml_empty()
        if ml.ml_bool(ml.isempty(F)):
            ml.error('CHEBFUN:aaatrig:emptyF', 'No function given.')
        elif ml.ml_bool(ml.isa(F, 'chebfun')):
            if ml.ml_bool(ml.ml_ne(ml.size(F, 2), 1)):
                ml.error('CHEBFUN:aaatrig:nColF', 'Input chebfun must have one column.')
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(varargin))) and ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 1))))):
            Z = ml.ml_cell_get(varargin, 1)
            if ml.ml_bool(ml.isempty(Z)):
                ml.error('CHEBFUN:aaatrig:emptyZ', 'If sample set is provided, it must be nonempty.')
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
        tol = 1e-13
        mmax = 100
        cleanup_tol = 1e-13
        nlawson = ml.Inf
        if ml.ml_bool(ml.isa(F, 'chebfun')):
            dom = ml.ml_get(ml.ml_getfield(F, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(F, 'domain', False), 0, 1)))
        else:
            dom = ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi))
        cleanup_flag = 1
        mmax_flag = 0
        cleanup_set = 0
        form = 'odd'
        while ml.ml_bool(ml.ml_not(ml.isempty(varargin))):
            if ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'even', 4)):
                form = 'even'
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'odd', 3)):
                form = 'odd'
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'tol', 3)):
                if ml.ml_bool((ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))) and ml.ml_bool(ml.isequal(ml.size(ml.ml_cell_get(varargin, 2)), ml.ml_horzcat(1, 1))))):
                    tol = ml.ml_cell_get(varargin, 2)
                    if ml.ml_bool((ml.ml_bool(ml.ml_not(cleanup_set)) and ml.ml_bool(ml.ml_gt(tol, 0)))):
                        cleanup_tol = tol
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'degree', 6)):
                if ml.ml_bool((ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))) and ml.ml_bool(ml.isequal(ml.size(ml.ml_cell_get(varargin, 2)), ml.ml_horzcat(1, 1))))):
                    if ml.ml_bool((ml.ml_bool(ml.ml_eq(mmax_flag, 1)) and ml.ml_bool(ml.ml_ne(mmax, ml.ml_add(ml.ml_cell_get(varargin, 2), 1))))):
                        ml.error('CHEBFUN:aaatrig:degmmaxmismatch', ' mmax must equal degree+1.')
                    mmax = ml.ml_add(ml.ml_cell_get(varargin, 2), 1)
                    mmax_flag = 1
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'mmax', 4)):
                if ml.ml_bool((ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))) and ml.ml_bool(ml.isequal(ml.size(ml.ml_cell_get(varargin, 2)), ml.ml_horzcat(1, 1))))):
                    if ml.ml_bool((ml.ml_bool(ml.ml_eq(mmax_flag, 1)) and ml.ml_bool(ml.ml_ne(mmax, ml.ml_cell_get(varargin, 2))))):
                        ml.error('CHEBFUN:aaatrig:degmmaxmismatch', ' mmax must equal degree+1.')
                    mmax = ml.ml_cell_get(varargin, 2)
                    mmax_flag = 1
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'lawson', 6)):
                if ml.ml_bool((ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))) and ml.ml_bool(ml.isequal(ml.size(ml.ml_cell_get(varargin, 2)), ml.ml_horzcat(1, 1))))):
                    nlawson = ml.ml_cell_get(varargin, 2)
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'dom', 3)):
                if ml.ml_bool((ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))) and ml.ml_bool(ml.isequal(ml.size(ml.ml_cell_get(varargin, 2)), ml.ml_horzcat(1, 2))))):
                    dom = ml.ml_cell_get(varargin, 2)
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
                if ml.ml_bool(ml.isa(F, 'chebfun')):
                    if ml.ml_bool(ml.ml_not(ml.isequal(dom, ml.ml_get(ml.ml_getfield(F, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(F, 'domain', False), 0, 1)))))):
                        ml.warning('CHEBFUN:aaatrig:dom', ml.ml_horzcat('Given domain does not match the domain of the chebfun.\\n', 'Results may be inaccurate.'))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'cleanuptol', 10)):
                if ml.ml_bool((ml.ml_bool(ml.isfloat(ml.ml_cell_get(varargin, 2))) and ml.ml_bool(ml.isequal(ml.size(ml.ml_cell_get(varargin, 2)), ml.ml_horzcat(1, 1))))):
                    cleanup_tol = ml.ml_cell_get(varargin, 2)
                    cleanup_set = 1
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 1), 'cleanup', 7)):
                if ml.ml_bool((ml.ml_bool(ml.strncmpi(ml.ml_cell_get(varargin, 2), 'off', 3)) or ml.ml_bool(ml.ml_eq(ml.ml_cell_get(varargin, 2), 0)))):
                    cleanup_flag = 0
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_horzcat(1, 2))
            else:
                ml.error('CHEBFUN:aaatrig:UnknownArg', 'Argument unknown.')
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
                    ml.error('CHEBFUN:aaatrig:lengthFZ', 'Inputs F and Z must have the same length.')
            elif ml.ml_bool(ml.ischar(F)):
                F = str2op(ml.vectorize(F))
                F = ml.ml_get(F, Z)
            else:
                ml.error('CHEBFUN:aaatrig:UnknownF', 'Input for F not recognized.')
        else:
            needZ = 1
            Z = ml.ml_empty()
            M = ml.length(Z)
        if ml.ml_bool((ml.ml_bool(ml.ml_not(mmax_flag)) and ml.ml_bool(ml.ml_eq(nlawson, ml.Inf)))):
            nlawson = 0
        return ml.ml_return_n(_nargout, F, Z, M, form, dom, tol, mmax, cleanup_flag, cleanup_tol, needZ, mmax_flag, nlawson)

def cleanuptrig(r: Any = _UNSET, form: Any = _UNSET, finfP: Any = _UNSET, finfM: Any = _UNSET, pol: Any = _UNSET, res: Any = _UNSET, zer: Any = _UNSET, z: Any = _UNSET, f: Any = _UNSET, w: Any = _UNSET, Z: Any = _UNSET, F: Any = _UNSET, cleanup_tol: Any = _UNSET) -> Any:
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
            ml.warning('CHEBFUN:aaatrig:Froissart', '1 Froissart doublet')
        else:
            ml.warning('CHEBFUN:aaatrig:Froissart', ml.ml_horzcat(ml.int2str(ni), ' Froissart doublets'))
        for j in ml.ml_iter(ml.ml_colon(1, ni)):
            np = ml.fix(ml.real(ml.ml_mrdivide(ml.ml_sub(z, ml.ml_get(pol, ml.ml_get(ii, j))), ml.pi)))
            azp = ml.abs(ml.ml_sub(z, ml.ml_add(ml.ml_get(pol, ml.ml_get(ii, j)), ml.ml_mtimes(ml.ml_mtimes(np, 2), ml.pi))))
            jj = ml.find(ml.ml_eq(azp, ml.min(azp)), 1)
            z = ml.ml_set_cow(z, ml.ml_empty(), jj)
            f = ml.ml_set_cow(f, ml.ml_empty(), jj)
        for jj in ml.ml_iter(ml.ml_colon(1, ml.length(z))):
            F = ml.ml_set_cow(F, ml.ml_empty(), ml.ml_eq(Z, ml.ml_get(z, jj)))
            Z = ml.ml_set_cow(Z, ml.ml_empty(), ml.ml_eq(Z, ml.ml_get(z, jj)))
        m = ml.length(z)
        M = ml.length(Z)
        if ml.ml_bool(ml.strcmp(form, 'even')):
            cst = (lambda x: ml.cot(x))
        elif ml.ml_bool(ml.strcmp(form, 'odd')):
            cst = (lambda x: ml.csc(x))
        SF = ml.spdiags(F, 0, M, M)
        Sf = ml.diag(f)
        C = ml.ml_get(cst, ml.ml_mrdivide(ml.bsxfun(ml.ml_sub, Z, ml.ml_transpose(z)), 2))
        A = ml.ml_sub(ml.ml_mtimes(SF, C), ml.ml_mtimes(C, Sf))
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_horzcat(finfP, finfM)))):
            if ml.ml_bool(ml.strcmp(form, 'odd')):
                if ml.ml_bool(ml.ml_not(ml.isempty(finfP))):
                    A = ml.ml_vertcat(A, ml.ml_times(ml.ml_sub(finfP, ml.ml_transpose(f)), ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(1j), ml.ml_transpose(z)), 2))))
                if ml.ml_bool(ml.ml_not(ml.isempty(finfM))):
                    A = ml.ml_vertcat(A, ml.ml_times(ml.ml_sub(finfM, ml.ml_transpose(f)), ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_pos(1j), ml.ml_transpose(z)), 2))))
            elif ml.ml_bool(ml.strcmp(form, 'even')):
                A = ml.ml_vertcat(A, ml.ml_sub(finfP, ml.ml_transpose(f)))
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, A, 0)
        V = _out_2
        w = ml.ml_get(V, ml.ML_COLON, m)
        r = (lambda f=f, form=form, w=w, z=z: (lambda zz: revaltrig(zz, z, f, w, form)))()
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, prztrig, z, f, w, form)
        pol = _out_0
        res = _out_1
        zer = _out_2
        return ml.ml_return_n(_nargout, r, pol, res, zer, z, f, w)

def aaatrig_autoZ(F: Any = _UNSET, form: Any = _UNSET, dom: Any = _UNSET, tol: Any = _UNSET, mmax: Any = _UNSET, cleanup_flag: Any = _UNSET, cleanup_tol: Any = _UNSET, mmax_flag: Any = _UNSET, nlawson: Any = _UNSET) -> Any:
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
        Z = ml.ml_empty()
        Zrefined = ml.ml_empty()
        err = ml.ml_empty()
        isResolved = 0
        for n in ml.ml_iter(ml.ml_colon(5, 14)):
            Z = ml.ml_transpose(ml.linspace(ml.ml_add(ml.ml_get(dom, 1), ml.ml_mtimes(1.37e-7, ml.diff(dom))), ml.ml_get(dom, 2), ml.ml_add(2, ml.ml_mpower(2, n))))
            Z = ml.ml_set_cow(Z, ml.ml_empty(), ml.ml_end(Z, 0, 1))
            _out_0, _out_1, _out_2, _out_3, _out_4, _out_5, _out_6, _out_7 = ml.ml_call_nargout(8, aaatrig, F, Z, form, 'tol', tol, 'mmax', mmax, 'cleanup', cleanup_flag, 'cleanuptol', cleanup_tol, 'lawson', nlawson)
            r = _out_0
            pol = _out_1
            res = _out_2
            zer = _out_3
            zj = _out_4
            fj = _out_5
            wj = _out_6
            errvec = _out_7
            reltol = ml.ml_mtimes(tol, ml.norm(ml.ml_get(F, Z), ml.inf))
            err = ml.ml_set_cow(err, ml.norm(ml.ml_sub(ml.ml_get(F, Z), ml.ml_get(r, Z)), ml.inf), 1, 1)
            Zrefined = ml.ml_transpose(ml.linspace(ml.ml_add(ml.ml_get(dom, 1), ml.ml_mtimes(1.37e-8, ml.diff(dom))), ml.ml_sub(ml.ml_get(dom, 2), ml.ml_mtimes(3.08e-9, ml.diff(dom))), ml.ml_add(1, ml.round(ml.ml_mtimes(1.5, ml.ml_add(1, ml.ml_mpower(2, ml.ml_add(n, 1))))))))
            Zrefined = ml.ml_set_cow(Zrefined, ml.ml_empty(), ml.ml_end(Zrefined, 0, 1))
            err = ml.ml_set_cow(err, ml.norm(ml.ml_sub(ml.ml_get(F, Zrefined), ml.ml_get(r, Zrefined)), ml.inf), 2, 1)
            if ml.ml_bool(ml.all(ml.ml_lt(err, reltol))):
                xeval = ml.ml_vertcat(ml.ml_neg(0.357998918959666), 0.036785641195074)
                xeval = ml.ml_add(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(ml.ml_get(dom, 2), ml.ml_get(dom, 1)), 2), xeval), ml.ml_mrdivide(ml.ml_add(ml.ml_get(dom, 2), ml.ml_get(dom, 1)), 2))
                if ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, xeval), ml.ml_get(r, xeval)), ml.inf), reltol)):
                    isResolved = 1
                    break
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(isResolved, 0)) and ml.ml_bool(ml.ml_not(mmax_flag)))):
            ml.warning('CHEBFUN:aaatrig:notResolved', 'Function not resolved using %d pts.', ml.length(Z))
        return ml.ml_return_n(_nargout, r, pol, res, zer, zj, fj, wj, errvec)

def str2op(op: Any = _UNSET) -> Any:
    sop = ml.str2num(op)
    if ml.ml_bool(ml.ml_not(ml.isempty(sop))):
        op = sop
    else:
        depVar = ml.symvar(op)
        if ml.ml_bool(ml.ml_ne(ml.numel(depVar), 1)):
            ml.error('CHEBFUN:CHEBFUN:str2op:indepvars', 'Incorrect number of independent variables in string input.')
        op = ml.eval(ml.ml_horzcat('@(', ml.ml_cell_get(depVar, ml.ML_COLON), ')', op))
    return op
