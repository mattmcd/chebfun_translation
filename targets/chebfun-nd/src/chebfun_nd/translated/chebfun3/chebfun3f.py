"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/chebfun3f.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
cheb = LazySymbol('chebfun_nd.cheb', 'cheb')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
from ._private.sampleTest import sampleTest as _priv_sampleTest

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebfun3f(f: Any = _UNSET, op: Any = _UNSET, pref: Any = _UNSET, dom: Any = _UNSET, vectorize: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    Uf = ml.ml_empty()
    Vf = ml.ml_empty()
    Wf = ml.ml_empty()
    m = ml.ml_empty()
    n = ml.ml_empty()
    r = ml.ml_empty()
    refFactor = ml.ml_empty()
    x = ml.ml_empty()
    y = ml.ml_empty()
    z = ml.ml_empty()
    tech = pref.tech()
    prefStruct = ml.ml_getfield(pref, 'cheb3Prefs')
    tpref = ml.ml_getfield(tech, 'techPref')
    grid = ml.ml_getfield(tpref, 'minSamples')
    maxSample = ml.ml_getfield(tpref, 'maxLength')
    maxSamplePhase1 = 363
    maxRank = ml.ml_getfield(prefStruct, 'maxRank')
    maxRestarts = 10
    pseudoLevel = ml.ml_getfield(prefStruct, 'chebfun3eps')
    passSampleTest = ml.ml_getfield(prefStruct, 'sampleTest')
    n = ml.ml_horzcat(grid, grid, grid)
    m = n
    r = ml.ml_horzcat(6, 6, 6)
    absTol = pseudoLevel
    chebX = (lambda dom=dom: ml.ml_anon((lambda i, n: ml.ml_add(ml.ml_get(dom, 1), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_add(ml.ml_neg(ml.cos(ml.ml_mrdivide(ml.ml_times(ml.ml_sub(i, 1), ml.pi), ml.ml_sub(n, 1)))), 1), ml.ml_sub(ml.ml_get(dom, 2), ml.ml_get(dom, 1))), 2))), '@(i,n)dom(1)+((-cos((i-1).*pi/(n-1)))+1)*(dom(2)-dom(1))/2'))()
    chebY = (lambda dom=dom: ml.ml_anon((lambda i, n: ml.ml_add(ml.ml_get(dom, 3), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_add(ml.ml_neg(ml.cos(ml.ml_mrdivide(ml.ml_times(ml.ml_sub(i, 1), ml.pi), ml.ml_sub(n, 1)))), 1), ml.ml_sub(ml.ml_get(dom, 4), ml.ml_get(dom, 3))), 2))), '@(i,n)dom(3)+((-cos((i-1).*pi/(n-1)))+1)*(dom(4)-dom(3))/2'))()
    chebZ = (lambda dom=dom: ml.ml_anon((lambda i, n: ml.ml_add(ml.ml_get(dom, 5), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_add(ml.ml_neg(ml.cos(ml.ml_mrdivide(ml.ml_times(ml.ml_sub(i, 1), ml.pi), ml.ml_sub(n, 1)))), 1), ml.ml_sub(ml.ml_get(dom, 6), ml.ml_get(dom, 5))), 2))), '@(i,n)dom(5)+((-cos((i-1).*pi/(n-1)))+1)*(dom(6)-dom(5))/2'))()
    reffun = ml.ml_anon((lambda n: ml.ml_add(ml.floor(ml.ml_mpower(ml.sqrt(2), ml.ml_add(ml.floor(ml.ml_mtimes(2, ml.log2(n))), 1))), 1)), '@(n)floor(sqrt(2)^(floor(2*log2(n))+1))+1')
    restarts = 0
    f = ml.ml_setfield(f, 'domain', dom)
    if ml.ml_bool(ml.isa(tech, 'trigtech')):
        chebX = (lambda dom=dom: ml.ml_anon((lambda i, n: ml.ml_add(ml.ml_get(dom, 1), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(i, 1), n), ml.ml_sub(ml.ml_get(dom, 2), ml.ml_get(dom, 1))))), '@(i,n)dom(1)+(i-1)/(n)*(dom(2)-dom(1))'))()
        chebY = (lambda dom=dom: ml.ml_anon((lambda i, n: ml.ml_add(ml.ml_get(dom, 3), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(i, 1), n), ml.ml_sub(ml.ml_get(dom, 4), ml.ml_get(dom, 3))))), '@(i,n)dom(3)+(i-1)/(n)*(dom(4)-dom(3))'))()
        chebZ = (lambda dom=dom: ml.ml_anon((lambda i, n: ml.ml_add(ml.ml_get(dom, 5), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(i, 1), n), ml.ml_sub(ml.ml_get(dom, 6), ml.ml_get(dom, 5))))), '@(i,n)dom(5)+(i-1)/(n)*(dom(6)-dom(5))'))()
    happy = 0
    while ml.ml_bool(ml.ml_not(happy)):
        happyPhase1 = 0
        while ml.ml_bool(ml.ml_not(happyPhase1)):
            J = initializeIndexRandomly(ml.ml_get(r, 2), ml.ml_get(n, 2), restarts)
            K = initializeIndexRandomly(ml.ml_get(r, 3), ml.ml_get(n, 3), restarts)
            ff = (lambda chebX=chebX, chebY=chebY, chebZ=chebZ, n=n, op=op: ml.ml_anon((lambda i, j, k: ml.ml_get(op, ml.ml_get(chebX, i, ml.ml_get(n, 1)), ml.ml_get(chebY, j, ml.ml_get(n, 2)), ml.ml_get(chebZ, k, ml.ml_get(n, 3)))), '@(i,j,k)op(chebX(i,n(1)),chebY(j,n(2)),chebZ(k,n(3)))'))()
            for iterations in ml.ml_iter(ml.ml_colon(1, 2)):
                happyPhase1 = 1
                T1 = evalTensor(ml.ml_colon(1, ml.ml_get(n, 1)), J, K, ff, vectorize)
                if ml.ml_bool(ml.isinf(ml.max(ml.abs(ml.ml_get(T1, ml.ML_COLON))))):
                    ml.error('CHEBFUN:CHEBFUN3:chebfun3f:inf', 'Function returned INF when evaluated')
                elif ml.ml_bool(ml.any(ml.isnan(ml.ml_get(T1, ml.ML_COLON)))):
                    ml.error('CHEBFUN:CHEBFUN3:chebfun3f:nan', 'Function returned NaN when evaluated')
                T1 = ml.reshape(T1, ml.ml_get(n, 1), ml.ml_mtimes(ml.ml_get(r, 2), ml.ml_get(r, 3)))
                _out_0, _out_1 = ml.ml_call_nargout(2, getTol, T1, pseudoLevel, absTol, ml.ml_sub(ml.ml_get(dom, 2), ml.ml_get(dom, 1)), tech)
                absTol = _out_1
                _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, ACA, T1, absTol, ml.ml_get(n, 1))
                Uc = _out_0
                I = _out_3
                I2 = _out_4
                r = ml.ml_set_cow(r, ml.size(I, 2), 1)
                JT1 = J
                KT1 = K
                T2 = evalTensor(I, ml.ml_colon(1, ml.ml_get(n, 2)), K, ff, vectorize)
                T2 = ml.reshape(ml.permute(T2, ml.ml_horzcat(2, 1, 3)), ml.ml_get(n, 2), ml.ml_mtimes(ml.ml_get(r, 1), ml.ml_get(r, 3)))
                _out_0, _out_1 = ml.ml_call_nargout(2, getTol, T2, pseudoLevel, absTol, ml.ml_sub(ml.ml_get(dom, 4), ml.ml_get(dom, 3)), tech)
                absTol = _out_1
                _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, ACA, T2, absTol, ml.ml_get(n, 2))
                Vc = _out_0
                J = _out_3
                J2 = _out_4
                r = ml.ml_set_cow(r, ml.size(J, 2), 2)
                KT2 = K
                IT2 = I
                T3 = evalTensor(I, J, ml.ml_colon(1, ml.ml_get(n, 3)), ff, vectorize)
                T3 = ml.reshape(ml.permute(T3, ml.ml_horzcat(3, 1, 2)), ml.ml_get(n, 3), ml.ml_mtimes(ml.ml_get(r, 1), ml.ml_get(r, 2)))
                _out_0, _out_1 = ml.ml_call_nargout(2, getTol, T3, pseudoLevel, absTol, ml.ml_sub(ml.ml_get(dom, 6), ml.ml_get(dom, 5)), tech)
                relTol = _out_0
                absTol = _out_1
                _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, ACA, T3, absTol, ml.ml_get(n, 3))
                Wc = _out_0
                K = _out_3
                K2 = _out_4
                r = ml.ml_set_cow(r, ml.size(K, 2), 3)
                IT3 = I
                JT3 = J
                breakFlag = 0
                while ml.ml_bool(ml.ml_gt(ml.ml_mtimes(ml.ml_mtimes(ml.ml_get(r, 1), 2), ml.sqrt(2)), ml.ml_get(n, 1))):
                    n = ml.ml_set_cow(n, ml.ml_get(reffun, ml.ml_get(n, 1)), 1)
                    breakFlag = 1
                while ml.ml_bool(ml.ml_gt(ml.ml_mtimes(ml.ml_mtimes(ml.ml_get(r, 2), 2), ml.sqrt(2)), ml.ml_get(n, 2))):
                    n = ml.ml_set_cow(n, ml.ml_get(reffun, ml.ml_get(n, 2)), 2)
                    for i in ml.ml_iter(ml.ml_colon(1, 3)):
                        while ml.ml_bool(ml.ml_gt(ml.ml_mtimes(ml.ml_mtimes(ml.ml_get(r, i), 2), ml.sqrt(2)), ml.ml_get(n, i))):
                            n = ml.ml_set_cow(n, ml.ml_get(reffun, ml.ml_get(n, i)), i)
                    breakFlag = 1
                while ml.ml_bool(ml.ml_gt(ml.ml_mtimes(ml.ml_mtimes(ml.ml_get(r, 3), 2), ml.sqrt(2)), ml.ml_get(n, 3))):
                    n = ml.ml_set_cow(n, ml.ml_get(reffun, ml.ml_get(n, 3)), 3)
                    breakFlag = 1
                if ml.ml_bool(ml.ml_eq(breakFlag, 1)):
                    happyPhase1 = 0
                    break
                elif ml.ml_bool(ml.ml_lt(ml.min(r), 2)):
                    break
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.size(I, 1), 0)) or ml.ml_bool(ml.ml_eq(ml.size(J, 1), 0)))) or ml.ml_bool(ml.ml_eq(ml.size(K, 1), 0)))):
            f = ml.ml_setfield(f, 'cols', chebfun(ml.zeros(ml.ml_horzcat(ml.ml_get(n, 1), 1)), ml.ml_horzcat(ml.ml_get(dom, 1), ml.ml_get(dom, 2)), pref))
            f = ml.ml_setfield(f, 'rows', chebfun(ml.zeros(ml.ml_horzcat(ml.ml_get(n, 2), 1)), ml.ml_horzcat(ml.ml_get(dom, 3), ml.ml_get(dom, 4)), pref))
            f = ml.ml_setfield(f, 'tubes', chebfun(ml.zeros(ml.ml_horzcat(ml.ml_get(n, 3), 1)), ml.ml_horzcat(ml.ml_get(dom, 5), ml.ml_get(dom, 6)), pref))
            f = ml.ml_setfield(f, 'core', 0)
        else:
            pref = ml.ml_setfield(pref, 'chebfuneps', relTol)
            m = n
            Uf = Uc
            Vf = Vc
            Wf = Wc
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, happinessCheck3, Uf, Vf, Wf, dom, pref, tech)
            resolvedU = _out_0
            resolvedV = _out_1
            resolvedW = _out_2
            if ml.ml_bool(ml.ml_not(resolvedU)):
                if ml.ml_bool(ml.isa(tech, 'trigtech')):
                    m = ml.ml_set_cow(m, ml.ml_mtimes(2, ml.ml_get(m, 1)), 1)
                else:
                    m = ml.ml_set_cow(m, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(m, 1)), 1), 1)
            if ml.ml_bool(ml.ml_not(resolvedV)):
                if ml.ml_bool(ml.isa(tech, 'trigtech')):
                    m = ml.ml_set_cow(m, ml.ml_mtimes(2, ml.ml_get(m, 2)), 2)
                else:
                    m = ml.ml_set_cow(m, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(m, 2)), 1), 2)
            if ml.ml_bool(ml.ml_not(resolvedW)):
                if ml.ml_bool(ml.isa(tech, 'trigtech')):
                    m = ml.ml_set_cow(m, ml.ml_mtimes(2, ml.ml_get(m, 3)), 3)
                else:
                    m = ml.ml_set_cow(m, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(m, 3)), 1), 3)
            while ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(resolvedU)) or ml.ml_bool(ml.ml_not(resolvedV)))) or ml.ml_bool(ml.ml_not(resolvedW)))):
                ff = (lambda chebX=chebX, chebY=chebY, chebZ=chebZ, m=m, op=op: ml.ml_anon((lambda i, j, k: ml.ml_get(op, ml.ml_get(chebX, i, ml.ml_get(m, 1)), ml.ml_get(chebY, j, ml.ml_get(m, 2)), ml.ml_get(chebZ, k, ml.ml_get(m, 3)))), '@(i,j,k)op(chebX(i,m(1)),chebY(j,m(2)),chebZ(k,m(3)))'))()
                if ml.ml_bool(ml.isa(tech, 'trigtech')):
                    refFactor = ml.ml_rdivide(m, n)
                else:
                    refFactor = ml.ml_horzcat(0, 0, 0)
                    iter = 0
                    while ml.ml_bool(ml.ml_eq(ml.min(refFactor), 0)):
                        iter = ml.ml_add(iter, 1)
                        if ml.ml_bool(ml.ml_eq(ml.ml_sub(ml.ml_mtimes(ml.ml_get(n, 1), iter), ml.ml_sub(iter, 1)), ml.ml_get(m, 1))):
                            refFactor = ml.ml_set_cow(refFactor, iter, 1)
                        if ml.ml_bool(ml.ml_eq(ml.ml_sub(ml.ml_mtimes(ml.ml_get(n, 2), iter), ml.ml_sub(iter, 1)), ml.ml_get(m, 2))):
                            refFactor = ml.ml_set_cow(refFactor, iter, 2)
                        if ml.ml_bool(ml.ml_eq(ml.ml_sub(ml.ml_mtimes(ml.ml_get(n, 3), iter), ml.ml_sub(iter, 1)), ml.ml_get(m, 3))):
                            refFactor = ml.ml_set_cow(refFactor, iter, 3)
                if ml.ml_bool(ml.isa(tech, 'trigtech')):
                    ref = ml.ml_anon((lambda i, r: ml.ml_sub(ml.ml_mtimes(r, i), ml.ml_sub(r, 1))), '@(i,r)r*i-(r-1)')
                else:
                    ref = ml.ml_anon((lambda i, r: ml.ml_sub(ml.ml_mtimes(r, i), ml.ml_sub(r, 1))), '@(i,r)r*i-(r-1)')
                Jr = ml.ml_get(ref, JT1, ml.ml_get(refFactor, 2))
                Kr = ml.ml_get(ref, KT1, ml.ml_get(refFactor, 3))
                if ml.ml_bool(ml.ml_not(resolvedU)):
                    Uold = Uf
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ind2sub, ml.ml_horzcat(ml.size(Jr, 2), ml.size(Kr, 2)), I2)
                    Ij = _out_0
                    Ik = _out_1
                    if ml.ml_bool(ml.ml_eq(vectorize, 0)):
                        nn = ml.ml_horzcat(ml.floor(ml.ml_mrdivide(ml.ml_get(m, 1), 2)), ml.size(I2, 2))
                        x = ml.zeros(ml.ml_horzcat(ml.ml_get(nn, 1), 1))
                        x = ml.ml_set_cow(x, ml.ml_colon(2, ml.ml_get(m, 1), 2), ml.ML_COLON, 1)
                        X = ml.repmat(x, 1, ml.ml_get(nn, 2))
                        y = ml.zeros(ml.ml_horzcat(1, ml.ml_get(nn, 2)))
                        y = ml.ml_set_cow(y, ml.ml_get(Jr, Ij), 1, ml.ML_COLON)
                        Y = ml.repmat(y, ml.ml_get(nn, 1), 1)
                        z = ml.zeros(ml.ml_horzcat(1, ml.ml_get(nn, 2)))
                        z = ml.ml_set_cow(z, ml.ml_get(Kr, Ik), 1, ml.ML_COLON)
                        Z = ml.repmat(z, ml.ml_get(nn, 1), 1)
                        Uf = ml.ml_set_cow(Uf, ml.ml_get(ff, X, Y, Z), ml.ml_colon(2, ml.ml_get(m, 1), 2), ml.ml_colon(1, ml.ml_get(nn, 2)))
                        Uf = ml.ml_set_cow(Uf, Uold, ml.ml_colon(1, ml.ml_get(m, 1), 2), ml.ml_colon(1, ml.ml_get(nn, 2)))
                    else:
                        Uf = ml.zeros(ml.ml_horzcat(ml.ml_get(m, 1), ml.size(I2, 2)))
                        for i in ml.ml_iter(ml.ml_colon(1, ml.ml_get(m, 1))):
                            for j in ml.ml_iter(ml.ml_colon(1, ml.size(I2, 2))):
                                if ml.ml_bool(ml.ml_eq(ml.mod(i, 2), 0)):
                                    Uf = ml.ml_set_cow(Uf, ml.ml_get(ff, i, ml.ml_get(Jr, ml.ml_get(Ij, j)), ml.ml_get(Kr, ml.ml_get(Ik, j))), i, j)
                                else:
                                    Uf = ml.ml_set_cow(Uf, ml.ml_get(Uold, ml.ml_mrdivide(ml.ml_add(i, 1), 2), j), i, j)
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, happinessCheck3, Uf, ml.ml_empty(), ml.ml_empty(), dom, pref, tech)
                    resolvedU = _out_0
                    if ml.ml_bool(ml.ml_not(resolvedU)):
                        if ml.ml_bool(ml.isa(tech, 'trigtech')):
                            m = ml.ml_set_cow(m, ml.ml_mtimes(2, ml.ml_get(m, 1)), 1)
                        else:
                            m = ml.ml_set_cow(m, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(m, 1)), 1), 1)
                Ir = ml.ml_get(ref, IT2, ml.ml_get(refFactor, 1))
                Kr = ml.ml_get(ref, KT2, ml.ml_get(refFactor, 3))
                if ml.ml_bool(ml.ml_not(resolvedV)):
                    Vold = Vf
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ind2sub, ml.ml_horzcat(ml.size(Ir, 2), ml.size(Kr, 2)), J2)
                    Ji = _out_0
                    Jk = _out_1
                    if ml.ml_bool(ml.ml_eq(vectorize, 0)):
                        nn = ml.ml_horzcat(ml.floor(ml.ml_mrdivide(ml.ml_get(m, 2), 2)), ml.size(J2, 2))
                        y = ml.zeros(ml.ml_horzcat(ml.ml_get(nn, 1), 1))
                        y = ml.ml_set_cow(y, ml.ml_colon(2, ml.ml_get(m, 2), 2), ml.ML_COLON, 1)
                        Y = ml.repmat(y, 1, ml.ml_get(nn, 2))
                        x = ml.zeros(ml.ml_horzcat(1, ml.ml_get(nn, 2)))
                        x = ml.ml_set_cow(x, ml.ml_get(Ir, Ji), 1, ml.ML_COLON)
                        X = ml.repmat(x, ml.ml_get(nn, 1), 1)
                        z = ml.zeros(ml.ml_horzcat(1, ml.ml_get(nn, 2)))
                        z = ml.ml_set_cow(z, ml.ml_get(Kr, Jk), 1, ml.ML_COLON)
                        Z = ml.repmat(z, ml.ml_get(nn, 1), 1)
                        Vf = ml.ml_set_cow(Vf, ml.ml_get(ff, X, Y, Z), ml.ml_colon(2, ml.ml_get(m, 2), 2), ml.ml_colon(1, ml.ml_get(nn, 2)))
                        Vf = ml.ml_set_cow(Vf, Vold, ml.ml_colon(1, ml.ml_get(m, 2), 2), ml.ml_colon(1, ml.ml_get(nn, 2)))
                    else:
                        Vf = ml.zeros(ml.ml_horzcat(ml.ml_get(m, 2), ml.size(J2, 2)))
                        for i in ml.ml_iter(ml.ml_colon(1, ml.ml_get(m, 2))):
                            for j in ml.ml_iter(ml.ml_colon(1, ml.size(J2, 2))):
                                if ml.ml_bool(ml.ml_eq(ml.mod(i, 2), 0)):
                                    Vf = ml.ml_set_cow(Vf, ml.ml_get(ff, ml.ml_get(Ir, ml.ml_get(Ji, j)), i, ml.ml_get(Kr, ml.ml_get(Jk, j))), i, j)
                                else:
                                    Vf = ml.ml_set_cow(Vf, ml.ml_get(Vold, ml.ml_mrdivide(ml.ml_add(i, 1), 2), j), i, j)
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, happinessCheck3, ml.ml_empty(), Vf, ml.ml_empty(), dom, pref, tech)
                    resolvedV = _out_1
                    if ml.ml_bool(ml.ml_not(resolvedV)):
                        if ml.ml_bool(ml.isa(tech, 'trigtech')):
                            m = ml.ml_set_cow(m, ml.ml_mtimes(2, ml.ml_get(m, 2)), 2)
                        else:
                            m = ml.ml_set_cow(m, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(m, 2)), 1), 2)
                Ir = ml.ml_get(ref, IT3, ml.ml_get(refFactor, 1))
                Jr = ml.ml_get(ref, JT3, ml.ml_get(refFactor, 2))
                if ml.ml_bool(ml.ml_not(resolvedW)):
                    Wold = Wf
                    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ind2sub, ml.ml_horzcat(ml.size(Ir, 2), ml.size(Jr, 2)), K2)
                    Ki = _out_0
                    Kj = _out_1
                    if ml.ml_bool(ml.ml_eq(vectorize, 0)):
                        nn = ml.ml_horzcat(ml.floor(ml.ml_mrdivide(ml.ml_get(m, 3), 2)), ml.size(K2, 2))
                        z = ml.zeros(ml.ml_horzcat(ml.ml_get(nn, 1), 1))
                        z = ml.ml_set_cow(z, ml.ml_colon(2, ml.ml_get(m, 3), 2), ml.ML_COLON, 1)
                        Z = ml.repmat(z, 1, ml.ml_get(nn, 2))
                        x = ml.zeros(ml.ml_horzcat(1, ml.ml_get(nn, 2)))
                        x = ml.ml_set_cow(x, ml.ml_get(Ir, Ki), 1, ml.ML_COLON)
                        X = ml.repmat(x, ml.ml_get(nn, 1), 1)
                        y = ml.zeros(ml.ml_horzcat(1, ml.ml_get(nn, 2)))
                        y = ml.ml_set_cow(y, ml.ml_get(Jr, Kj), 1, ml.ML_COLON)
                        Y = ml.repmat(y, ml.ml_get(nn, 1), 1)
                        Wf = ml.ml_set_cow(Wf, ml.ml_get(ff, X, Y, Z), ml.ml_colon(2, ml.ml_get(m, 3), 2), ml.ml_colon(1, ml.ml_get(nn, 2)))
                        Wf = ml.ml_set_cow(Wf, Wold, ml.ml_colon(1, ml.ml_get(m, 3), 2), ml.ml_colon(1, ml.ml_get(nn, 2)))
                    else:
                        Wf = ml.zeros(ml.ml_horzcat(ml.ml_get(m, 3), ml.size(K2, 2)))
                        for i in ml.ml_iter(ml.ml_colon(1, ml.ml_get(m, 3))):
                            for j in ml.ml_iter(ml.ml_colon(1, ml.size(K2, 2))):
                                if ml.ml_bool(ml.ml_eq(ml.mod(i, 2), 0)):
                                    Wf = ml.ml_set_cow(Wf, ml.ml_get(ff, ml.ml_get(Ir, ml.ml_get(Ki, j)), ml.ml_get(Jr, ml.ml_get(Kj, j)), i), i, j)
                                else:
                                    Wf = ml.ml_set_cow(Wf, ml.ml_get(Wold, ml.ml_mrdivide(ml.ml_add(i, 1), 2), j), i, j)
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, happinessCheck3, ml.ml_empty(), ml.ml_empty(), Wf, dom, pref, tech)
                    resolvedW = _out_2
                    if ml.ml_bool(ml.ml_not(resolvedW)):
                        if ml.ml_bool(ml.isa(tech, 'trigtech')):
                            m = ml.ml_set_cow(m, ml.ml_mtimes(2, ml.ml_get(m, 3)), 3)
                        else:
                            m = ml.ml_set_cow(m, ml.ml_sub(ml.ml_mtimes(2, ml.ml_get(m, 3)), 1), 3)
            _out_0, _out_1 = ml.ml_call_nargout(2, getTol, Uf, pseudoLevel, absTol, ml.ml_sub(ml.ml_get(dom, 2), ml.ml_get(dom, 1)), tech)
            absTol = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, getTol, Vf, pseudoLevel, absTol, ml.ml_sub(ml.ml_get(dom, 4), ml.ml_get(dom, 3)), tech)
            absTol = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, getTol, Wf, pseudoLevel, absTol, ml.ml_sub(ml.ml_get(dom, 6), ml.ml_get(dom, 5)), tech)
            absTol = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, Uf, 0)
            QU = _out_0
            _out_0, _out_1 = ml.ml_call_nargout(2, DEIM, QU)
            I = _out_0
            QUI = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, Vf, 0)
            QV = _out_0
            _out_0, _out_1 = ml.ml_call_nargout(2, DEIM, QV)
            J = _out_0
            QVJ = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, Wf, 0)
            QW = _out_0
            _out_0, _out_1 = ml.ml_call_nargout(2, DEIM, QW)
            K = _out_0
            QWK = _out_1
            tmpCore = invtprod(evalTensor(I, J, K, ff, vectorize), QUI, QVJ, QWK)
            colScaling = ml.max(ml.abs(tmpCore), ml.ml_empty(), ml.ml_horzcat(2, 3))
            rowScaling = ml.max(ml.abs(tmpCore), ml.ml_empty(), ml.ml_horzcat(1, 3))
            tubeScaling = ml.squeeze(ml.max(ml.abs(tmpCore), ml.ml_empty(), ml.ml_horzcat(1, 2)))
            f = ml.ml_setfield(f, 'cols', ml.ml_dispatch('simplify', chebfun(ml.ml_mtimes(QU, ml.diag(colScaling)), ml.ml_horzcat(ml.ml_get(dom, 1), ml.ml_get(dom, 2)), pref)))
            f = ml.ml_setfield(f, 'rows', ml.ml_dispatch('simplify', chebfun(ml.ml_mtimes(QV, ml.diag(rowScaling)), ml.ml_horzcat(ml.ml_get(dom, 3), ml.ml_get(dom, 4)), pref)))
            f = ml.ml_setfield(f, 'tubes', ml.ml_dispatch('simplify', chebfun(ml.ml_mtimes(QW, ml.diag(tubeScaling)), ml.ml_horzcat(ml.ml_get(dom, 5), ml.ml_get(dom, 6)), pref)))
            f = ml.ml_setfield(f, 'cols', ml.ml_dispatch('simplify', ml.ml_getfield(f, 'cols'), ml.ml_getfield(pref, 'chebfuneps'), 'globaltol'))
            f = ml.ml_setfield(f, 'rows', ml.ml_dispatch('simplify', ml.ml_getfield(f, 'rows'), ml.ml_getfield(pref, 'chebfuneps'), 'globaltol'))
            f = ml.ml_setfield(f, 'tubes', ml.ml_dispatch('simplify', ml.ml_getfield(f, 'tubes'), ml.ml_getfield(pref, 'chebfuneps'), 'globaltol'))
            f = ml.ml_setfield(f, 'core', invtprod(tmpCore, ml.diag(colScaling), ml.diag(rowScaling), ml.diag(tubeScaling)))
        if ml.ml_bool((ml.ml_bool(passSampleTest) and ml.ml_bool(ml.ml_le(restarts, maxRestarts)))):
            sampleOP = (lambda op=op, vectorize=vectorize: ml.ml_anon((lambda x, y, z: evaluate(op, x, y, z, vectorize)), '@(x,y,z)evaluate(op,x,y,z,vectorize)'))()
            happy = _priv_sampleTest(f, sampleOP, absTol, vectorize)
        else:
            happy = 1
        if ml.ml_bool(ml.ml_not(happy)):
            if ml.ml_bool(ml.ml_eq(ml.ml_add(restarts, 1), maxRestarts)):
                ml.warning('chebfun3f: max number of restarts reached')
                return f
            n = ml.ml_set_cow(n, ml.ml_add(ml.floor(ml.ml_mpower(ml.sqrt(2), ml.ml_add(ml.floor(ml.ml_mtimes(2, ml.log2(ml.ml_get(n, 1)))), 1))), 1), 1)
            n = ml.ml_set_cow(n, ml.ml_add(ml.floor(ml.ml_mpower(ml.sqrt(2), ml.ml_add(ml.floor(ml.ml_mtimes(2, ml.log2(ml.ml_get(n, 2)))), 1))), 1), 2)
            n = ml.ml_set_cow(n, ml.ml_add(ml.floor(ml.ml_mpower(ml.sqrt(2), ml.ml_add(ml.floor(ml.ml_mtimes(2, ml.log2(ml.ml_get(n, 3)))), 1))), 1), 3)
            restarts = ml.ml_add(restarts, 1)
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.ml_get(r, 1), 1)) or ml.ml_bool(ml.ml_gt(ml.ml_get(r, 2), 1)))) or ml.ml_bool(ml.ml_gt(ml.ml_get(r, 2), 1)))):
                if ml.ml_bool(ml.ml_lt(ml.ml_get(r, 1), 3)):
                    r = ml.ml_set_cow(r, ml.max(6, ml.ml_mtimes(2, ml.ml_get(r, 3))), 3)
                    r = ml.ml_set_cow(r, ml.max(6, ml.ml_mtimes(2, ml.ml_get(r, 2))), 2)
                elif ml.ml_bool(ml.ml_lt(ml.ml_get(r, 2), 2)):
                    r = ml.ml_set_cow(r, ml.max(6, ml.ml_mtimes(2, ml.ml_get(r, 1))), 1)
                    r = ml.ml_set_cow(r, ml.max(6, ml.ml_mtimes(2, ml.ml_get(r, 3))), 3)
                elif ml.ml_bool(ml.ml_lt(ml.ml_get(r, 3), 2)):
                    r = ml.ml_set_cow(r, ml.max(6, ml.ml_mtimes(2, ml.ml_get(r, 1))), 1)
                    r = ml.ml_set_cow(r, ml.max(6, ml.ml_mtimes(2, ml.ml_get(r, 2))), 2)
            r = ml.ml_set_cow(r, ml.max(ml.ml_get(r, 1), 3), 1)
            r = ml.ml_set_cow(r, ml.max(ml.ml_get(r, 2), 3), 2)
            r = ml.ml_set_cow(r, ml.max(ml.ml_get(r, 3), 3), 3)
    return f

