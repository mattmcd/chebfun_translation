"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/chebpade.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebpade(F: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (F, m, n) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.ml_eq(_nargin, 2)):
            M = ml.ml_neg(1)
            type = 'clenshawlord'
            n = 0
        elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
            M = ml.ml_neg(1)
            type = 'clenshawlord'
            if ml.ml_bool(ml.ml_not(ml.isnumeric(n))):
                n = 0
        elif ml.ml_bool(ml.ml_eq(_nargin, 4)):
            if ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 1))):
                M = ml.ml_cell_get(varargin, 1)
                type = 'clenshawlord'
            elif ml.ml_bool(ml.ischar(ml.ml_cell_get(varargin, 1))):
                M = ml.ml_neg(1)
                type = ml.ml_cell_get(varargin, 1)
                if ml.ml_bool(ml.ml_not((ml.ml_bool(ml.strcmpi(type, 'clenshawlord')) or ml.ml_bool(ml.strcmpi(type, 'maehly'))))):
                    ml.error('CHEBFUN:CHEBFUN:chebpade:inputParameters', 'Unrecognized sequence of input parameters.')
        elif ml.ml_bool(ml.ml_eq(_nargin, 5)):
            if ml.ml_bool((ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 1))) and ml.ml_bool(ml.ischar(ml.ml_cell_get(varargin, 2))))):
                M = ml.ml_cell_get(varargin, 1)
                type = ml.ml_cell_get(varargin, 2)
            elif ml.ml_bool((ml.ml_bool(ml.ischar(ml.ml_cell_get(varargin, 1))) and ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 2))))):
                M = ml.ml_cell_get(varargin, 2)
                type = ml.ml_cell_get(varargin, 1)
            else:
                ml.error('CHEBFUN:CHEBFUN:chebpade:inputParameters', 'Unrecognized sequence of input parameters.')
        else:
            ml.error('CHEBFUN:CHEBFUN:chebpade:tooManyArgs', 'Too many arguments.')
        if ml.ml_bool(ml.ml_dispatch('issing', F)):
            ml.error('CHEBFUN:chebpade:singularFunction', 'CHEBPADE does not currently support functions with singularities.')
        if ml.ml_bool(ml.strcmp(type, 'clenshawlord')):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpadeClenshawLord, F, m, n, M)
            p = _out_0
            q = _out_1
            r_handle = _out_2
        elif ml.ml_bool(ml.strcmp(type, 'maehly')):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpadeMaehly, F, m, n)
            p = _out_0
            q = _out_1
            r_handle = _out_2
        else:
            ml.error('CHEBFUN:CHEBFUN:chebpade:type', "Approximation type must be either 'clenshawlord' or 'maehly'.")
        if ml.ml_bool(ml.ml_getfield(F, 'isTransposed')):
            p = ml.ml_transpose(p)
            q = ml.ml_transpose(q)
        outArgs = ml.ml_cell((p, q, r_handle))
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell_set(varargout, r_handle, 1)
        elif ml.ml_bool(ml.ml_le(_nargout, 3)):
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(ml.ml_nargout_count(_cell_idx), ml.ml_cell_get, outArgs, ml.ml_colon(1, _nargout)), _cell_idx)
        else:
            ml.error('CHEBFUN:CHEBFUN:chebpade:nargout', 'Incorrect number of output arguments.')
        return ml.ml_unpack_varargout(varargout, _nargout)

