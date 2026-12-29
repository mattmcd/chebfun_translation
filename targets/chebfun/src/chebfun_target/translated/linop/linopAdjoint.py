"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/linopAdjoint.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def linopAdjoint(L: Any = _UNSET, bcType: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (L, bcType) if _a is not _UNSET])
        Lstar = ml.ml_empty()
        op = ml.ml_empty()
        bcOpL = ml.ml_empty()
        bcOpR = ml.ml_empty()
        bcOpM = ml.ml_empty()
        pref = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            ml.error('CHEBFUN:LINOP:linopAdjoint:inputs', 'LINOPADJOINT requires two inputs.')
        parseInputs(L, bcType)
        pref = chebfunpref()
        if ml.ml_bool(ml.strcmpi(bcType, 'periodic')):
            pref = ml.ml_setfield(pref, 'tech', trigtech)
        _out_0, _out_1 = ml.ml_call_nargout(2, adjointFormal, L, pref)
        Lstar = _out_0
        op = _out_1
        if ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.ml_getfield(L, 'diffOrder'))), 0)):
            bcOpL = ml.ml_empty()
            bcOpR = ml.ml_empty()
            bcOpM = ml.ml_empty()
            return ml.ml_return_n(_nargout, Lstar, op, bcOpL, bcOpR, bcOpM)
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, adjointBCs, L, bcType)
        Cstar = _out_0
        bcOpL = _out_1
        bcOpR = _out_2
        bcOpM = _out_3
        Lstar = ml.ml_setfield(Lstar, 'constraint', Cstar)
        return ml.ml_return_n(_nargout, Lstar, op, bcOpL, bcOpR, bcOpM)

def parseInputs(L: Any = _UNSET, bcType: Any = _UNSET) -> Any:
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, L)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_lt(ml.min(ml.min(ml.ml_getfield(L, 'diffOrder'))), 0)):
        ml.error('CHEBFUN:LINOP:adjoint:difforder', "LINOPADJOINT doesn't support integral operators for the moment.")
    elif ml.ml_bool(ml.ml_gt(ml.size(ml.ml_getfield(L, 'domain'), 2), 2)):
        ml.error('CHEBFUN:LINOP:adjoint:domain', "LINOPADJOINT doesn't support piecewise domains for the moment.")
    elif ml.ml_bool(ml.ml_not(ml.any(ml.strcmp(bcType, ml.ml_cell(('periodic', 'bvp', 'ivp', 'fvp')))))):
        ml.error('CHEBFUN:LINOP:adjoint:boundaryconditions', ml.ml_horzcat("LINOPADJOINT doesn't support this type of boundary conditions", 'for the moment.'))
    elif ml.ml_bool(ml.ml_ne(m, n)):
        ml.error('CHEBFUN:LINOP:adjoint:systems', "LINOPADJOINT doesn't support nonsquare systems at the moment.")
    elif ml.ml_bool((ml.ml_bool(ml.ml_gt(n, 1)) and ml.ml_bool(ml.any(ml.ml_ne(ml.diff(ml.max(ml.ml_getfield(L, 'diffOrder'))), 0))))):
        ml.error('CHEBFUN:LINOP:adjoint:systems', ml.ml_horzcat("LINOPADJOINT doesn't support systems with arbitrary ", 'differential order in each variable at the moment.'))
    return None