def evalTensor(I: Any = _UNSET, J: Any = _UNSET, K: Any = _UNSET, ff: Any = _UNSET, vectorize: Any = _UNSET) -> Any:
    T = ml.ml_empty()
    x = ml.ml_empty()
    y = ml.ml_empty()
    z = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(vectorize, 0)):
        n = ml.ml_horzcat(ml.numel(I), ml.numel(J), ml.numel(K))
        x = ml.zeros(ml.ml_horzcat(ml.ml_get(n, 1), 1, 1))
        x = ml.ml_set_cow(x, I, ml.ML_COLON, 1, 1)
        X = ml.repmat(x, 1, ml.ml_get(n, 2), ml.ml_get(n, 3))
        y = ml.zeros(ml.ml_horzcat(1, ml.ml_get(n, 2), 1))
        y = ml.ml_set_cow(y, J, 1, ml.ML_COLON, 1)
        Y = ml.repmat(y, ml.ml_get(n, 1), 1, ml.ml_get(n, 3))
        z = ml.zeros(ml.ml_horzcat(1, 1, ml.ml_get(n, 3)))
        z = ml.ml_set_cow(z, K, 1, 1, ml.ML_COLON)
        Z = ml.repmat(z, ml.ml_get(n, 1), ml.ml_get(n, 2), 1)
        if ml.ml_bool(ml.ml_gt(ml.numel(X), 0)):
            T = ml.ml_get(ff, X, Y, Z)
        else:
            T = ml.ml_empty()
    else:
        T = ml.zeros(ml.size(I, 2), ml.size(J, 2), ml.size(K, 2))
        for i in ml.ml_iter(ml.ml_colon(1, ml.size(I, 2))):
            for j in ml.ml_iter(ml.ml_colon(1, ml.size(J, 2))):
                for k in ml.ml_iter(ml.ml_colon(1, ml.size(K, 2))):
                    T = ml.ml_set_cow(T, ml.ml_get(ff, ml.ml_get(I, i), ml.ml_get(J, j), ml.ml_get(K, k)), i, j, k)
    return T

