"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts3 = LazySymbol('chebfun_nd.translated.chebpts3', 'chebpts3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isa(f, 'chebfun3'))):
        h = ml.ml_add(g, f)
    elif ml.ml_bool((ml.ml_bool(ml.isempty(g)) or ml.ml_bool(ml.isempty(f)))):
        h = chebfun3()
    elif ml.ml_bool(ml.isa(g, 'double')):
        g = chebfun3(g, ml.ml_getfield(f, 'domain'))
        h = ml.ml_add(f, g)
    elif ml.ml_bool(ml.ml_not(ml.isa(g, 'chebfun3'))):
        ml.error('CHEBFUN:CHEBFUN3:plus:unknown', ml.ml_horzcat("Undefined function 'plus' for input arguments of type %s ", 'and %s.'), ml.class_(f), ml.class_(g))
    else:
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', f, g))):
            ml.error('CHEBFUN:CHEBFUN3:plus:domain', 'Inconsistent domains.')
        if ml.ml_bool(ml.ml_dispatch('iszero', f)):
            h = g
        elif ml.ml_bool(ml.ml_dispatch('iszero', g)):
            h = f
        else:
            m = 51
            if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_dispatch('isPeriodicTech', f))) and ml.ml_bool(ml.ml_not(ml.ml_dispatch('isPeriodicTech', g))))) or ml.ml_bool((ml.ml_bool(ml.ml_dispatch('isPeriodicTech', f)) and ml.ml_bool(ml.ml_dispatch('isPeriodicTech', g)))))):
                hVals = ml.ml_add(ml.ml_dispatch('sample', f, m, m, m), ml.ml_dispatch('sample', g, m, m, m))
            else:
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts3, m, m, m, ml.ml_getfield(f, 'domain'))
                xxf = _out_0
                yyf = _out_1
                zzf = _out_2
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, chebpts3, m, m, m, ml.ml_getfield(g, 'domain'))
                xxg = _out_0
                yyg = _out_1
                zzg = _out_2
                hVals = ml.ml_add(ml.feval(f, xxf, yyf, zzf), ml.feval(g, xxg, yyg, zzg))
            hVscale = ml.max(ml.abs(ml.ml_get(hVals, ml.ML_COLON)))
            vscaleFG = ml.ml_horzcat(ml.ml_dispatch('vscale', f), ml.ml_dispatch('vscale', g))
            kappa = ml.ml_mrdivide(ml.sum(vscaleFG), hVscale)
            pref = chebfunpref()
            prefStruct = ml.ml_getfield(pref, 'cheb3Prefs')
            eps = ml.ml_getfield(prefStruct, 'chebfun3eps')
            tol = ml.ml_mtimes(eps, kappa)
            h = chebfun3((lambda f=f, g=g: ml.ml_anon((lambda x, y, z: ml.ml_add(ml.feval(f, x, y, z), ml.feval(g, x, y, z))), '@(x,y,z)feval(f,x,y,z)+feval(g,x,y,z)'))(), ml.ml_getfield(f, 'domain'), 'eps', tol)
    return h