def adjointFormal(L: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (L, pref) if _a is not _UNSET])
        if L is not _UNSET:
            L = ml.ml_copy(L)
        Lstar = ml.ml_empty()
        op = ml.ml_empty()
        adjCoeffs = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            ml.error('CHEBFUN:LINOP:adjointFormal:inputs', 'LINOPADJOINT requires two inputs.')
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, L)
        nrows = _out_0
        ncols = _out_1
        op = ml.mat2cell(ml.zeros(ncols, nrows), ml.ones(1, ncols), ml.ones(1, nrows))
        Lstar = linop(op)
        for ii in ml.ml_iter(ml.ml_colon(1, nrows)):
            for jj in ml.ml_iter(ml.ml_colon(1, ncols)):
                if ml.ml_bool(ml.isa(ml.ml_cell_get(ml.ml_getfield(L, 'blocks', False), ii, jj), 'chebfun')):
                    b = ml.ml_cell_get(ml.ml_getfield(L, 'blocks', False), ii, jj)
                    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(L, 'blocks'), operatorBlock.mult(b, ml.ml_getfield(b, 'domain')), ii, jj)
                    L = ml.ml_setfield(L, 'blocks', _nested_tmp)
        dom = ml.ml_getfield(L, 'domain')
        Lstar = ml.ml_setfield(Lstar, 'domain', dom)
        op = ';'
        argstr = '@(x'
        for ii in ml.ml_iter(ml.ml_colon(1, ncols)):
            for jj in ml.ml_iter(ml.ml_colon(1, nrows)):
                B = ml.ml_cell_get(ml.ml_getfield(L, 'blocks', False), jj, ii)
                coeffs = ml.ml_dispatch('toCoeff', B, pref)
                dor = ml.ml_sub(ml.length(coeffs), 1)
                adjCoeffs = ml.ml_mtimes(0, coeffs)
                for k in ml.ml_iter(ml.ml_colon(0, dor)):
                    for l in ml.ml_iter(ml.ml_colon(0, k)):
                        adjCoeffs = ml.ml_set_cow(adjCoeffs, ml.ml_add(ml.ml_cell_get(adjCoeffs, ml.ml_sub(ml.ml_add(dor, 1), l)), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(1), k), ml.nchoosek(k, l)), ml.conj(ml.diff(ml.ml_cell_get(coeffs, ml.ml_sub(ml.ml_add(dor, 1), k)), ml.ml_sub(k, l))))), ml.ml_sub(ml.ml_add(dor, 1), l))
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(Lstar, 'blocks'), 0, ii, jj)
                Lstar = ml.ml_setfield(Lstar, 'blocks', _nested_tmp)
                M = (lambda dom=dom: (lambda f: operatorBlock.mult(f, dom)))()
                D = (lambda dom=dom: (lambda k: operatorBlock.diff(dom, k)))()
                for k in ml.ml_iter(ml.ml_colon(0, dor)):
                    varname = ml.ml_horzcat('a', ml.int2str(ii), ml.int2str(jj), '_', ml.int2str(k))
                    ml.eval(ml.ml_horzcat(varname, '= adjCoeffs{dor+1-k};'))
                    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(Lstar, 'blocks'), ml.ml_add(ml.ml_cell_get(ml.ml_getfield(Lstar, 'blocks', False), ii, jj), ml.ml_mtimes(ml.ml_get(M, ml.ml_cell_get(adjCoeffs, ml.ml_sub(ml.ml_add(dor, 1), k))), ml.ml_get(D, k))), ii, jj)
                    Lstar = ml.ml_setfield(Lstar, 'blocks', _nested_tmp)
                if ml.ml_bool(ml.ml_eq(nrows, 1)):
                    vstr = 'v'
                else:
                    vstr = ml.ml_horzcat('v', ml.int2str(jj))
                if ml.ml_bool(ml.ml_eq(ii, 1)):
                    argstr = ml.ml_horzcat(argstr, ',', vstr)
                Bop = ml.ml_empty()
                astr = ml.ml_horzcat('a', ml.int2str(ii), ml.int2str(jj))
                for k in ml.ml_iter(ml.ml_colon(0, dor)):
                    acur = ml.ml_horzcat(astr, '_', ml.int2str(k))
                    acheb = ml.eval(acur)
                    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.norm(acheb), 0)) and ml.ml_bool(ml.ml_eq(dor, 0)))):
                        acur = '+0*'
                    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.norm(acheb), 0)) and ml.ml_bool(ml.ml_gt(dor, 0)))):
                        acur = ml.ml_empty()
                    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(acheb), 1)) and ml.ml_bool(ml.ml_eq(ml.ml_get(acheb, 0), 1)))):
                        acur = '+'
                    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(acheb), 1)) and ml.ml_bool(ml.ml_eq(ml.ml_get(acheb, 0), ml.ml_neg(1))))):
                        acur = '-'
                    else:
                        acur = ml.ml_horzcat('+', acur, '.*')
                    if ml.ml_bool(ml.ml_not(ml.isempty(acur))):
                        if ml.ml_bool(ml.ml_eq(k, 0)):
                            Bop = ml.ml_horzcat(acur, vstr, Bop)
                        elif ml.ml_bool(ml.ml_eq(k, 1)):
                            Bop = ml.ml_horzcat(acur, 'diff(', vstr, ')', Bop)
                        else:
                            Bop = ml.ml_horzcat(acur, 'diff(', vstr, ',', ml.int2str(k), ')', Bop)
                if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(Bop))) and ml.ml_bool(ml.strcmp(ml.ml_get(op, ml.ml_end(op, 0, 1)), ';')))):
                    if ml.ml_bool(ml.strcmp(ml.ml_get(Bop, 1), '+')):
                        Bop = ml.ml_horzcat(' ', ml.ml_get(Bop, ml.ml_colon(2, ml.ml_end(Bop, 0, 1))))
                    elif ml.ml_bool(ml.strcmp(ml.ml_get(Bop, 1), '-')):
                        Bop = ml.ml_horzcat(' ', Bop)
                op = ml.ml_horzcat(op, Bop)
            if ml.ml_bool(ml.ml_lt(ii, ncols)):
                op = ml.ml_horzcat(op, ';')
        if ml.ml_bool(ml.ml_gt(ncols, 1)):
            op = ml.ml_horzcat(argstr, ') [', ml.ml_get(op, ml.ml_colon(2, ml.ml_end(op, 0, 1))), ' ];')
        else:
            op = ml.ml_horzcat(argstr, ') ', ml.ml_get(op, ml.ml_colon(2, ml.ml_end(op, 0, 1))), ';')
        op = ml.eval(ml.ml_horzcat('op = ', op))
        return ml.ml_return_n(_nargout, Lstar, op)

