"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/minres.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def minres(L: Any = _UNSET, f: Any = _UNSET, tol: Any = _UNSET, maxit: Any = _UNSET, R1: Any = _UNSET, R2: Any = _UNSET, u0: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (L, f, tol, maxit, R1, R2, u0) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        u = ml.ml_empty()
        flag = ml.ml_empty()
        relres = ml.ml_empty()
        iter = ml.ml_empty()
        resvec = ml.ml_empty()
        A = ml.ml_empty()
        if ml.ml_bool(ml.ml_not(ml.all(ml.ml_dispatch('islinear', L)))):
            ml.error('CHEBFUN:CHEBOP:pcg:nonlinear', 'MINRES supports only linear CHEBOP instances.')
        LinearOp = linop(L)
        if ml.ml_bool(ml.ml_ne(ml.ml_getfield(LinearOp, 'diffOrder'), 2)):
            ml.error('CHEBFUN:CHEBOP:pcg:DiffOrder', 'MINRES supports only second-order ODEs.')
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            ml.error(message('chebop:minres:NotEnoughInputs'))
        n2f = ml.norm(f, 2)
        n = ml.length(f)
        dom = domain(f)
        if ml.ml_bool(ml.isa(L, 'chebop')):
            if ml.ml_bool(ml.isempty(ml.ml_getfield(L, 'lbc'))):
                left_bc = 0
            else:
                left_bc = ml.ml_getfield(L, 'lbcShow')
                if ml.ml_bool(ml.ml_not(ml.isa(left_bc, 'double'))):
                    ml.error('CHEBFUN:CHEBOP:pcg:leftbc', 'Currently, we require Dirichlet boundary conditions. Please supply N.lbc = double.')
            if ml.ml_bool(ml.isempty(ml.ml_getfield(L, 'rbc'))):
                right_bc = 0
            else:
                right_bc = ml.ml_getfield(L, 'rbcShow')
                if ml.ml_bool(ml.ml_not(ml.isa(right_bc, 'double'))):
                    ml.error('CHEBFUN:CHEBOP:pcg:rightbc', 'Currently, we require Dirichlet boundary conditions. Please supply N.rbc = double.')
            L = ml.ml_getfield(L, 'op')
        elif ml.ml_bool(ml.isa(L, 'function_handle')):
            left_bc = 0
            right_bc = 0
        else:
            ml.error(message('chebop:pcg:DiffOperatorIllDefined'))
        if ml.ml_bool(ml.ml_eq(ml.nargin(L), 1)):
            L = (lambda L=L: (lambda x, u: ml.ml_get(L, u)))()
        elif ml.ml_bool(ml.ml_ne(ml.nargin(L), 2)):
            ml.error(message('chebop:pcg:DiffOpNargin'))
        x = chebfun((lambda x: x))
        c = ml.ml_get(L, x, ml.ml_add(1, ml.ml_mtimes(0, x)))
        a = ml.ml_add(ml.ml_sub(ml.ml_neg(ml.ml_get(L, x, ml.ml_mrdivide(ml.ml_power(x, 2), 2))), ml.ml_times(ml.ml_add(ml.ml_neg(ml.ml_get(L, x, x)), ml.ml_times(c, x)), x)), ml.ml_times(c, ml.ml_mrdivide(ml.ml_power(x, 2), 2)))
        L = (lambda a=a, c=c: (lambda v: ml.ml_add(ml.ml_neg(ml.diff(ml.ml_times(a, ml.diff(v)))), ml.ml_times(c, v))))()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(tol)))):
            tol = ml.ml_getfield(cheboppref(), 'bvpTol')
        warned = 0
        if ml.ml_bool(ml.ml_le(tol, ml.eps)):
            ml.warning(message('chebop:pcg:tooSmallTolerance'))
            warned = 1
            tol = ml.eps
        elif ml.ml_bool(ml.ml_ge(tol, 1)):
            ml.warning(message('chebop:pcg:tooBigTolerance'))
            warned = 1
            tol = ml.ml_sub(1, ml.eps)
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 4)) or ml.ml_bool(ml.isempty(maxit)))):
            maxit = ml.ml_getfield(cheboppref(), 'maxIter')
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 5)) or ml.ml_bool(ml.isempty(R1)))):
            R1 = (lambda u: ml.cumsum(u))
        else:
            ml.error(message('chebop:pcg:OnlyDefaultPreconditionerAllowed'))
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 6)) or ml.ml_bool(ml.isempty(R2)))):
            R2 = (lambda u: ml.ml_sub(ml.sum(u), ml.cumsum(u)))
        else:
            ml.error(message('chebop:pcg:OnlyDefaultPreconditionerAllowed'))
        Pi = (lambda g: ml.ml_sub(g, ml.mean(g)))
        x = chebfun((lambda x: x), dom)
        T = (lambda L=L, Pi=Pi, R1=R1, R2=R2: (lambda v: ml.ml_get(Pi, ml.ml_get(R2, ml.ml_get(L, ml.ml_get(R1, v))))))()
        if ml.ml_bool((ml.ml_bool(ml.ml_ge(_nargin, 7)) and ml.ml_bool(ml.ml_not(ml.isempty(u0))))):
            if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', f, u0))):
                ml.error(message('chebop:pcg:WrongInitGuessDomain'))
            else:
                u = u0
            Tu = ml.ml_get(T, u)
        else:
            u = ml.ml_mtimes(0, f)
            Tu = u
        if ml.ml_bool(ml.ml_gt(_nargin, 7)):
            ml.error(message('chebop:minres:TooManyInputs'))
        R2f = ml.ml_get(R2, f)
        PiR2f = ml.ml_get(Pi, R2f)
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_sub(R2f, PiR2f)), tol)) or ml.ml_bool(ml.ml_gt(ml.norm(left_bc), tol)))) or ml.ml_bool(ml.ml_gt(ml.norm(right_bc), tol)))):
            basis = ml.ml_power(x, ml.ml_colon(0, 4))
            A = ml.zeros(4, ml.size(basis, 2))
            for jj in ml.ml_iter(ml.ml_colon(1, ml.size(basis, 2))):
                A = ml.ml_set_cow(A, ml.feval(ml.ml_get(R1, ml.ml_get(R2, ml.ml_get(L, ml.ml_get(basis, ml.ML_COLON, jj)))), ml.ml_ctranspose(ml.ml_get(dom, ml.ml_horzcat(1, ml.length(dom))))), ml.ml_colon(1, 2), jj)
                A = ml.ml_set_cow(A, ml.feval(ml.ml_get(basis, ml.ML_COLON, jj), ml.ml_ctranspose(ml.ml_get(dom, ml.ml_horzcat(1, ml.length(dom))))), ml.ml_colon(3, 4), jj)
            b = ml.ml_vertcat(ml.feval(ml.ml_get(R1, R2f), ml.ml_ctranspose(ml.ml_get(dom, ml.ml_horzcat(1, ml.length(dom))))), left_bc, right_bc)
            ml.warning('off', 'all')
            z = ml.ml_mtimes(basis, ml.ml_mldivide(A, b))
            ml.warning('on', 'all')
            g = ml.ml_get(Pi, ml.ml_sub(R2f, ml.ml_get(R2, ml.ml_get(L, z))))
        else:
            g = PiR2f
            z = ml.ml_mtimes(0, f)
        flag = 1
        iter = 0
        umin = u
        imin = 0
        tolg = ml.ml_mtimes(tol, ml.ml_dispatch('normest', g))
        r = ml.ml_sub(g, Tu)
        normr = ml.norm(r, 2)
        normr_act = normr
        if ml.ml_bool(ml.ml_le(normr, tolg)):
            flag = 0
            relres = ml.ml_mrdivide(normr, n2f)
            resvec = normr
            u = ml.ml_get(R1, ml.ml_get(Pi, u))
            return ml.ml_return_n(_nargout, u, flag, relres, iter, resvec)
        resvec = ml.zeros(ml.ml_add(maxit, 1), 1)
        resvec = ml.ml_set_cow(resvec, normr, 1)
        normrmin = normr
        vold = r
        v = vold
        beta1 = ml.ml_dispatch('innerProduct', vold, v)
        if ml.ml_bool(ml.ml_le(beta1, 0)):
            flag = 5
            relres = ml.ml_mrdivide(normr, n2b)
            resvec = ml.ml_get(resvec, 1)
            u = ml.ml_get(R1, ml.ml_get(Pi, u))
            return ml.ml_return_n(_nargout, u, flag, relres, iter, resvec)
        beta1 = ml.sqrt(beta1)
        snprod = beta1
        vv = ml.ml_mrdivide(v, beta1)
        v = ml.ml_get(T, vv)
        Amvv = v
        alpha = ml.ml_dispatch('innerProduct', vv, v)
        v = ml.ml_sub(v, ml.ml_mtimes(ml.ml_mrdivide(alpha, beta1), vold))
        numer = ml.ml_dispatch('innerProduct', vv, v)
        denom = ml.ml_dispatch('innerProduct', vv, vv)
        v = ml.ml_sub(v, ml.ml_mtimes(ml.ml_mrdivide(numer, denom), vv))
        volder = vold
        vold = v
        betaold = beta1
        beta = ml.ml_dispatch('innerProduct', v, v)
        if ml.ml_bool(ml.ml_lt(beta, 0)):
            flag = 5
            relres = ml.ml_mrdivide(normr, n2b)
            resvec = ml.ml_get(resvec, 1)
            u = ml.ml_get(R1, ml.ml_get(Pi, u))
            return ml.ml_return_n(_nargout, u, flag, relres, iter, resvec)
        iter = 1
        beta = ml.sqrt(beta)
        gammabar = alpha
        epsilon = 0
        deltabar = beta
        gamma = ml.sqrt(ml.ml_add(ml.ml_mpower(gammabar, 2), ml.ml_mpower(beta, 2)))
        mold = chebfun('0')
        Amold = mold
        m = ml.ml_mrdivide(vv, gamma)
        Am = ml.ml_mrdivide(Amvv, gamma)
        cs = ml.ml_mrdivide(gammabar, gamma)
        sn = ml.ml_mrdivide(beta, gamma)
        u = ml.ml_add(u, ml.ml_mtimes(ml.ml_mtimes(snprod, cs), m))
        snprod = ml.ml_mtimes(snprod, sn)
        normr = ml.abs(snprod)
        resvec = ml.ml_set_cow(resvec, normr, 2, 1)
        if ml.ml_bool(ml.ml_le(normr, tolg)):
            flag = 0
            relres = ml.ml_mrdivide(normr, n2f)
            resvec = ml.ml_get(resvec, ml.ml_colon(1, 2))
            u = ml.ml_get(R1, ml.ml_get(Pi, u))
            return ml.ml_return_n(_nargout, u, flag, relres, iter, resvec)
        stag = 0
        moresteps = 0
        maxmsteps = ml.min(ml.ml_horzcat(ml.floor(ml.ml_mrdivide(n, 50)), 5, ml.ml_sub(n, maxit)))
        maxstagsteps = 3
        for ii in ml.ml_iter(ml.ml_colon(2, maxit)):
            vv = ml.ml_mtimes(v, ml.ml_mrdivide(1, beta))
            v = ml.ml_get(T, vv)
            Amolder = Amold
            Amold = Am
            Am = v
            v = ml.ml_sub(v, ml.ml_mtimes(ml.ml_mrdivide(beta, betaold), volder))
            alpha = ml.ml_dispatch('innerProduct', vv, v)
            v = ml.ml_sub(v, ml.ml_mtimes(ml.ml_mrdivide(alpha, beta), vold))
            volder = vold
            vold = v
            betaold = beta
            beta = ml.ml_dispatch('innerProduct', v, v)
            if ml.ml_bool(ml.ml_lt(beta, 0)):
                flag = 5
                break
            beta = ml.sqrt(beta)
            delta = ml.ml_add(ml.ml_mtimes(cs, deltabar), ml.ml_mtimes(sn, alpha))
            molder = mold
            mold = m
            m = ml.ml_sub(ml.ml_sub(vv, ml.ml_mtimes(delta, mold)), ml.ml_mtimes(epsilon, molder))
            Am = ml.ml_sub(ml.ml_sub(Am, ml.ml_mtimes(delta, Amold)), ml.ml_mtimes(epsilon, Amolder))
            gammabar = ml.ml_sub(ml.ml_mtimes(sn, deltabar), ml.ml_mtimes(cs, alpha))
            epsilon = ml.ml_mtimes(sn, beta)
            deltabar = ml.ml_mtimes(ml.ml_neg(cs), beta)
            gamma = ml.sqrt(ml.ml_add(ml.ml_mpower(gammabar, 2), ml.ml_mpower(beta, 2)))
            m = ml.ml_mrdivide(m, gamma)
            Am = ml.ml_mrdivide(Am, gamma)
            cs = ml.ml_mrdivide(gammabar, gamma)
            sn = ml.ml_mrdivide(beta, gamma)
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.ml_mtimes(snprod, cs), 0)) or ml.ml_bool(ml.ml_lt(ml.ml_mtimes(ml.abs(ml.ml_mtimes(snprod, cs)), ml.norm(m)), ml.ml_mtimes(ml.eps, ml.norm(u)))))):
                stag = ml.ml_add(stag, 1)
            else:
                stag = 0
            u = ml.ml_add(u, ml.ml_mtimes(ml.ml_mtimes(snprod, cs), m))
            snprod = ml.ml_mtimes(snprod, sn)
            normr = ml.abs(snprod)
            resvec = ml.ml_set_cow(resvec, normr, ml.ml_add(ii, 1), 1)
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_le(normr, tolg)) or ml.ml_bool(ml.ml_ge(stag, maxstagsteps)))) or ml.ml_bool(moresteps))):
                r = ml.ml_sub(g, ml.ml_get(T, u))
                normr_act = ml.norm(r)
                resvec = ml.ml_set_cow(resvec, normr_act, ml.ml_add(ii, 1), 1)
                if ml.ml_bool(ml.ml_le(normr_act, tolg)):
                    flag = 0
                    iter = ii
                    break
                else:
                    if ml.ml_bool((ml.ml_bool(ml.ml_ge(stag, maxstagsteps)) and ml.ml_bool(ml.ml_eq(moresteps, 0)))):
                        stag = 0
                    moresteps = ml.ml_add(moresteps, 1)
                    if ml.ml_bool(ml.ml_ge(moresteps, maxmsteps)):
                        if ml.ml_bool(ml.ml_not(warned)):
                            ml.warning('tooSmallTolerance')
                        flag = 3
                        iter = ii
                        break
            if ml.ml_bool(ml.ml_lt(normr, normrmin)):
                normrmin = normr
                umin = u
                imin = ii
            if ml.ml_bool(ml.ml_ge(stag, maxstagsteps)):
                flag = 3
                break
        if ml.ml_bool(ml.isempty(ii)):
            ii = 1
        if ml.ml_bool(ml.ml_eq(flag, 0)):
            relres = ml.ml_mrdivide(normr_act, n2f)
        else:
            r_comp = ml.ml_sub(g, ml.ml_get(T, u))
            if ml.ml_bool(ml.ml_le(ml.norm(r_comp), normr_act)):
                u = umin
                iter = imin
                relres = ml.ml_mrdivide(ml.norm(r_comp), n2f)
            else:
                iter = ii
                relres = ml.ml_mrdivide(normr_act, n2f)
        u = ml.ml_add(ml.ml_get(R1, u), z)
        if ml.ml_bool((ml.ml_bool(ml.ml_le(flag, 1)) or ml.ml_bool(ml.ml_eq(flag, 3)))):
            resvec = ml.ml_get(resvec, ml.ml_colon(1, ml.ml_add(ii, 1)))
        else:
            resvec = ml.ml_get(resvec, ml.ml_colon(1, ii))
        return ml.ml_return_n(_nargout, u, flag, relres, iter, resvec)