def ACA(A: Any = _UNSET, tol: Any = _UNSET, maxIter: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        Ac = ml.ml_empty()
        At = ml.ml_empty()
        Ar = ml.ml_empty()
        rowInd = ml.ml_empty()
        colInd = ml.ml_empty()
        rowInd = ml.ml_empty()
        colInd = ml.ml_empty()
        Aoriginal = A
        for iter in ml.ml_iter(ml.ml_colon(1, maxIter)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.ml_get(A, ml.ML_COLON)))
            error = _out_0
            I2 = _out_1
            if ml.ml_bool((ml.ml_bool(ml.isempty(error)) or ml.ml_bool(ml.ml_lt(error, tol)))):
                Ac = ml.ml_get(Aoriginal, ml.ML_COLON, colInd)
                Ar = ml.ml_ctranspose(ml.ml_get(Aoriginal, rowInd, ml.ML_COLON))
                At = ml.ml_get(Aoriginal, rowInd, colInd)
                return ml.ml_return_n(_nargout, Ac, At, Ar, rowInd, colInd)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ind2sub, ml.size(A), I2)
            I = _out_0
            J = _out_1
            rowInd = ml.ml_horzcat(rowInd, I)
            colInd = ml.ml_horzcat(colInd, J)
            A = ml.ml_sub(A, ml.ml_rdivide(ml.ml_mtimes(ml.ml_get(A, ml.ML_COLON, J), ml.ml_get(A, I, ml.ML_COLON)), ml.ml_get(A, I, J)))
        Ac = ml.ml_get(Aoriginal, ml.ML_COLON, colInd)
        Ar = ml.ml_ctranspose(ml.ml_get(Aoriginal, rowInd, ml.ML_COLON))
        At = ml.ml_get(Aoriginal, rowInd, colInd)
        return ml.ml_return_n(_nargout, Ac, At, Ar, rowInd, colInd)