def adjointBCs(L: Any = _UNSET, bcType: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        Cstar = ml.ml_empty()
        bcOpL = ml.ml_empty()
        bcOpR = ml.ml_empty()
        bcOpM = ml.ml_empty()
        B = ml.ml_empty()
        Bstar = ml.ml_empty()
        N = ml.ml_empty()
        bcTypes = ml.ml_empty()
        compML = ml.ml_empty()
        compMR = ml.ml_empty()
        starTypes = ml.ml_empty()
        dom = ml.ml_getfield(L, 'domain')
        DOR = ml.ml_getfield(L, 'diffOrder')
        dor = ml.max(DOR)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, L)
        nout = _out_0
        nin = _out_1
        Cstar = ml.ml_getfield(L, 'constraint')
        bcOpL = ml.ml_empty()
        bcOpR = ml.ml_empty()
        bcOpM = ml.ml_empty()
        funs = ml.ml_getfield(Cstar, 'functional')
        nbcs = ml.size(funs, 1)
        nadjbcs = ml.ml_sub(ml.ml_mtimes(2, ml.sum(dor)), nbcs)
        if ml.ml_bool(ml.strcmp(bcType, 'periodic')):
            bcOpM = 'periodic'
        else:
            fU = ml.ml_empty()
            endValsL = ml.ml_empty()
            endValsR = ml.ml_empty()
            E = ml.eye(nin)
            ml.warning('off', 'all')
            for ii in ml.ml_iter(ml.ml_colon(1, nin)):
                bCol = ml.ml_empty()
                z = ml.zeros(1, ml.ml_mtimes(2, ml.ml_get(dor, ii)))
                U = chebpoly(ml.ml_colon(0, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(dor, ii)), 1)), dom)
                for jj in ml.ml_iter(ml.ml_colon(1, nin)):
                    bCol = ml.ml_vertcat(bCol, ml.ml_mtimes(ml.ml_get(E, jj, ii), U))
                if ml.ml_bool(ml.isempty(funs)):
                    fU = ml.ml_horzcat(fU, ml.ml_mtimes(0, ml.feval(bCol, ml.ml_get(dom, 1))))
                else:
                    fU = ml.ml_horzcat(fU, ml.ml_mtimes(funs, bCol))
                Ul = ml.ml_get(U, ml.ml_get(dom, 1), ml.ML_COLON)
                Ur = ml.ml_get(U, ml.ml_get(dom, 2), ml.ML_COLON)
                for jj in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.ml_get(dor, ii), 1))):
                    U = ml.diff(U)
                    Ul = ml.ml_vertcat(Ul, ml.ml_get(U, ml.ml_get(dom, 1), ml.ML_COLON))
                    Ur = ml.ml_vertcat(Ur, ml.ml_get(U, ml.ml_get(dom, 2), ml.ML_COLON))
                endValsL = ml.blkdiag(endValsL, Ul)
                endValsR = ml.blkdiag(endValsR, Ur)
            ml.warning('on', 'all')
            endVals = ml.ml_vertcat(endValsL, endValsR)
            B = ml.ml_ctranspose(ml.ml_mldivide(ml.ml_ctranspose(endVals), ml.ml_ctranspose(fU)))
            if ml.ml_bool(ml.ml_ne(ml.rank(B), nbcs)):
                ml.error('CHEBFUN:LINOP:adjoint:boundaryconditions', 'Boundary conditions of L are not linearly independent.')
            B = ml.rref(B)
            B = ml.ml_set_cow(B, 1, ml.ml_lt(ml.abs(ml.ml_sub(B, 1)), ml.ml_mtimes(10, ml.eps)))
            B = ml.ml_set_cow(B, 0, ml.ml_lt(ml.abs(B), ml.ml_mtimes(10, ml.eps)))
            bcTypes = ml.ml_mtimes(2, ml.ones(nbcs, 1))
            for ii in ml.ml_iter(ml.ml_colon(1, nbcs)):
                if ml.ml_bool(ml.ml_eq(ml.max(ml.abs(ml.ml_get(B, ii, ml.ml_colon(1, ml.sum(dor))))), 0)):
                    bcTypes = ml.ml_set_cow(bcTypes, 1, ii, ml.ML_COLON)
                elif ml.ml_bool(ml.ml_eq(ml.max(ml.abs(ml.ml_get(B, ii, ml.ml_colon(ml.ml_add(ml.sum(dor), 1), ml.ml_end(B, 1, 2))))), 0)):
                    bcTypes = ml.ml_set_cow(bcTypes, 0, ii, ml.ML_COLON)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_ctranspose(B))
            qB = _out_0
            nulB = ml.ml_ctranspose(ml.ml_get(qB, ml.ML_COLON, ml.ml_colon(ml.ml_add(nbcs, 1), ml.ml_end(qB, 1, 2))))
            nulB = ml.rref(nulB)
            compML = ml.cell(nout, nin)
            compMR = ml.cell(nout, nin)
            for ii in ml.ml_iter(ml.ml_colon(1, nout)):
                for jj in ml.ml_iter(ml.ml_colon(1, nin)):
                    b = ml.ml_cell_get(ml.ml_getfield(L, 'blocks', False), ii, jj)
                    compML = ml.ml_cell_set(compML, compmat(ml.ml_get(dom, 1), ml.ml_dispatch('toCoeff', b)), ii, jj)
                    compMR = ml.ml_cell_set(compMR, compmat(ml.ml_get(dom, 2), ml.ml_dispatch('toCoeff', b)), ii, jj)
            compM = ml.blkdiag(ml.ml_neg(ml.cell2mat(compML)), ml.cell2mat(compMR))
            Bstar = ml.ml_mtimes(nulB, compM)
            Bstar = ml.rref(Bstar)
            Bstar = ml.ml_set_cow(Bstar, 1, ml.ml_lt(ml.abs(ml.ml_sub(Bstar, 1)), ml.ml_mtimes(10, ml.eps)))
            Bstar = ml.ml_set_cow(Bstar, 0, ml.ml_lt(ml.abs(Bstar), ml.ml_mtimes(10, ml.eps)))
            starTypes = ml.ml_mtimes(2, ml.ones(nadjbcs, 1))
            for ii in ml.ml_iter(ml.ml_colon(1, nadjbcs)):
                if ml.ml_bool(ml.ml_eq(ml.max(ml.abs(ml.ml_get(Bstar, ii, ml.ml_colon(1, ml.sum(dor))))), 0)):
                    starTypes = ml.ml_set_cow(starTypes, 1, ii, ml.ML_COLON)
                elif ml.ml_bool(ml.ml_eq(ml.max(ml.abs(ml.ml_get(Bstar, ii, ml.ml_colon(ml.ml_add(ml.sum(dor), 1), ml.ml_end(Bstar, 1, 2))))), 0)):
                    starTypes = ml.ml_set_cow(starTypes, 0, ii, ml.ML_COLON)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, starTypes, 'ascend')
            starTypes = _out_0
            ind = _out_1
            Bstar = ml.ml_get(Bstar, ind, ml.ML_COLON)
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, bcHandles, Bstar, starTypes, dor)
            bcOpL = _out_0
            bcOpR = _out_1
            bcOpM = _out_2
            order = ml.max(dor, ml.ml_empty(), 2)
            Z = '['
            for ii in ml.ml_iter(ml.ml_colon(1, nin)):
                for jj in ml.ml_iter(ml.ml_colon(1, nout)):
                    Z = ml.ml_horzcat(Z, '+diff(v', ml.int2str(jj), ',', ml.int2str(order), ')')
                Z = ml.ml_horzcat(Z, ';')
            Z = ml.ml_horzcat(ml.ml_get(Z, ml.ml_colon(1, ml.ml_sub(ml.ml_end(Z, 0, 1), 1))), ']')
            op = '@(x'
            for ii in ml.ml_iter(ml.ml_colon(1, nout)):
                op = ml.ml_horzcat(op, ',v', ml.int2str(ii))
            op = ml.ml_horzcat(op, ') ', Z, ';')
            N = chebop(dom)
            N = ml.eval(ml.ml_horzcat('N.op = ', op))
            N = ml.ml_setfield(N, 'lbc', bcOpL)
            N = ml.ml_setfield(N, 'rbc', bcOpR)
            N = ml.ml_setfield(N, 'bc', bcOpM)
            NL = ml.ml_dispatch('linearize', N)
            Cstar = ml.ml_getfield(NL, 'constraint')
        return ml.ml_return_n(_nargout, Cstar, bcOpL, bcOpR, bcOpM)

