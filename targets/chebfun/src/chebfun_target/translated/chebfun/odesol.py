"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/odesol.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def odesol(sol: Any = _UNSET, dom: Any = _UNSET, opt: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (sol, dom, opt) if _a is not _UNSET])
        varargout = ml.ml_cell()
        absTol = ml.ml_empty()
        p = ml.ml_empty()
        relTol = ml.ml_empty()
        vscale = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            opt = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isempty(opt)) and ml.ml_bool(ml.isfield(sol, 'extdata')))) and ml.ml_bool(ml.isfield(ml.ml_getfield(sol, 'extdata'), 'options')))):
            opt = ml.ml_getfield(ml.ml_getfield(ml.ml_get(sol, 1), 'extdata'), 'options')
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(opt))) and ml.ml_bool(ml.isfield(opt, 'happinessCheck')))):
            checker = ml.ml_getfield(opt, 'happinessCheck')
        else:
            checker = ml.ml_getfield(cheboppref(), 'happinessCheck')
        vscale = ml.max(ml.abs(ml.ml_array(ml.ml_getfield(ml.ml_get(sol, ml.ML_COLON), 'y'))), ml.ml_empty(), 2)
        numCols = ml.size(ml.ml_getfield(ml.ml_get(sol, 1), 'y'), 1)
        if ml.ml_bool(ml.ml_eq(ml.length(sol), 1)):
            devalFun = (lambda sol=sol: (lambda x: ml.ml_transpose(ml.deval(sol, x))))()
        else:
            dfun = (lambda sol: (lambda sol=sol: (lambda x: ml.ml_transpose(ml.deval(sol, x))))())
            devalFun = ml.arrayfun(dfun, sol, 'uniformOutput', ml.false)
        relTol = ml.ml_mtimes(1e-6, ml.ones(numCols, 1))
        absTol = ml.ml_mtimes(1e-6, ml.ones(numCols, 1))
        if ml.ml_bool(ml.ml_not(ml.isempty(opt))):
            if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(opt, 'RelTol')))):
                relTol = ml.ml_mtimes(ml.ml_getfield(opt, 'RelTol'), ml.ones(numCols, 1))
            if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(opt, 'AbsTol')))):
                if ml.ml_bool(ml.ml_eq(ml.length(ml.ml_getfield(opt, 'AbsTol')), 1)):
                    absTol = ml.ml_mtimes(ml.ml_getfield(opt, 'AbsTol'), ml.ones(numCols, 1))
                else:
                    absTol = ml.ml_getfield(opt, 'AbsTol')
        idx = ml.ml_eq(vscale, 0)
        relTol = ml.ml_set_cow(relTol, ml.ml_empty(), idx)
        absTol = ml.ml_set_cow(absTol, ml.ml_empty(), idx)
        vscale = ml.ml_set_cow(vscale, ml.ml_empty(), idx)
        relTol = ml.max(ml.ml_get(relTol, ml.ML_COLON), ml.ml_rdivide(ml.ml_get(absTol, ml.ML_COLON), ml.ml_get(vscale, ml.ML_COLON)))
        if ml.ml_bool(ml.isempty(relTol)):
            relTol = ml.eps
        p = chebfunpref()
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(p, 'techPrefs'), 'chebfuneps', ml.max(relTol))
        p = ml.ml_setfield(p, 'techPrefs', _nested_tmp)
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(p, 'techPrefs'), 'happinessCheck', checker)
        p = ml.ml_setfield(p, 'techPrefs', _nested_tmp)
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(p, 'techPrefs'), 'sampleTest', 0)
        p = ml.ml_setfield(p, 'techPrefs', _nested_tmp)
        _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(p, 'splitPrefs'), 'splitMaxLength', 20000)
        p = ml.ml_setfield(p, 'splitPrefs', _nested_tmp)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, dom)
        dom = _out_0
        idx = _out_1
        if ml.ml_bool(ml.ml_gt(ml.ml_get(idx, 1), ml.ml_get(idx, 2))):
            devalFun = ml.fliplr(devalFun)
        s = ml.warning('query', 'CHEBFUN:CHEBFUN:constructor:notResolved')
        ml.warning('off', 'CHEBFUN:CHEBFUN:constructor:notResolved')
        y = chebfun(devalFun, dom, 'novectorcheck', p)
        if ml.ml_bool(ml.ml_not(ml.ml_getfield(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(y, 'funs', False), 1), 'onefun'), 'ishappy'))):
            y = chebfun(devalFun, dom, 'novectorcheck', p, 'splitting', 'on')
            happyCheck = (lambda fun: ml.ml_getfield(ml.ml_getfield(fun, 'onefun'), 'ishappy'))
            if ml.ml_bool(ml.ml_not(ml.all(ml.cellfun(happyCheck, ml.ml_getfield(y, 'funs'))))):
                ml.warning('CHEBFUN:CHEBFUN:odesol:notResolved', 'Function not resolved with splitting on, using %d pts.', ml.ml_getfield(ml.ml_getfield(p, 'splitPrefs'), 'splitMaxLength'))
        ml.warning(ml.ml_getfield(s, 'state'), 'CHEBFUN:CHEBFUN:constructor:notResolved')
        if ml.ml_bool(ml.ml_gt(_nargout, 1)):
            t = chebfun((lambda t: t), ml.ml_getfield(y, 'domain'))
            varargout = ml.ml_cell((t, y))
        else:
            varargout = ml.ml_cell((y,))
        return ml.ml_unpack_varargout(varargout, _nargout)