def DEIM(U: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        indices = ml.ml_empty()
        UI = ml.ml_empty()
        indices = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.ml_get(U, ml.ML_COLON, 1)))
        I = _out_1
        indices = ml.ml_horzcat(indices, I)
        for l in ml.ml_iter(ml.ml_colon(2, ml.size(U, 2))):
            c = ml.ml_mldivide(ml.ml_get(U, indices, ml.ml_colon(1, ml.ml_sub(l, 1))), ml.ml_get(U, indices, l))
            r = ml.ml_sub(ml.ml_get(U, ml.ML_COLON, l), ml.ml_mtimes(ml.ml_get(U, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(l, 1))), c))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(r))
            I = _out_1
            indices = ml.ml_horzcat(indices, I)
        if ml.ml_bool(ml.ml_gt(_nargout, 1)):
            UI = ml.ml_get(U, indices, ml.ML_COLON)
        return ml.ml_return_n(_nargout, indices, UI)

def createCT2(W: Any = _UNSET, data: Any = _UNSET) -> Any:
    if data is not _UNSET:
        data = ml.ml_copy(data)
    ct2 = ml.ml_empty()
    data = ml.ml_setfield(data, 'vscale', ml.max(ml.abs(ml.ml_get(W, ml.ML_COLON))))
    ct2 = chebtech2(W, data)
    ct2 = ml.ml_setfield(ct2, 'coeffs', ml.sum(ml.abs(ml.ml_getfield(ct2, 'coeffs')), 2))
    return ct2