def bcHandles(Bstar: Any = _UNSET, starTypes: Any = _UNSET, diffOrders: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        bcOpL = ml.ml_empty()
        bcOpR = ml.ml_empty()
        bcOpM = ml.ml_empty()
        Bstg = ml.ml_empty()
        diffNames = ml.ml_empty()
        diffNamesL = ml.ml_empty()
        diffNamesR = ml.ml_empty()
        set = ml.ml_empty()
        varNames = ml.ml_empty()
        bcOpL = ml.ml_empty()
        bcOpR = ml.ml_empty()
        bcOpM = ml.ml_empty()
        ml.eval('lpt = domain(1);')
        ml.eval('rpt = domain(2);')
        nvars = ml.length(diffOrders)
        varNames = ml.cell(1, nvars)
        if ml.ml_bool(ml.ml_eq(nvars, 1)):
            varNames = ml.ml_cell(('v',))
        else:
            for ii in ml.ml_iter(ml.ml_colon(1, nvars)):
                varNames = ml.ml_cell_set(varNames, ml.ml_horzcat('v', ml.int2str(ii)), 1, ii)
        diffNames = ml.cell(1, nvars)
        for ii in ml.ml_iter(ml.ml_colon(1, nvars)):
            set = ml.ml_cell((ml.ml_cell_get(varNames, ii),))
            for jj in ml.ml_iter(ml.ml_colon(1, ml.ml_get(diffOrders, ii))):
                if ml.ml_bool(ml.ml_eq(jj, 1)):
                    set = ml.ml_cell_set(set, ml.ml_horzcat('diff(', ml.ml_cell_get(set, 1, 1), ')'), 1, ml.ml_add(jj, 1))
                else:
                    set = ml.ml_cell_set(set, ml.ml_horzcat('diff(', ml.ml_cell_get(set, 1, 1), ',', ml.int2str(jj), ')'), 1, ml.ml_add(jj, 1))
            diffNames = ml.ml_cell_set(diffNames, set, ii)
        diffNamesL = ml.cell(1, nvars)
        for ii in ml.ml_iter(ml.ml_colon(1, nvars)):
            set = ml.ml_cell((ml.ml_horzcat('feval(', ml.ml_cell_get(varNames, ii), ',lpt)'),))
            for jj in ml.ml_iter(ml.ml_colon(1, ml.ml_get(diffOrders, ii))):
                if ml.ml_bool(ml.ml_eq(jj, 1)):
                    set = ml.ml_cell_set(set, ml.ml_horzcat('feval(diff(', ml.ml_cell_get(varNames, ii), '),lpt)'), 1, ml.ml_add(jj, 1))
                else:
                    set = ml.ml_cell_set(set, ml.ml_horzcat('feval(diff(', ml.ml_cell_get(varNames, ii), ',', ml.int2str(jj), '),lpt)'), 1, ml.ml_add(jj, 1))
            diffNamesL = ml.ml_cell_set(diffNamesL, set, ii)
        diffNamesR = ml.cell(1, nvars)
        for ii in ml.ml_iter(ml.ml_colon(1, nvars)):
            set = ml.ml_cell((ml.ml_horzcat('feval(', ml.ml_cell_get(varNames, ii), ',rpt)'),))
            for jj in ml.ml_iter(ml.ml_colon(1, ml.ml_get(diffOrders, ii))):
                if ml.ml_bool(ml.ml_eq(jj, 1)):
                    set = ml.ml_cell_set(set, ml.ml_horzcat('feval(diff(', ml.ml_cell_get(varNames, ii), '),rpt)'), 1, ml.ml_add(jj, 1))
                else:
                    set = ml.ml_cell_set(set, ml.ml_horzcat('feval(diff(', ml.ml_cell_get(varNames, ii), ',', ml.int2str(jj), '),rpt)'), 1, ml.ml_add(jj, 1))
            diffNamesR = ml.ml_cell_set(diffNamesR, set, ii)
        nbcs = ml.size(Bstar, 1)
        nin = ml.ml_mrdivide(ml.size(Bstar, 2), 2)
        Bstg = ml.cell(nbcs, 1)
        for ii in ml.ml_iter(ml.ml_colon(1, nbcs)):
            if ml.ml_bool(ml.ml_eq(ml.ml_get(starTypes, ii), 2)):
                dnames = diffNamesL
            else:
                dnames = diffNames
            for jj in ml.ml_iter(ml.ml_colon(1, nvars)):
                stride = ml.ml_mtimes(ml.ml_sub(jj, 1), ml.ml_get(diffOrders, ml.max(ml.ml_sub(jj, 1), 1)))
                for kk in ml.ml_iter(ml.ml_colon(1, ml.ml_get(diffOrders, jj))):
                    b = ml.ml_get(Bstar, ii, ml.ml_add(stride, kk))
                    if ml.ml_bool(ml.ml_eq(b, 1)):
                        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_cell_get(Bstg, ii, 1)))):
                            Bstg = ml.ml_cell_set(Bstg, ml.ml_horzcat(ml.ml_cell_get(Bstg, ii, 1), '+'), ii, 1)
                        Bstg = ml.ml_cell_set(Bstg, ml.ml_horzcat(ml.ml_cell_get(Bstg, ii, 1), ml.ml_cell_get(ml.ml_cell_get(dnames, jj), kk)), ii, 1)
                    elif ml.ml_bool(ml.ml_ne(b, 0)):
                        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_cell_get(Bstg, ii, 1)))):
                            Bstg = ml.ml_cell_set(Bstg, ml.ml_horzcat(ml.ml_cell_get(Bstg, ii, 1), '+'), ii, 1)
                        bs = ml.ml_horzcat('bl', ml.int2str(ii), ml.int2str(ml.ml_add(stride, kk)))
                        ml.eval(ml.ml_horzcat(bs, '= b;'))
                        Bstg = ml.ml_cell_set(Bstg, ml.ml_horzcat(ml.ml_cell_get(Bstg, ii, 1), bs, '*', ml.ml_cell_get(ml.ml_cell_get(dnames, jj), kk)), ii, 1)
            if ml.ml_bool(ml.ml_eq(ml.ml_get(starTypes, ii), 2)):
                dnames = diffNamesR
            else:
                dnames = diffNames
            for jj in ml.ml_iter(ml.ml_colon(1, nvars)):
                stride = ml.ml_add(nin, ml.ml_mtimes(ml.ml_sub(jj, 1), ml.ml_get(diffOrders, ml.max(ml.ml_sub(jj, 1), 1))))
                for kk in ml.ml_iter(ml.ml_colon(1, ml.ml_get(diffOrders, jj))):
                    b = ml.ml_get(Bstar, ii, ml.ml_add(stride, kk))
                    if ml.ml_bool(ml.ml_eq(b, 1)):
                        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_cell_get(Bstg, ii, 1)))):
                            Bstg = ml.ml_cell_set(Bstg, ml.ml_horzcat(ml.ml_cell_get(Bstg, ii, 1), '+'), ii, 1)
                        Bstg = ml.ml_cell_set(Bstg, ml.ml_horzcat(ml.ml_cell_get(Bstg, ii, 1), ml.ml_cell_get(ml.ml_cell_get(dnames, jj), kk)), ii, 1)
                    elif ml.ml_bool(ml.ml_ne(b, 0)):
                        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_cell_get(Bstg, ii, 1)))):
                            Bstg = ml.ml_cell_set(Bstg, ml.ml_horzcat(ml.ml_cell_get(Bstg, ii, 1), '+'), ii, 1)
                        bs = ml.ml_horzcat('br', ml.int2str(ii), ml.int2str(ml.ml_add(stride, kk)))
                        ml.eval(ml.ml_horzcat(bs, '= b;'))
                        Bstg = ml.ml_cell_set(Bstg, ml.ml_horzcat(ml.ml_cell_get(Bstg, ii, 1), bs, '*', ml.ml_cell_get(ml.ml_cell_get(dnames, jj), kk)), ii, 1)
        inds = ml.ml_ctranspose(ml.ml_colon(1, nbcs))
        indsL = ml.ml_get(inds, ml.ml_eq(starTypes, 0))
        indsR = ml.ml_get(inds, ml.ml_eq(starTypes, 1))
        indsM = ml.ml_get(inds, ml.ml_eq(starTypes, 2))
        if ml.ml_bool(ml.ml_not(ml.isempty(indsL))):
            bcOpL = ml.ml_horzcat('@(', ml.ml_cell_get(varNames, 1, 1))
            for ii in ml.ml_iter(ml.ml_colon(2, nvars)):
                bcOpL = ml.ml_horzcat(bcOpL, ',', ml.ml_cell_get(varNames, 1, ii))
            bcOpL = ml.ml_horzcat(bcOpL, ')')
            if ml.ml_bool(ml.ml_gt(ml.length(indsL), 1)):
                bcOpL = ml.ml_horzcat(bcOpL, '[')
            for ii in ml.ml_iter(ml.ml_colon(1, ml.length(indsL))):
                bcOpL = ml.ml_horzcat(bcOpL, ' ', ml.ml_cell_get(Bstg, ml.ml_get(indsL, ii), 1), ';')
            if ml.ml_bool(ml.ml_gt(ml.length(indsL), 1)):
                bcOpL = ml.ml_horzcat(ml.ml_get(bcOpL, ml.ml_colon(1, ml.ml_sub(ml.ml_end(bcOpL, 0, 1), 1))), '];')
            bcOpL = ml.eval(ml.ml_horzcat('bcOpL = ', bcOpL))
        if ml.ml_bool(ml.ml_not(ml.isempty(indsR))):
            bcOpR = ml.ml_horzcat('@(', ml.ml_cell_get(varNames, 1, 1))
            for ii in ml.ml_iter(ml.ml_colon(2, nvars)):
                bcOpR = ml.ml_horzcat(bcOpR, ',', ml.ml_cell_get(varNames, 1, ii))
            bcOpR = ml.ml_horzcat(bcOpR, ')')
            if ml.ml_bool(ml.ml_gt(ml.length(indsR), 1)):
                bcOpR = ml.ml_horzcat(bcOpR, ' [')
            for ii in ml.ml_iter(ml.ml_colon(1, ml.length(indsR))):
                bcOpR = ml.ml_horzcat(bcOpR, ' ', ml.ml_cell_get(Bstg, ml.ml_get(indsR, ii), 1), ';')
            if ml.ml_bool(ml.ml_gt(ml.length(indsR), 1)):
                bcOpR = ml.ml_horzcat(ml.ml_get(bcOpR, ml.ml_colon(1, ml.ml_sub(ml.ml_end(bcOpR, 0, 1), 1))), '];')
            bcOpR = ml.eval(ml.ml_horzcat('bcOpR = ', bcOpR))
        if ml.ml_bool(ml.ml_not(ml.isempty(indsM))):
            bcOpM = ml.ml_horzcat('@(x,', ml.ml_cell_get(varNames, 1, 1))
            for ii in ml.ml_iter(ml.ml_colon(2, nvars)):
                bcOpM = ml.ml_horzcat(bcOpM, ',', ml.ml_cell_get(varNames, 1, ii))
            bcOpM = ml.ml_horzcat(bcOpM, ')')
            if ml.ml_bool(ml.ml_gt(ml.length(indsM), 1)):
                bcOpM = ml.ml_horzcat(bcOpM, ' [')
            for ii in ml.ml_iter(ml.ml_colon(1, ml.length(indsM))):
                bcOpM = ml.ml_horzcat(bcOpM, ' ', ml.ml_cell_get(Bstg, ml.ml_get(indsM, ii), 1), ';')
            if ml.ml_bool(ml.ml_gt(ml.length(indsM), 1)):
                bcOpM = ml.ml_horzcat(ml.ml_get(bcOpM, ml.ml_colon(1, ml.ml_sub(ml.ml_end(bcOpM, 0, 1), 1))), '];')
            bcOpM = ml.eval(ml.ml_horzcat('bcOpM = ', bcOpM))
        return ml.ml_return_n(_nargout, bcOpL, bcOpR, bcOpM)