def chebpadeClenshawLord(F: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET, M: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        q = ml.ml_empty()
        r_handle = ml.ml_empty()
        D = ml.ml_empty()
        c = ml.ml_empty()
        pk = ml.ml_empty()
        qk = ml.ml_empty()
        l = ml.max(m, n)
        if ml.ml_bool(ml.ml_ge(M, 0)):
            F = chebfun((lambda F=F: (lambda x: ml.feval(F, x)))(), ml.ml_get(ml.ml_getfield(F, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(F, 'domain', False), 0, 1))), ml.ml_add(M, 1))
        elif ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_getfield(F, 'funs')), 1)):
            ml.error('CHEBFUN:CHEBFUN:chebpade:chebpadeClenshawLord:multipleFuns', ml.ml_horzcat('For a function with multiple funs, the number of coefficients ', 'to be considered should be specified.'))
        c = ml.chebcoeffs(F, ml.length(F))
        if ml.ml_bool(ml.ml_lt(ml.length(F), ml.ml_add(ml.ml_add(m, ml.ml_mtimes(2, n)), 1))):
            c = ml.ml_vertcat(c, ml.ml_mtimes(ml.eps, ml.randn(ml.ml_sub(ml.ml_add(ml.ml_add(m, ml.ml_mtimes(2, n)), 1), ml.length(F)), 1)))
        c = ml.ml_set_cow(c, ml.ml_mtimes(2, ml.ml_get(c, 1)), 1)
        top = ml.ml_get(c, ml.ml_add(ml.abs(ml.ml_colon(ml.ml_add(ml.ml_sub(m, n), 1), m)), 1))
        bot = ml.ml_get(c, ml.ml_add(ml.ml_colon(m, ml.ml_sub(ml.ml_add(m, n), 1)), 1))
        rhs = ml.ml_get(c, ml.ml_add(ml.ml_colon(ml.ml_add(m, 1), ml.ml_add(m, n)), 1))
        beta = 1
        if ml.ml_bool(ml.ml_gt(n, 0)):
            beta = ml.flipud(ml.ml_vertcat(ml.ml_mldivide(ml.ml_neg(ml.hankel(top, bot)), rhs), 1))
        c = ml.ml_set_cow(c, ml.ml_mrdivide(ml.ml_get(c, 1), 2), 1)
        alpha = ml.conv(ml.ml_get(c, ml.ml_colon(1, ml.ml_add(l, 1))), beta)
        alpha = ml.ml_get(alpha, ml.ml_colon(1, ml.ml_add(l, 1)))
        beta = ml.ml_transpose(beta)
        pk = ml.zeros(ml.ml_add(m, 1), 1)
        D = ml.zeros(ml.ml_add(l, 1), ml.ml_add(l, 1))
        D = ml.ml_set_cow(D, ml.ml_times(ml.ml_get(alpha, ml.ML_COLON, ml.ones(ml.ml_add(n, 1), 1)), ml.ml_get(beta, ml.ones(ml.ml_add(l, 1), 1), ml.ML_COLON)), ml.ml_colon(1, ml.ml_add(l, 1)), ml.ml_colon(1, ml.ml_add(n, 1)))
        pk = ml.ml_set_cow(pk, ml.sum(ml.diag(D)), 1)
        for k in ml.ml_iter(ml.ml_colon(1, m)):
            pk = ml.ml_set_cow(pk, ml.sum(ml.ml_vertcat(ml.diag(D, k), ml.diag(D, ml.ml_neg(k)))), ml.ml_add(k, 1))
        qk = ml.zeros(ml.ml_add(n, 1), 1)
        for k in ml.ml_iter(ml.ml_colon(1, ml.ml_add(n, 1))):
            u = ml.ml_get(beta, ml.ml_colon(1, ml.ml_sub(ml.ml_add(n, 2), k)))
            v = ml.ml_get(beta, ml.ml_colon(k, ml.ml_end(beta, 0, 1)))
            qk = ml.ml_set_cow(qk, ml.ml_mtimes(u, ml.ml_transpose(v)), k)
        pk = ml.ml_mrdivide(pk, ml.ml_get(qk, 1))
        qk = ml.ml_mrdivide(ml.ml_mtimes(2, qk), ml.ml_get(qk, 1))
        qk = ml.ml_set_cow(qk, 1, 1)
        p = chebfun(pk, ml.ml_get(ml.ml_getfield(F, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(F, 'domain', False), 0, 1))), 'coeffs')
        q = chebfun(qk, ml.ml_get(ml.ml_getfield(F, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(F, 'domain', False), 0, 1))), 'coeffs')
        r_handle = (lambda p=p, q=q: (lambda x: ml.ml_rdivide(ml.feval(p, x), ml.feval(q, x))))()
        return ml.ml_return_n(_nargout, p, q, r_handle)