def happinessCheck3(U: Any = _UNSET, V: Any = _UNSET, W: Any = _UNSET, dom: Any = _UNSET, pref: Any = _UNSET, tech: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        resolvedU = ml.ml_empty()
        resolvedV = ml.ml_empty()
        resolvedW = ml.ml_empty()
        UChebtech = ml.ml_empty()
        VChebtech = ml.ml_empty()
        WChebtech = ml.ml_empty()
        fiber1Data = ml.ml_empty()
        fiber2Data = ml.ml_empty()
        fiber3Data = ml.ml_empty()
        resolvedU = 1
        resolvedV = 1
        resolvedW = 1
        if ml.ml_bool(ml.ml_gt(ml.numel(U), 0)):
            vsclU = ml.max(ml.abs(ml.ml_get(U, ml.ML_COLON, 1)))
            fiber1Data = ml.ml_setfield(fiber1Data, 'hscale', ml.norm(ml.ml_get(dom, ml.ml_colon(5, 6)), ml.inf))
            fiber1Data = ml.ml_setfield(fiber1Data, 'vscale', vsclU)
            UChebtech = tech.make(U, fiber1Data)
            UChebtech = ml.ml_setfield(UChebtech, 'coeffs', ml.sum(ml.abs(ml.ml_getfield(UChebtech, 'coeffs')), 2))
            resolvedU = ml.ml_dispatch('happinessCheck', UChebtech, ml.ml_empty(), ml.ml_getfield(UChebtech, 'coeffs'), ml.ml_empty(), pref)
        if ml.ml_bool(ml.ml_gt(ml.numel(V), 0)):
            vsclV = ml.max(ml.abs(ml.ml_get(V, ml.ML_COLON, 1)))
            fiber2Data = ml.ml_setfield(fiber2Data, 'hscale', ml.norm(ml.ml_get(dom, ml.ml_colon(1, 2)), ml.inf))
            fiber2Data = ml.ml_setfield(fiber2Data, 'vscale', vsclV)
            VChebtech = tech.make(V, fiber2Data)
            VChebtech = ml.ml_setfield(VChebtech, 'coeffs', ml.sum(ml.abs(ml.ml_getfield(VChebtech, 'coeffs')), 2))
            resolvedV = ml.ml_dispatch('happinessCheck', VChebtech, ml.ml_empty(), ml.ml_getfield(VChebtech, 'coeffs'), ml.ml_empty(), pref)
        if ml.ml_bool(ml.ml_gt(ml.numel(W), 0)):
            vsclW = ml.max(ml.abs(ml.ml_get(W, ml.ML_COLON, 1)))
            fiber3Data = ml.ml_setfield(fiber3Data, 'hscale', ml.norm(ml.ml_get(dom, ml.ml_colon(3, 4)), ml.inf))
            fiber3Data = ml.ml_setfield(fiber3Data, 'vscale', vsclW)
            WChebtech = tech.make(W, fiber3Data)
            WChebtech = ml.ml_setfield(WChebtech, 'coeffs', ml.sum(ml.abs(ml.ml_getfield(WChebtech, 'coeffs')), 2))
            resolvedW = ml.ml_dispatch('happinessCheck', WChebtech, ml.ml_empty(), ml.ml_getfield(WChebtech, 'coeffs'), ml.ml_empty(), pref)
        return ml.ml_return_n(_nargout, resolvedU, resolvedV, resolvedW)

def getTol(M: Any = _UNSET, pseudoLevel: Any = _UNSET, tolOld: Any = _UNSET, domDiff: Any = _UNSET, tech: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        relTol = ml.ml_empty()
        absTol = ml.ml_empty()
        gradNorms = ml.ml_empty()
        relTol = ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_mpower(ml.size(M, 1), ml.ml_mrdivide(4, 5))), pseudoLevel)
        vscale = ml.max(ml.abs(ml.ml_get(M, ml.ML_COLON)))
        cheb = ml.ml_anon((lambda i, n: ml.ml_neg(ml.cos(ml.ml_mrdivide(ml.ml_times(ml.ml_sub(i, 1), ml.pi), ml.ml_sub(n, 1))))), '@(i,n)-cos((i-1).*pi/(n-1))')
        if ml.ml_bool(ml.isa(tech, 'trigtech')):
            cheb = ml.ml_anon((lambda i, n: ml.ml_add(ml.ml_neg(1), ml.ml_mtimes(ml.ml_mrdivide(ml.ml_sub(i, 1), n), 2))), '@(i,n)-1+(i-1)/(n)*2')
        points = ml.ml_colon(1, ml.size(M, 1))
        points = ml.ml_get(cheb, points, ml.size(M, 1))
        gradNorms = ml.zeros(ml.ml_horzcat(1, ml.size(M, 1)))
        for i in ml.ml_iter(ml.ml_colon(1, ml.size(M, 2))):
            gradNorms = ml.ml_set_cow(gradNorms, ml.max(ml.abs(ml.ml_rdivide(ml.diff(ml.ml_get(M, ml.ML_COLON, i)), ml.ml_ctranspose(ml.diff(points))))), i)
        gradNorms = ml.max(gradNorms)
        absTol = ml.ml_mtimes(ml.max(ml.max(ml.ml_times(domDiff, gradNorms)), vscale), relTol)
        absTol = ml.max(ml.ml_horzcat(absTol, tolOld, pseudoLevel))
        return ml.ml_return_n(_nargout, relTol, absTol)