def compmat(x: Any = _UNSET, coeffs: Any = _UNSET) -> Any:
    A = ml.ml_empty()
    n = ml.ml_sub(ml.length(coeffs), 1)
    if ml.ml_bool(ml.ml_eq(n, 0)):
        A = 0
        return A
    A = ml.zeros(n)
    for kk in ml.ml_iter(ml.ml_colon(n, 1, ml.ml_neg(1))):
        cf = ml.ml_cell_get(coeffs, ml.ml_add(ml.ml_sub(n, kk), 1))
        for ii in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(kk, 1))):
            for jj in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(ml.ml_sub(kk, 1), ii))):
                if ml.ml_bool(ml.ml_le(ml.ml_add(ii, jj), ml.ml_sub(kk, 1))):
                    A = ml.ml_set_cow(A, ml.ml_add(ml.ml_get(A, ml.ml_add(ii, 1), ml.ml_add(jj, 1)), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(1), ml.ml_sub(ml.ml_sub(kk, ii), 1)), ml.nchoosek(ml.ml_sub(ml.ml_sub(kk, ii), 1), jj)), ml.feval(ml.diff(cf, ml.ml_sub(ml.ml_sub(ml.ml_sub(kk, ii), jj), 1)), x))), ml.ml_add(ii, 1), ml.ml_add(jj, 1))
    return A
