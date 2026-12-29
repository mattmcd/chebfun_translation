"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/gmres.m via matlab-backends (NumPy)."""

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

def gmres(L: Any = _UNSET, f: Any = _UNSET, restart: Any = _UNSET, tol: Any = _UNSET, maxit: Any = _UNSET, R1: Any = _UNSET, R2: Any = _UNSET, u0: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (L, f, restart, tol, maxit, R1, R2, u0) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        u = ml.ml_empty()
        flag = ml.ml_empty()
        relres = ml.ml_empty()
        iter = ml.ml_empty()
        resvec = ml.ml_empty()
        A = ml.ml_empty()
        H = ml.ml_empty()
        Q = ml.ml_empty()
        QTb = ml.ml_empty()
        if ml.ml_bool(ml.ml_not(ml.all(ml.ml_dispatch('islinear', L)))):
            ml.error('CHEBFUN:CHEBOP:pcg:nonlinear', 'GMRES supports only linear CHEBOP instances.')
        LinearOp = linop(L)
        if ml.ml_bool(ml.ml_ne(ml.ml_getfield(LinearOp, 'diffOrder'), 2)):
            ml.error('CHEBFUN:CHEBOP:pcg:DiffOrder', 'GMRES supports only second-order ODEs.')
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            ml.error(message('chebop:gmres:NotEnoughInputs'))
        n2f = ml.norm(f, 2)
        dom = domain(f)
        if ml.ml_bool(ml.isa(L, 'chebop')):
            if ml.ml_bool(ml.isempty(ml.ml_getfield(L, 'lbc'))):
                left_bc = 0
            else:
                left_bc = ml.ml_getfield(L, 'lbcShow')
                if ml.ml_bool(ml.ml_not(ml.isa(left_bc, 'double'))):
                    ml.error('CHEBFUN:CHEBOP:pcg:leftbc', 'GMRES only supports Dirichlet boundary conditions. Please supply N.lbc = double.')
            if ml.ml_bool(ml.isempty(ml.ml_getfield(L, 'rbc'))):
                right_bc = 0
            else:
                right_bc = ml.ml_getfield(L, 'rbcShow')
                if ml.ml_bool(ml.ml_not(ml.isa(right_bc, 'double'))):
                    ml.error('CHEBFUN:CHEBOP:pcg:rightbc', 'GMRES only supports Dirichlet boundary conditions. Please supply N.lbc = double.')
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
        x = chebfun((lambda x: x), dom)
        c = ml.ml_get(L, x, ml.ml_add(1, ml.ml_mtimes(0, x)))
        bminusa = ml.ml_sub(ml.ml_get(L, x, x), ml.ml_times(c, x))
        a = ml.ml_add(ml.ml_add(ml.ml_neg(ml.ml_get(L, x, ml.ml_mrdivide(ml.ml_power(x, 2), 2))), ml.ml_times(bminusa, x)), ml.ml_mrdivide(ml.ml_times(c, ml.ml_power(x, 2)), 2))
        b = ml.ml_add(bminusa, ml.diff(a))
        L = (lambda a=a, b=b, c=c: (lambda v: ml.ml_add(ml.ml_add(ml.ml_neg(ml.diff(ml.ml_times(a, ml.diff(v)))), ml.ml_times(b, ml.diff(v))), ml.ml_times(c, v))))()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(restart)))):
            restarted = ml.false
        else:
            restarted = ml.true
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 4)) or ml.ml_bool(ml.isempty(tol)))):
            tol = ml.ml_getfield(cheboppref(), 'bvpTol')
        warned = 0
        if ml.ml_bool(ml.ml_lt(tol, ml.eps)):
            ml.warning(message('chebop:gmres:tooSmallTolerance'))
            warned = 1
            tol = ml.eps
        elif ml.ml_bool(ml.ml_ge(tol, 1)):
            ml.warning(message('chebop:gmres:tooBigTolerance'))
            warned = 1
            tol = ml.ml_sub(1, ml.eps)
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 5)) or ml.ml_bool(ml.isempty(maxit)))):
            maxit = ml.ml_getfield(cheboppref(), 'maxIter')
        if ml.ml_bool(restarted):
            outer = maxit
            inner = restart
        else:
            outer = 1
            inner = maxit
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 6)) or ml.ml_bool(ml.isempty(R1)))):
            R1 = (lambda u: ml.cumsum(u))
        else:
            ml.error(message('chebop:gmres:OnlyDefaultPreconditionerAllowed'))
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 7)) or ml.ml_bool(ml.isempty(R2)))):
            R2 = (lambda u: ml.ml_sub(ml.sum(u), ml.cumsum(u)))
        else:
            ml.error(message('chebop:gmres:OnlyDefaultPreconditionerAllowed'))
        Pi = (lambda g: ml.ml_sub(g, ml.mean(g)))
        T = (lambda L=L, Pi=Pi, R1=R1, R2=R2: (lambda v: ml.ml_get(Pi, ml.ml_get(R2, ml.ml_get(L, ml.ml_get(R1, v))))))()
        if ml.ml_bool((ml.ml_bool(ml.ml_ge(_nargin, 8)) and ml.ml_bool(ml.ml_not(ml.isempty(u0))))):
            if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', f, u0))):
                ml.error(message('chebop:pcg:WrongInitGuessDomain'))
            else:
                u = u0
            Tu = ml.ml_get(T, u)
        else:
            u = ml.ml_mtimes(0, f)
            Tu = u
        if ml.ml_bool(ml.ml_gt(_nargin, 8)):
            ml.error(message('chebop:gmres:TooManyInputs'))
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
        umin = u
        imin = 0
        jmin = 0
        tolg = ml.ml_mtimes(tol, ml.norm(g))
        stag = 0
        moresteps = 0
        maxmsteps = 5
        maxstagsteps = 3
        minupdated = 0
        r = ml.ml_sub(g, Tu)
        normr = ml.norm(r, 2)
        normr_act = normr
        if ml.ml_bool(ml.ml_le(normr, tolg)):
            flag = 0
            relres = ml.ml_mrdivide(normr, n2f)
            resvec = normr
            u = ml.ml_add(ml.ml_get(R1, ml.ml_get(Pi, u)), z)
            return ml.ml_return_n(_nargout, u, flag, relres, iter, resvec)
        normr = ml.norm(r)
        n2g = ml.norm(g)
        tolg = ml.ml_mtimes(tol, n2g)
        if ml.ml_bool(ml.ml_le(normr, tolg)):
            flag = 0
            relres = ml.ml_mrdivide(normr, n2g)
            iter = ml.ml_horzcat(0, 0)
            resvec = n2g
            return ml.ml_return_n(_nargout, u, flag, relres, iter, resvec)
        resvec = ml.zeros(ml.ml_add(ml.ml_mtimes(inner, outer), 1), 1)
        resvec = ml.ml_set_cow(resvec, normr, 1)
        normrmin = normr
        R = ml.zeros(inner, inner)
        for outiter in ml.ml_iter(ml.ml_colon(1, outer)):
            H = ml.ml_empty()
            QTb = ml.norm(r)
            Q = ml.ml_mrdivide(r, QTb)
            for initer in ml.ml_iter(ml.ml_colon(1, inner)):
                q = ml.ml_get(Q, ml.ML_COLON, initer)
                v = ml.ml_get(T, q)
                for k in ml.ml_iter(ml.ml_colon(1, initer)):
                    H = ml.ml_set_cow(H, ml.ml_mtimes(ml.ml_ctranspose(ml.ml_get(Q, ml.ML_COLON, k)), v), k, initer)
                    v = ml.ml_sub(v, ml.ml_mtimes(ml.ml_get(H, k, initer), ml.ml_get(Q, ml.ML_COLON, k)))
                H = ml.ml_set_cow(H, ml.norm(v), ml.ml_add(initer, 1), initer)
                QTb = ml.ml_set_cow(QTb, 0, ml.ml_add(initer, 1), 1)
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, H)
                P = _out_0
                R = _out_1
                Q = ml.ml_set_cow(Q, ml.ml_mrdivide(v, ml.ml_get(H, ml.ml_add(initer, 1), initer)), ml.ML_COLON, ml.ml_add(initer, 1))
                normr = ml.abs(ml.ml_mtimes(ml.ml_get(P, 1, ml.ml_add(initer, 1)), ml.ml_get(QTb, 1)))
                resvec = ml.ml_set_cow(resvec, normr, ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_sub(outiter, 1), inner), initer), 1))
                normr_act = normr
                if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_le(normr, tolg)) or ml.ml_bool(ml.ml_ge(stag, maxstagsteps)))) or ml.ml_bool(moresteps))):
                    y = ml.ml_mldivide(ml.ml_get(R, ml.ml_colon(1, initer), ml.ml_colon(1, initer)), ml.ml_mtimes(ml.ml_ctranspose(ml.ml_get(P, ml.ML_COLON, ml.ml_colon(1, initer))), QTb))
                    additive = ml.ml_mtimes(ml.ml_get(Q, ml.ML_COLON, ml.ml_colon(1, initer)), y)
                    if ml.ml_bool(ml.ml_lt(ml.norm(additive), ml.ml_mtimes(ml.eps, ml.norm(u)))):
                        stag = ml.ml_add(stag, 1)
                    else:
                        stag = 0
                    um = ml.ml_add(u, additive)
                    r = ml.ml_sub(g, ml.ml_get(T, um))
                    normr_act = ml.norm(r)
                    resvec = ml.ml_set_cow(resvec, normr_act, ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_sub(outiter, 1), inner), initer), 1))
                    if ml.ml_bool(ml.ml_le(normr_act, normrmin)):
                        normrmin = normr_act
                        imin = outiter
                        jmin = initer
                        umin = um
                        minupdated = 1
                    if ml.ml_bool(ml.ml_le(normr_act, tolg)):
                        u = um
                        flag = 0
                        iter = ml.ml_horzcat(outiter, initer)
                        break
                    else:
                        if ml.ml_bool((ml.ml_bool(ml.ml_ge(stag, maxstagsteps)) and ml.ml_bool(ml.ml_eq(moresteps, 0)))):
                            stag = 0
                        moresteps = ml.ml_add(moresteps, 1)
                        if ml.ml_bool(ml.ml_ge(moresteps, maxmsteps)):
                            if ml.ml_bool(ml.ml_not(warned)):
                                ml.warning(message('chebop:gmres:tooSmallTolerance'))
                            flag = 3
                            iter = ml.ml_horzcat(outiter, initer)
                            break
                if ml.ml_bool(ml.ml_le(normr_act, normrmin)):
                    normrmin = normr_act
                    imin = outiter
                    jmin = initer
                    minupdated = 1
                if ml.ml_bool(ml.ml_ge(stag, maxstagsteps)):
                    flag = 3
                    break
            if ml.ml_bool(ml.ml_ne(flag, 0)):
                if ml.ml_bool(minupdated):
                    idx = jmin
                else:
                    idx = initer
                y = ml.ml_mldivide(ml.ml_get(R, ml.ml_colon(1, idx), ml.ml_colon(1, idx)), ml.ml_mtimes(ml.ml_ctranspose(ml.ml_get(P, ml.ML_COLON, ml.ml_colon(1, idx))), QTb))
                additive = ml.ml_mtimes(ml.ml_get(Q, ml.ML_COLON, ml.ml_colon(1, idx)), y)
                u = ml.ml_add(u, additive)
                umin = u
                r = ml.ml_sub(g, ml.ml_get(T, u))
                normr_act = ml.norm(r)
            if ml.ml_bool(ml.ml_le(normr_act, normrmin)):
                umin = u
                normrmin = normr_act
                imin = outiter
                jmin = initer
            if ml.ml_bool(ml.ml_eq(flag, 3)):
                break
            if ml.ml_bool(ml.ml_le(normr_act, tolg)):
                flag = 0
                iter = ml.ml_horzcat(outiter, initer)
                break
            minupdated = 0
        if ml.ml_bool(ml.ml_eq(flag, 0)):
            relres = ml.ml_mrdivide(normr_act, n2g)
        else:
            u = umin
            iter = ml.ml_horzcat(imin, jmin)
            relres = ml.ml_mrdivide(normr_act, n2g)
        u = ml.ml_add(ml.ml_get(R1, u), z)
        resvec = ml.ml_get(resvec, ml.ml_colon(1, ml.ml_add(ml.ml_add(ml.ml_mtimes(ml.ml_sub(outiter, 1), inner), initer), 1)))
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(flag, 2)) and ml.ml_bool(ml.ml_ne(initer, 0)))):
            resvec = ml.ml_set_cow(resvec, ml.ml_empty(), ml.ml_end(resvec, 0, 1))
        return ml.ml_return_n(_nargout, u, flag, relres, iter, resvec)