def initializeIndexRandomly(r: Any = _UNSET, maxVal: Any = _UNSET, restarts: Any = _UNSET) -> Any:
    X = ml.ml_empty()
    box = ml.floor(ml.ml_mrdivide(maxVal, r))
    X = ml.ml_empty()
    rngprev = ml.rng()
    ml.rng(ml.ml_add(16051821, restarts), 'twister')
    for i in ml.ml_iter(ml.ml_colon(1, r)):
        val = ml.ml_add(ml.ml_mtimes(i, box), ml.randi(box, 1))
        X = ml.ml_horzcat(X, val)
    ml.rng(rngprev)
    return X

def invtprod(X: Any = _UNSET, U: Any = _UNSET, V: Any = _UNSET, W: Any = _UNSET) -> Any:
    n = ml.ml_horzcat(ml.size(X, 1), ml.size(X, 2), ml.size(X, 3))
    m = ml.ml_horzcat(ml.size(U, 1), ml.size(V, 1), ml.size(W, 1))
    X = ml.reshape(ml.ml_mldivide(U, ml.reshape(X, ml.ml_horzcat(ml.ml_get(n, 1), ml.ml_mtimes(ml.ml_get(n, 2), ml.ml_get(n, 3))))), ml.ml_horzcat(ml.ml_get(m, 1), ml.ml_get(n, 2), ml.ml_get(n, 3)))
    X = ml.permute(ml.reshape(ml.ml_mldivide(V, ml.reshape(ml.permute(X, ml.ml_horzcat(2, 1, 3)), ml.ml_horzcat(ml.ml_get(n, 2), ml.ml_mtimes(ml.ml_get(m, 1), ml.ml_get(n, 3))))), ml.ml_horzcat(ml.ml_get(m, 2), ml.ml_get(m, 1), ml.ml_get(n, 3))), ml.ml_horzcat(2, 1, 3))
    X = ml.permute(ml.reshape(ml.ml_mldivide(W, ml.reshape(ml.permute(X, ml.ml_horzcat(3, 2, 1)), ml.ml_horzcat(ml.ml_get(n, 3), ml.ml_mtimes(ml.ml_get(m, 2), ml.ml_get(m, 1))))), ml.ml_horzcat(ml.ml_get(m, 3), ml.ml_get(m, 2), ml.ml_get(m, 1))), ml.ml_horzcat(3, 2, 1))
    return X