def compressed_plus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    h = ml.ml_empty()
    allCores = ml.ml_empty()
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', f)
    fCore = _out_0
    fCols = _out_1
    fRows = _out_2
    fTubes = _out_3
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', g)
    gCore = _out_0
    gCols = _out_1
    gRows = _out_2
    gTubes = _out_3
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, f)
    r1f = _out_0
    r2f = _out_1
    r3f = _out_2
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, g)
    r1g = _out_0
    r2g = _out_1
    r3g = _out_2
    allCols = ml.ml_horzcat(fCols, gCols)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, allCols)
    QCols = _out_0
    RCols = _out_1
    allRows = ml.ml_horzcat(fRows, gRows)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, allRows)
    QRows = _out_0
    RRows = _out_1
    allTubes = ml.ml_horzcat(fTubes, gTubes)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, allTubes)
    QTubes = _out_0
    RTubes = _out_1
    allCores = ml.zeros(ml.ml_add(r1f, r1g), ml.ml_add(r2f, r2g), ml.ml_add(r3f, r3g))
    allCores = ml.ml_set_cow(allCores, fCore, ml.ml_colon(1, r1f), ml.ml_colon(1, r2f), ml.ml_colon(1, r3f))
    allCores = ml.ml_set_cow(allCores, gCore, ml.ml_colon(ml.ml_add(r1f, 1), ml.ml_end(allCores, 0, 3)), ml.ml_colon(ml.ml_add(r2f, 1), ml.ml_end(allCores, 1, 3)), ml.ml_colon(ml.ml_add(r3f, 1), ml.ml_end(allCores, 2, 3)))
    allCores = chebfun3.txm(chebfun3.txm(chebfun3.txm(allCores, RCols, 1), RRows, 2), RTubes, 3)
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, chebfun3.discreteHOSVD, allCores)
    core = _out_0
    U1 = _out_1
    U2 = _out_2
    U3 = _out_3
    vf = ml.ml_dispatch('vscale', f)
    vg = ml.ml_dispatch('vscale', g)
    vscl = ml.max(vf, vg)
    idx1 = ml.find(ml.ml_gt(hosv(core, 1), ml.ml_mtimes(ml.eps, vscl)), 1, 'last')
    idx2 = ml.find(ml.ml_gt(hosv(core, 2), ml.ml_mtimes(ml.eps, vscl)), 1, 'last')
    idx3 = ml.find(ml.ml_gt(hosv(core, 3), ml.ml_mtimes(ml.eps, vscl)), 1, 'last')
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isempty(idx1)) or ml.ml_bool(ml.isempty(idx1)))) or ml.ml_bool(ml.isempty(idx1)))):
        h = chebfun3(0)
        return h
    QCols = ml.ml_get(QCols, ml.ML_COLON, ml.ml_colon(1, idx1))
    U1 = ml.ml_get(U1, ml.ml_colon(1, idx1), ml.ml_colon(1, idx1))
    QRows = ml.ml_get(QRows, ml.ML_COLON, ml.ml_colon(1, idx2))
    U2 = ml.ml_get(U2, ml.ml_colon(1, idx2), ml.ml_colon(1, idx2))
    QTubes = ml.ml_get(QTubes, ml.ML_COLON, ml.ml_colon(1, idx3))
    U3 = ml.ml_get(U3, ml.ml_colon(1, idx3), ml.ml_colon(1, idx3))
    core = ml.ml_get(core, ml.ml_colon(1, idx1), ml.ml_colon(1, idx2), ml.ml_colon(1, idx3))
    h = f
    h = ml.ml_setfield(h, 'cols', ml.ml_mtimes(QCols, U1))
    h = ml.ml_setfield(h, 'rows', ml.ml_mtimes(QRows, U2))
    h = ml.ml_setfield(h, 'tubes', ml.ml_mtimes(QTubes, U3))
    h = ml.ml_setfield(h, 'core', core)
    return h

def hosv(T: Any = _UNSET, n: Any = _UNSET) -> Any:
    sv = ml.ml_empty()
    sv = ml.zeros(ml.size(T, n), 1)
    if ml.ml_bool(ml.ml_eq(n, 1)):
        for i in ml.ml_iter(ml.ml_colon(1, ml.size(T, n))):
            sv = ml.ml_set_cow(sv, ml.norm(ml.squeeze(ml.ml_get(T, i, ml.ML_COLON, ml.ML_COLON)), 'fro'), i)
    elif ml.ml_bool(ml.ml_eq(n, 2)):
        for i in ml.ml_iter(ml.ml_colon(1, ml.size(T, n))):
            sv = ml.ml_set_cow(sv, ml.norm(ml.squeeze(ml.ml_get(T, ml.ML_COLON, i, ml.ML_COLON)), 'fro'), i)
    elif ml.ml_bool(ml.ml_eq(n, 3)):
        for i in ml.ml_iter(ml.ml_colon(1, ml.size(T, n))):
            sv = ml.ml_set_cow(sv, ml.norm(ml.ml_get(T, ml.ML_COLON, ml.ML_COLON, i), 'fro'), i)
    return sv