def chebpadeMaehly(F: Any = _UNSET, m: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        p = ml.ml_empty()
        q = ml.ml_empty()
        r_handle = ml.ml_empty()
        B = ml.ml_empty()
        tol = 1e-10
        a = ml.chebcoeffs(F, ml.length(F))
        if ml.ml_bool(ml.ml_lt(ml.length(F), ml.ml_add(ml.ml_add(m, ml.ml_mtimes(2, n)), 1))):
            ml.warning('CHEBFUN:CHEBFUN:chebpade:chebpadeMaehly:notEnoughCoeffs', ml.ml_horzcat('Not enough coefficients given for type [', ml.int2str(m), '/', ml.int2str(n), '] approximation.  Assuming remainder are noise.'))
            a = ml.ml_vertcat(a, ml.ml_mtimes(ml.eps, ml.randn(ml.ml_sub(ml.ml_add(ml.ml_add(m, ml.ml_mtimes(2, n)), 1), ml.length(F)), 1)))
        row = ml.ml_colon(1, n)
        col = ml.ml_transpose(ml.ml_colon(ml.ml_add(m, 1), ml.ml_add(m, n)))
        D = ml.ml_add(ml.ml_get(a, ml.ml_add(ml.ml_add(ml.ml_get(col, ml.ML_COLON, ml.ones(n, 1)), ml.ml_get(row, ml.ones(n, 1), ml.ML_COLON)), 1)), ml.ml_get(a, ml.ml_add(ml.abs(ml.ml_sub(ml.ml_get(col, ml.ML_COLON, ml.ones(n, 1)), ml.ml_get(row, ml.ones(n, 1), ml.ML_COLON))), 1)))
        if ml.ml_bool(ml.ml_gt(n, m)):
            D = ml.ml_add(D, ml.ml_mtimes(ml.ml_get(a, 1), ml.diag(ml.ones(ml.ml_sub(n, m), 1), m)))
        if ml.ml_bool(ml.ml_lt(ml.rank(D, tol), ml.min(ml.size(D)))):
            if ml.ml_bool(ml.ml_gt(m, 1)):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'chebpade', F, ml.ml_sub(m, 1), n, 'maehly')
                p = _out_0
                q = _out_1
                r_handle = _out_2
                ml.warning('CHEBFUN:CHEBFUN:chebpade:chebpadeMaehly:singularGoingLeft', ml.ml_horzcat('Singular matrix encountered. Computing [', ml.int2str(ml.ml_sub(m, 1)), '/', ml.int2str(n), '] approximant.'))
            elif ml.ml_bool(ml.ml_gt(n, 1)):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'chebpade', F, m, ml.ml_sub(n, 1), 'maehly')
                p = _out_0
                q = _out_1
                r_handle = _out_2
                ml.warning('CHEBFUN:CHEBFUN:chebpade:chebpadeMaehly:singularGoingUp', ml.ml_horzcat('Singular matrix encountered. Computing [', ml.int2str(m), '/', ml.int2str(ml.ml_sub(n, 1)), '] approximant.'))
            else:
                ml.error('CHEBFUN:CHEBFUN:chebpade:chepadeMaehly:singularFail', ml.ml_horzcat('Singular matrix encountered.  Cannot compute [1/1] ', 'approximation.'))
            return ml.ml_return_n(_nargout, p, q, r_handle)
        else:
            qk = ml.ml_vertcat(1, ml.ml_mldivide(ml.ml_neg(D), ml.ml_mtimes(2, ml.ml_get(a, ml.ml_colon(ml.ml_add(m, 2), ml.ml_add(ml.ml_add(m, n), 1))))))
        col = ml.ml_ctranspose(ml.ml_colon(1, m))
        B = ml.ml_add(ml.ml_get(a, ml.ml_add(ml.ml_add(ml.ml_get(col, ml.ML_COLON, ml.ones(n, 1)), ml.ml_get(row, ml.ones(m, 1), ml.ML_COLON)), 1)), ml.ml_get(a, ml.ml_add(ml.abs(ml.ml_sub(ml.ml_get(col, ml.ML_COLON, ml.ones(n, 1)), ml.ml_get(row, ml.ones(m, 1), ml.ML_COLON))), 1)))
        mask = ml.ml_colon(1, ml.ml_mtimes(ml.min(m, n), ml.ml_add(m, 1)), ml.ml_add(m, 1))
        B = ml.ml_set_cow(B, ml.ml_add(ml.ml_get(B, mask), ml.ml_get(a, 1)), mask)
        if ml.ml_bool(ml.ml_eq(m, 1)):
            B = ml.ml_transpose(B)
        B = ml.ml_vertcat(ml.ml_transpose(ml.ml_get(a, ml.ml_colon(2, ml.ml_add(n, 1)))), B)
        if ml.ml_bool(ml.isempty(B)):
            pk = ml.ml_mtimes(ml.ml_get(qk, 1), ml.ml_get(a, ml.ml_colon(1, ml.ml_add(m, 1))))
        else:
            pk = ml.ml_add(ml.ml_mtimes(ml.ml_mtimes(0.5, B), ml.ml_get(qk, ml.ml_colon(2, ml.ml_add(n, 1)))), ml.ml_mtimes(ml.ml_get(qk, 1), ml.ml_get(a, ml.ml_colon(1, ml.ml_add(m, 1)))))
        p = chebfun(pk, ml.ml_get(ml.ml_getfield(F, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(F, 'domain', False), 0, 1))), 'coeffs')
        q = chebfun(qk, ml.ml_get(ml.ml_getfield(F, 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(F, 'domain', False), 0, 1))), 'coeffs')
        r_handle = (lambda p=p, q=q: (lambda x: ml.ml_rdivide(ml.feval(p, x), ml.feval(q, x))))()
        return ml.ml_return_n(_nargout, p, q, r_handle)