def evaluate(oper: Any = _UNSET, xx: Any = _UNSET, yy: Any = _UNSET, zz: Any = _UNSET, flag: Any = _UNSET) -> Any:
    vals = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(flag, 1)):
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isvector(xx)) and ml.ml_bool(ml.isvector(yy)))) and ml.ml_bool(ml.isvector(zz)))):
            vals = ml.zeros(ml.size(xx))
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.size(xx, 1), 1)) and ml.ml_bool(ml.ml_gt(ml.size(xx, 2), 1)))):
                xx = ml.ml_transpose(xx)
                yy = ml.ml_transpose(yy)
                zz = ml.ml_transpose(zz)
            for ii in ml.ml_iter(ml.ml_colon(1, ml.size(xx, 1))):
                vals = ml.ml_set_cow(vals, ml.ml_get(oper, ml.ml_get(xx, ii, 1), ml.ml_get(yy, ii, 1), ml.ml_get(zz, ii, 1)), ii)
        else:
            vals = ml.zeros(ml.size(xx, 1), ml.size(yy, 2), ml.size(zz, 3))
            for ii in ml.ml_iter(ml.ml_colon(1, ml.size(xx, 1))):
                for jj in ml.ml_iter(ml.ml_colon(1, ml.size(yy, 2))):
                    for kk in ml.ml_iter(ml.ml_colon(1, ml.size(zz, 3))):
                        vals = ml.ml_set_cow(vals, ml.feval(oper, ml.ml_get(xx, ii, 1, 1), ml.ml_get(yy, 1, jj, 1), ml.ml_get(zz, 1, 1, kk)), ii, jj, kk)
    else:
        vals = ml.feval(oper, xx, yy, zz)
        if ml.ml_bool(ml.ml_ne(ml.size(vals), ml.size(xx))):
            vals = ml.ml_transpose(vals)
    return vals
