"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/chebfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebfunroot = LazySymbol('chebfun_target.translated.chebfunroot', 'chebfunroot')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
fun = LazySymbol('chebfun_target.translated.fun._class', 'fun')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class chebfun(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.domain = ml.ml_empty()
        obj.funs = ml.ml_empty()
        obj.pointValues = ml.ml_empty()
        obj.isTransposed = 0

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'chebfun'):
            return getattr(_arg0_cls, 'chebfun')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(f: Any, *_varargin: Any) -> Any:
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        pref = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 0)) or ml.ml_bool(ml.isempty(ml.ml_cell_get(varargin, 1))))):
            return f
        if ml.ml_bool((ml.ml_bool(ml.iscell(ml.ml_cell_get(varargin, 1))) and ml.ml_bool(ml.all(ml.cellfun((lambda x: ml.isa(x, 'fun')), ml.ml_cell_get(varargin, 1)))))):
            if ml.ml_bool(ml.ml_gt(_nargin, 1)):
                ml.error('CHEBFUN:CHEBFUN:chebfun:nargin', 'Only one input is allowed when passing an array of FUNs.')
            f = ml.ml_setfield(f, 'funs', ml.ml_cell_get(varargin, 1))
            dom = ml.cellfun((lambda fun: ml.get(fun, 'domain')), ml.ml_getfield(f, 'funs'), 'uniformOutput', ml.false)
            f = ml.ml_setfield(f, 'domain', ml.unique(ml.ml_array(ml.ml_cell_get(dom, ml.ML_COLON))))
            f = ml.ml_setfield(f, 'pointValues', chebfun.getValuesAtBreakpoints(ml.ml_getfield(f, 'funs'), ml.ml_getfield(f, 'domain')))
            return f
        _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, parseInputs, *(varargin[0] if varargin else ()))
        op = _out_0
        dom = _out_1
        data = _out_2
        pref = _out_3
        flags = _out_4
        if ml.ml_bool(ml.ml_getfield(flags, 'done')):
            ml.throwAsCaller(ml.MException('', ''))
        if ml.ml_bool((ml.ml_bool(ml.isa(op, 'chebfun')) and ml.ml_bool(ml.ml_getfield(flags, 'trunc')))):
            f = op
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, chebfun.constructor, op, dom, data, pref)
            f = ml.ml_setfield(f, 'funs', _out_0)
            f = ml.ml_setfield(f, 'domain', _out_1)
            if ml.ml_bool(ml.ml_getfield(flags, 'doubleLength')):
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'fixedLength', ml.ml_sub(ml.ml_mtimes(2, ml.length(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1))), 1))
                pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
                _out_0, _out_1 = ml.ml_call_nargout(2, chebfun.constructor, op, dom, data, pref)
                f = ml.ml_setfield(f, 'funs', _out_0)
                f = ml.ml_setfield(f, 'domain', _out_1)
            f = ml.ml_setfield(f, 'pointValues', chebfun.getValuesAtBreakpoints(ml.ml_getfield(f, 'funs'), ml.ml_getfield(f, 'domain'), op))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.setdiff, ml.ml_getfield(f, 'domain'), dom)
            ignored = _out_0
            index = _out_1
            f = ml.ml_dispatch('merge', f, ml.ml_transpose(ml.ml_get(index, ml.ML_COLON)), pref)
        if ml.ml_bool(ml.ml_getfield(flags, 'trunc')):
            f = ml.ml_dispatch('truncate', f, ml.ml_getfield(flags, 'trunc'))
        return f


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

def parseInputs(op: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (op,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if op is not _UNSET:
            op = ml.ml_copy(op)
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        dom = ml.ml_empty()
        data = ml.ml_empty()
        pref = ml.ml_empty()
        flags = ml.ml_empty()
        args = ml.ml_empty()
        keywordPrefs = ml.ml_empty()
        def parseOp(op: Any = _UNSET) -> Any:
            nonlocal pref
            if ml.ml_bool(ml.ischar(op)):
                op = str2op(op)
            if ml.ml_bool((ml.ml_bool(doVectorCheck) and ml.ml_bool(ml.isa(op, 'function_handle')))):
                op = vectorCheck(op, dom, vectorize)
            if ml.ml_bool(ml.isa(op, 'chebfun')):
                if ml.ml_bool(ml.ml_getfield(op, 'isTransposed')):
                    op = ml.ml_ctranspose(op)
                op = (lambda op=op: (lambda x: ml.feval(op, x)))()
            if ml.ml_bool((ml.ml_bool(ml.isa(op, 'function_handle')) and ml.ml_bool(ml.ml_getfield(pref, 'enableFunqui')))):
                if ml.ml_bool((ml.ml_bool(ml.isfield(ml.ml_getfield(pref, 'techPrefs'), 'fixedLength')) and ml.ml_bool(ml.ml_not(ml.isnan(ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'fixedLength')))))):
                    x = ml.ml_transpose(ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, ml.ml_end(dom, 0, 1)), ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'fixedLength')))
                    op = ml.feval(op, x)
                    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(pref, 'techPrefs'), 'fixedLength', ml.NaN)
                    pref = ml.ml_setfield(pref, 'techPrefs', _nested_tmp)
            return op

        flags = ml.struct()
        flags = ml.ml_setfield(flags, 'done', ml.false)
        flags = ml.ml_setfield(flags, 'doubleLength', ml.false)
        flags = ml.ml_setfield(flags, 'trunc', ml.false)
        if ml.ml_bool(ml.strncmp(op, '--', 2)):
            if ml.ml_bool(ml.strcmpi(op, '--update')):
                chebfun.update()
            elif ml.ml_bool(ml.strcmpi(op, '--update-devel')):
                chebfun.update('development')
            elif ml.ml_bool(ml.strcmpi(op, '--version')):
                installDir = chebfunroot()
                fid = ml.fopen(ml.fullfile(installDir, 'Contents.m'), 'r')
                ml.fgetl(fid)
                str_ = ml.fgetl(fid)
                ml.disp(ml.ml_horzcat('Chebfun ', ml.ml_get(str_, ml.ml_colon(3, ml.ml_end(str_, 0, 1)))))
                ml.fclose(fid)
            else:
                ml.error('CHEBFUN:parseInputs:unknown', 'Unknow command %s.', op)
            dom = ml.ml_empty()
            data = ml.struct()
            pref = ml.ml_empty()
            flags = ml.ml_setfield(flags, 'done', ml.true)
            return ml.ml_return_n(_nargout, op, dom, data, pref, flags)
        data = ml.ml_setfield(data, 'hscale', ml.ml_empty())
        data = ml.ml_setfield(data, 'vscale', ml.ml_empty())
        data = ml.ml_setfield(data, 'exponents', ml.ml_empty())
        data = ml.ml_setfield(data, 'singType', ml.ml_empty())
        args = varargin
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            pref = chebfunpref()
        domainWasPassed = ml.false
        if ml.ml_bool(ml.ml_not(ml.isempty(args))):
            if ml.ml_bool((ml.ml_bool(ml.isnumeric(ml.ml_cell_get(args, 1))) and ml.ml_bool((ml.ml_bool(ml.ml_ge(ml.length(ml.ml_cell_get(args, 1)), 2)) or ml.ml_bool(ml.isempty(ml.ml_cell_get(args, 1))))))):
                dom = ml.ml_cell_get(args, 1)
                args = ml.ml_set_cow(args, ml.ml_empty(), 1)
                domainWasPassed = ml.true
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(args, 1), 'domain')):
                dom = ml.double(ml.ml_cell_get(args, 1))
                args = ml.ml_set_cow(args, ml.ml_empty(), 1)
                domainWasPassed = ml.true
        keywordPrefs = ml.struct()
        prefWasPassed = ml.false
        isPeriodic = ml.false
        vectorize = ml.false
        doVectorCheck = ml.true
        while ml.ml_bool(ml.ml_not(ml.isempty(args))):
            if ml.ml_bool((ml.ml_bool(ml.isstruct(ml.ml_cell_get(args, 1))) or ml.ml_bool(ml.isa(ml.ml_cell_get(args, 1), 'chebfunpref')))):
                if ml.ml_bool(ml.ml_not(prefWasPassed)):
                    pref = chebfunpref(ml.ml_cell_get(args, 1))
                    prefWasPassed = ml.true
                    args = ml.ml_set_cow(args, ml.ml_empty(), 1)
                else:
                    ml.error('CHEBFUN:CHEBFUN:parseInputs:twoPrefs', 'Multiple preference inputs are not allowed.')
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'equi')):
                keywordPrefs = ml.ml_setfield(keywordPrefs, 'enableFunqui', ml.true)
                args = ml.ml_set_cow(args, ml.ml_empty(), 1)
            elif ml.ml_bool((ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'vectorize')) or ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'vectorise')))):
                vectorize = ml.true
                args = ml.ml_set_cow(args, ml.ml_empty(), 1)
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'novectorcheck')):
                doVectorCheck = ml.false
                args = ml.ml_set_cow(args, ml.ml_empty(), 1)
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'vectorcheck')):
                doVectorCheck = ml.strcmpi(ml.ml_cell_get(args, 2), 'on')
                args = ml.ml_set_cow(args, ml.ml_empty(), ml.ml_colon(1, 2))
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'doublelength')):
                flags = ml.ml_setfield(flags, 'doubleLength', ml.true)
                args = ml.ml_set_cow(args, ml.ml_empty(), 1)
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'turbo')):
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(keywordPrefs, 'techPrefs'), 'useTurbo', ml.true)
                keywordPrefs = ml.ml_setfield(keywordPrefs, 'techPrefs', _nested_tmp)
                args = ml.ml_set_cow(args, ml.ml_empty(), 1)
            elif ml.ml_bool((ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'coeffs')) and ml.ml_bool(ml.isnumeric(op)))):
                op = ml.ml_cell((ml.ml_cell((ml.ml_empty(), op)),))
                args = ml.ml_set_cow(args, ml.ml_empty(), 1)
            elif ml.ml_bool((ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'coeffs')) and ml.ml_bool(ml.iscell(op)))):
                ml.error('CHEBFUN:CHEBFUN:parseInputs:coeffcell', 'Cannot construct CHEBFUN from a cell array of coefficients.')
            elif ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(args, 1), ml.ml_cell(('periodic', 'trig'))))):
                isPeriodic = ml.true
                args = ml.ml_set_cow(args, ml.ml_empty(), 1)
            elif ml.ml_bool(ml.strncmpi(ml.ml_cell_get(args, 1), 'truncate', 5)):
                flags = ml.ml_setfield(flags, 'trunc', ml.ml_cell_get(args, 2))
                args = ml.ml_set_cow(args, ml.ml_empty(), ml.ml_colon(1, 2))
                keywordPrefs = ml.ml_setfield(keywordPrefs, 'splitting', ml.true)
            elif ml.ml_bool((ml.ml_bool(ml.isnumeric(ml.ml_cell_get(args, 1))) and ml.ml_bool(ml.isscalar(ml.ml_cell_get(args, 1))))):
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(keywordPrefs, 'techPrefs'), 'fixedLength', ml.ml_cell_get(args, 1))
                keywordPrefs = ml.ml_setfield(keywordPrefs, 'techPrefs', _nested_tmp)
                args = ml.ml_set_cow(args, ml.ml_empty(), 1)
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'splitting')):
                if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 2), 'on')):
                    keywordPrefs = ml.ml_setfield(keywordPrefs, 'splitting', ml.true)
                elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 2), 'off')):
                    keywordPrefs = ml.ml_setfield(keywordPrefs, 'splitting', ml.false)
                else:
                    ml.error('CHEBFUN:CHEBFUN:parseInputs:badSplitting', ml.ml_horzcat("Invalid value for 'splitting' in Chebfun construction.\\n", "Valid options are 'on' or 'off'."))
                args = ml.ml_set_cow(args, ml.ml_empty(), ml.ml_colon(1, 2))
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'minsamples')):
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(keywordPrefs, 'techPrefs'), 'minSamples', ml.ml_cell_get(args, 2))
                keywordPrefs = ml.ml_setfield(keywordPrefs, 'techPrefs', _nested_tmp)
                args = ml.ml_set_cow(args, ml.ml_empty(), ml.ml_colon(1, 2))
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'blowup')):
                if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 2), 'off')):
                    keywordPrefs = ml.ml_setfield(keywordPrefs, 'blowup', 0)
                else:
                    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(ml.ml_cell_get(args, 2))) and ml.ml_bool(ml.ml_eq(ml.ml_cell_get(args, 2), 1)))) or ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 2), 'on')))):
                        keywordPrefs = ml.ml_setfield(keywordPrefs, 'blowup', 1)
                        data = ml.ml_setfield(data, 'singType', ml.ml_cell(('pole',)))
                    elif ml.ml_bool(ml.ml_eq(ml.ml_cell_get(args, 2), 2)):
                        keywordPrefs = ml.ml_setfield(keywordPrefs, 'blowup', 1)
                        data = ml.ml_setfield(data, 'singType', ml.ml_cell(('sing',)))
                    else:
                        ml.error('CHEBFUN:CHEBFUN:parseInputs:badBlowupOption', "Invalid value for 'blowup' option.")
                args = ml.ml_set_cow(args, ml.ml_empty(), ml.ml_colon(1, 2))
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'vscale')):
                data = ml.ml_setfield(data, 'vscale', ml.ml_cell_get(args, 2))
                args = ml.ml_set_cow(args, ml.ml_empty(), ml.ml_colon(1, 2))
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'hscale')):
                data = ml.ml_setfield(data, 'hscale', ml.ml_cell_get(args, 2))
                args = ml.ml_set_cow(args, ml.ml_empty(), ml.ml_colon(1, 2))
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'singType')):
                data = ml.ml_setfield(data, 'singType', ml.ml_cell_get(args, 2))
                args = ml.ml_set_cow(args, ml.ml_empty(), ml.ml_colon(1, 2))
            elif ml.ml_bool((ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'exps')) or ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'exponents')))):
                data = ml.ml_setfield(data, 'exponents', ml.ml_cell_get(args, 2))
                args = ml.ml_set_cow(args, ml.ml_empty(), ml.ml_colon(1, 2))
            elif ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(args, 1), 'chebkind'))):
                if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(ml.ml_cell_get(args, 2))) and ml.ml_bool(ml.ml_eq(ml.ml_cell_get(args, 2), 1)))) or ml.ml_bool((ml.ml_bool(ml.ischar(ml.ml_cell_get(args, 2))) and ml.ml_bool(ml.strncmpi(ml.ml_cell_get(args, 2), '1st', 1)))))):
                    keywordPrefs = ml.ml_setfield(keywordPrefs, 'tech', chebtech1)
                elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(ml.ml_cell_get(args, 2))) and ml.ml_bool(ml.ml_eq(ml.ml_cell_get(args, 2), 2)))) or ml.ml_bool((ml.ml_bool(ml.ischar(ml.ml_cell_get(args, 2))) and ml.ml_bool(ml.strncmpi(ml.ml_cell_get(args, 2), '2nd', 1)))))):
                    keywordPrefs = ml.ml_setfield(keywordPrefs, 'tech', chebtech2)
                else:
                    ml.error('CHEBFUN:CHEBFUN:parseInputs:badChebkind', "Invalid value for 'chebkind' option.")
                args = ml.ml_set_cow(args, ml.ml_empty(), ml.ml_colon(1, 2))
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'resampling')):
                if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 2), 'on')):
                    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(keywordPrefs, 'techPrefs'), 'refinementFunction', 'resampling')
                    keywordPrefs = ml.ml_setfield(keywordPrefs, 'techPrefs', _nested_tmp)
                elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 2), 'off')):
                    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(keywordPrefs, 'techPrefs'), 'refinementFunction', 'nested')
                    keywordPrefs = ml.ml_setfield(keywordPrefs, 'techPrefs', _nested_tmp)
                else:
                    ml.error('CHEBFUN:CHEBFUN:parseInputs:badResampling', "Invalid value for 'resampling' option. Must be 'on' or 'off'.")
                args = ml.ml_set_cow(args, ml.ml_empty(), ml.ml_colon(1, 2))
            elif ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(args, 1), 'eps'))):
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(keywordPrefs, 'techPrefs'), 'chebfuneps', ml.ml_cell_get(args, 2))
                keywordPrefs = ml.ml_setfield(keywordPrefs, 'techPrefs', _nested_tmp)
                args = ml.ml_set_cow(args, ml.ml_empty(), ml.ml_colon(1, 2))
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'maxdegree')):
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(keywordPrefs, 'techPrefs'), 'maxLength', ml.ml_cell_get(args, 2))
                keywordPrefs = ml.ml_setfield(keywordPrefs, 'techPrefs', _nested_tmp)
                args = ml.ml_set_cow(args, ml.ml_empty(), ml.ml_colon(1, 2))
            elif ml.ml_bool(ml.any(ml.strcmpi(ml.ml_cell_get(args, 1), ml.ml_cell(('splitLength', 'splitdegree'))))):
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(keywordPrefs, 'splitPrefs'), 'splitLength', ml.ml_cell_get(args, 2))
                keywordPrefs = ml.ml_setfield(keywordPrefs, 'splitPrefs', _nested_tmp)
                args = ml.ml_set_cow(args, ml.ml_empty(), ml.ml_colon(1, 2))
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(args, 1), 'splitMaxLength')):
                _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(keywordPrefs, 'splitPrefs'), 'splitMaxLength', ml.ml_cell_get(args, 2))
                keywordPrefs = ml.ml_setfield(keywordPrefs, 'splitPrefs', _nested_tmp)
                args = ml.ml_set_cow(args, ml.ml_empty(), ml.ml_colon(1, 2))
            elif ml.ml_bool(ml.ischar(ml.ml_cell_get(args, 1))):
                if ml.ml_bool(ml.ml_lt(ml.length(args), 2)):
                    ml.error('CHEBFUN:CHEBFUN:parseInputs:noPrefValue', ml.ml_horzcat("Value for '", ml.ml_cell_get(args, 1), "' preference was not supplied."))
                setattr(keywordPrefs, str(ml.ml_cell_get(args, 1)), ml.ml_cell_get(args, 2))
                args = ml.ml_set_cow(args, ml.ml_empty(), ml.ml_colon(1, 2))
            else:
                if ml.ml_bool(ml.isnumeric(ml.ml_cell_get(args, 1))):
                    ml.error('CHEBFUN:CHEBFUN:parseInputs:badInputNumeric', ml.ml_horzcat('Could not parse input argument sequence.\\n', '(Perhaps the construction domain is not the second ', 'argument?)'))
                else:
                    ml.error('CHEBFUN:CHEBFUN:parseInputs:badInput', 'Could not parse input argument sequence.')
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isnumeric(op))) and ml.ml_bool(ml.isfield(keywordPrefs, 'enableFunqui')))) and ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isfield(keywordPrefs, 'techPrefs'))) or ml.ml_bool((ml.ml_bool(ml.isfield(keywordPrefs, 'techPrefs')) and ml.ml_bool(ml.ml_not(ml.isfield(ml.ml_getfield(keywordPrefs, 'techPrefs'), 'fixedLength'))))))))):
            ml.error('CHEBFUN:CHEBFUN:parseInputs:equi', "'equi' flag requires the number of points to be specified.")
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.iscell(op)) and ml.ml_bool(ml.iscell(ml.ml_cell_get(op, 1))))) and ml.ml_bool(ml.isfield(keywordPrefs, 'tech')))) and ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(keywordPrefs, 'tech')))))):
            ml.error('CHEBFUN:CHEBFUN:parseInputs:coeffschebkind', ml.ml_horzcat(" 'coeffs' and 'chebkind' should not be ", 'specified simultaneously.'))
        if ml.ml_bool(prefWasPassed):
            pref = chebfunpref(pref, keywordPrefs)
        else:
            pref = chebfunpref(keywordPrefs)
        if ml.ml_bool((ml.ml_bool(ml.ml_not(domainWasPassed)) or ml.ml_bool(ml.isempty(dom)))):
            if ml.ml_bool(ml.isa(op, 'chebfun')):
                dom = ml.ml_horzcat(ml.ml_get(ml.ml_getfield(op, 'domain', False), 1), ml.ml_get(ml.ml_getfield(op, 'domain', False), ml.ml_end(ml.ml_getfield(op, 'domain', False), 0, 1)))
            else:
                dom = ml.ml_getfield(pref, 'domain')
        numIntervals = ml.ml_sub(ml.numel(dom), 1)
        if ml.ml_bool((ml.ml_bool(ml.ml_getfield(pref, 'splitting')) and ml.ml_bool(ml.ml_getfield(flags, 'doubleLength')))):
            ml.error('CHEBFUN:CHEBFUN:parseInputs:doubleLengthSplitting', 'doubleLength not supported with splitting on.')
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.length(dom), 2)) and ml.ml_bool(ml.ml_getfield(flags, 'doubleLength')))):
            ml.error('CHEBFUN:CHEBFUN:parseInputs:doubleLengthBreakpoints', 'doubleLength not supported on domains with breakpoints.')
        if ml.ml_bool(isPeriodic):
            pref = ml.ml_setfield(pref, 'tech', trigtech)
            pref = ml.ml_setfield(pref, 'splitting', ml.false)
            pref = ml.ml_setfield(pref, 'enableFunqui', ml.false)
            if ml.ml_bool(ml.ml_gt(ml.numel(dom), 2)):
                ml.error('CHEBFUN:parseInputs:periodic', "'periodic' or 'trig' option is only supported for smooth domains.")
        if ml.ml_bool(ml.iscell(op)):
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(op))):
                op = ml.ml_cell_set(op, parseOp(ml.ml_cell_get(op, k)), k)
        else:
            op = parseOp(op)
        if ml.ml_bool((ml.ml_bool(ml.any(ml.ml_getfield(data, 'exponents'))) or ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(data, 'singType')))))):
            pref = ml.ml_setfield(pref, 'blowup', ml.true)
        if ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(data, 'singType')), 1)):
            singType = ml.ml_cell_get(ml.ml_getfield(data, 'singType', False), 1)
            data = ml.ml_setfield(data, 'singType', ml.cell(1, ml.ml_mtimes(2, numIntervals)))
            for j in ml.ml_iter(ml.ml_colon(1, ml.ml_mtimes(2, numIntervals))):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(data, 'singType'), singType, j)
                data = ml.ml_setfield(data, 'singType', _nested_tmp)
        elif ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(data, 'singType')))) and ml.ml_bool(ml.ml_ne(ml.numel(ml.ml_getfield(data, 'singType')), ml.ml_mtimes(2, numIntervals))))):
            ml.error('CHEBFUN:CHEBFUN:parseInputs:badExponents', 'The number of the exponents is inappropriate.')
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(data, 'exponents')))):
            exps = ml.ml_getfield(data, 'exponents')
            nExps = ml.numel(exps)
            if ml.ml_bool(ml.ml_eq(nExps, 1)):
                exps = ml.ml_mtimes(exps, ml.ones(1, ml.ml_mtimes(2, numIntervals)))
            elif ml.ml_bool(ml.ml_eq(nExps, 2)):
                exps = ml.ml_horzcat(ml.ml_get(exps, 1), ml.zeros(1, ml.ml_mtimes(2, ml.ml_sub(numIntervals, 1))), ml.ml_get(exps, 2))
            elif ml.ml_bool(ml.ml_eq(nExps, ml.ml_add(numIntervals, 1))):
                exps = ml.ml_get(exps, ml.ceil(ml.ml_colon(1, ml.ml_sub(nExps, 0.5), 0.5)))
            elif ml.ml_bool(ml.ml_ne(nExps, ml.ml_mtimes(2, numIntervals))):
                ml.error('CHEBFUN:CHEBFUN:chebfun:parseInputs', 'Invalid length for vector of exponents.')
            data = ml.ml_setfield(data, 'exponents', exps)
        dom = ml.double(dom)
        return ml.ml_return_n(_nargout, op, dom, data, pref, flags)

def vectorCheck(op: Any = _UNSET, dom: Any = _UNSET, vectorize: Any = _UNSET) -> Any:
    y = ml.ml_get(dom, ml.ml_horzcat(1, ml.ml_end(dom, 0, 1)))
    y = ml.ml_get(y, ml.ML_COLON)
    y = ml.ml_add(y, ml.ml_mrdivide(ml.ml_times(ml.ml_vertcat(1, ml.ml_neg(1)), ml.diff(y)), 200))
    if ml.ml_bool(vectorize):
        op = vec(op, ml.ml_get(y, 1))
    try:
        v = ml.ml_get(op, y)
        sv = ml.size(v)
        sy = ml.size(y)
        if ml.ml_bool(ml.ml_eq(ml.ml_get(sv, 1), ml.ml_get(sy, 1))):
            if ml.ml_bool(ml.ml_eq(ml.ml_get(sv, 2), ml.ml_get(sy, 1))):
                v = ml.ml_get(op, ml.ml_get(y, 1))
                if ml.ml_bool(ml.ml_gt(ml.size(v, 1), 1)):
                    op = (lambda op=op: (lambda x: ml.ml_transpose(ml.ml_get(op, x))))()
                    ml.warning('CHEBFUN:CHEBFUN:vectorCheck:transpose', ml.ml_horzcat('Chebfun input should return a COLUMN array.\\n', 'Attempting to transpose.'))
                elif ml.ml_bool(ml.ml_ne(ml.size(v, 2), ml.ml_get(sv, 2))):
                    ml.error('CHEBFUN:CHEBFUN:vectorCheck:numColumns', 'Number of columns increases with length(x).')
        elif ml.ml_bool(ml.all(ml.ml_eq(sv, 1))):
            op = (lambda op=op: (lambda x: ml.repmat(ml.ml_get(op, x), ml.length(x), 1)))()
        elif ml.ml_bool(ml.any(ml.ml_eq(sv, ml.ml_get(sy, 1)))):
            if ml.ml_bool(ml.ml_eq(ml.any(sv), 1)):
                v = ml.ml_get(op, ml.ml_get(y, 1))
                if ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), sv))):
                    op = (lambda op=op: (lambda x: ml.repmat(ml.ml_get(op, x), ml.length(x), 1)))()
                    return op
            if ml.ml_bool(ml.ml_gt(ml.size(ml.ml_get(op, y), 1), 1)):
                op = (lambda op=op: (lambda x: ml.ml_transpose(ml.ml_get(op, x))))()
                ml.warning('CHEBFUN:CHEBFUN:vectorCheck:transpose', ml.ml_horzcat('Chebfun input should return a COLUMN array.\\n', 'Attempting to transpose.'))
            else:
                op = vectorCheck(op, dom, 1)
        elif ml.ml_bool(ml.any(ml.ml_eq(sv, 1))):
            op = (lambda op=op: (lambda x: ml.repmat(ml.ml_get(op, x), ml.length(x), 1)))()
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        if ml.ml_bool(vectorize):
            ml.rethrow(ME)
        else:
            op = vectorCheck(op, dom, 1)
    return op

def vec(op: Any = _UNSET, y: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    def loopWrapperScalar(x: Any = _UNSET) -> Any:
        v = ml.ml_empty()
        v = ml.zeros(ml.size(x))
        for j in ml.ml_iter(ml.ml_colon(1, ml.numel(v))):
            v = ml.ml_set_cow(v, ml.ml_get(op, ml.ml_get(x, j)), j)
        return v

    def loopWrapperArray(x: Any = _UNSET) -> Any:
        v = ml.ml_empty()
        numCol = ml.size(ml.ml_get(op, ml.ml_get(x, 1)), 2)
        numRow = ml.size(x, 1)
        v = ml.zeros(numRow, numCol)
        for j in ml.ml_iter(ml.ml_colon(1, numRow)):
            v = ml.ml_set_cow(v, ml.ml_get(op, ml.ml_get(x, j)), j, ml.ML_COLON)
        return v

    opy = ml.ml_get(op, y)
    if ml.ml_bool(ml.any(ml.ml_gt(ml.size(opy), 1))):
        g = loopWrapperArray
    else:
        g = loopWrapperScalar
    return g

# --- Bound standalone @ClassName/*.m methods ---
from . import abs as _m_abs
chebfun.abs = _m_abs.abs
from . import acos as _m_acos
chebfun.acos = _m_acos.acos
from . import acosd as _m_acosd
chebfun.acosd = _m_acosd.acosd
from . import acosh as _m_acosh
chebfun.acosh = _m_acosh.acosh
from . import acot as _m_acot
chebfun.acot = _m_acot.acot
from . import acotd as _m_acotd
chebfun.acotd = _m_acotd.acotd
from . import acoth as _m_acoth
chebfun.acoth = _m_acoth.acoth
from . import acsc as _m_acsc
chebfun.acsc = _m_acsc.acsc
from . import acscd as _m_acscd
chebfun.acscd = _m_acscd.acscd
from . import acsch as _m_acsch
chebfun.acsch = _m_acsch.acsch
from . import addBreaks as _m_addBreaks
chebfun.addBreaks = _m_addBreaks.addBreaks
from . import addBreaksAtRoots as _m_addBreaksAtRoots
chebfun.addBreaksAtRoots = _m_addBreaksAtRoots.addBreaksAtRoots
from . import airy as _m_airy
chebfun.airy = _m_airy.airy
from . import all as _m_all
chebfun.all = _m_all.all
from . import and_ as _m_and_
chebfun.and_ = _m_and_.and_
from . import angle as _m_angle
chebfun.angle = _m_angle.angle
from . import any as _m_any
chebfun.any = _m_any.any
from . import arcLength as _m_arcLength
chebfun.arcLength = _m_arcLength.arcLength
from . import asec as _m_asec
chebfun.asec = _m_asec.asec
from . import asecd as _m_asecd
chebfun.asecd = _m_asecd.asecd
from . import asech as _m_asech
chebfun.asech = _m_asech.asech
from . import asin as _m_asin
chebfun.asin = _m_asin.asin
from . import asind as _m_asind
chebfun.asind = _m_asind.asind
from . import asinh as _m_asinh
chebfun.asinh = _m_asinh.asinh
from . import assignColumns as _m_assignColumns
chebfun.assignColumns = _m_assignColumns.assignColumns
from . import atan as _m_atan
chebfun.atan = _m_atan.atan
from . import atan2 as _m_atan2
chebfun.atan2 = _m_atan2.atan2
from . import atan2d as _m_atan2d
chebfun.atan2d = _m_atan2d.atan2d
from . import atand as _m_atand
chebfun.atand = _m_atand.atand
from . import atanh as _m_atanh
chebfun.atanh = _m_atanh.atanh
from . import besselh as _m_besselh
chebfun.besselh = _m_besselh.besselh
from . import besseli as _m_besseli
chebfun.besseli = _m_besseli.besseli
from . import besselj as _m_besselj
chebfun.besselj = _m_besselj.besselj
from . import besselk as _m_besselk
chebfun.besselk = _m_besselk.besselk
from . import bessely as _m_bessely
chebfun.bessely = _m_bessely.bessely
from . import bvp4c as _m_bvp4c
chebfun.bvp4c = _m_bvp4c.bvp4c
from . import bvp5c as _m_bvp5c
chebfun.bvp5c = _m_bvp5c.bvp5c
from . import cat as _m_cat
chebfun.cat = _m_cat.cat
from . import ceil as _m_ceil
chebfun.ceil = _m_ceil.ceil
from . import cell2quasi as _m_cell2quasi
chebfun.cell2quasi = staticmethod(_m_cell2quasi.cell2quasi)
from . import cf as _m_cf
chebfun.cf = _m_cf.cf
from . import changeTech as _m_changeTech
chebfun.changeTech = _m_changeTech.changeTech
from . import cheb2cell as _m_cheb2cell
chebfun.cheb2cell = _m_cheb2cell.cheb2cell
from . import cheb2quasi as _m_cheb2quasi
chebfun.cheb2quasi = _m_cheb2quasi.cheb2quasi
from . import chebcoeffs as _m_chebcoeffs
chebfun.chebcoeffs = _m_chebcoeffs.chebcoeffs
from . import chebellipseplot as _m_chebellipseplot
chebfun.chebellipseplot = _m_chebellipseplot.chebellipseplot
from . import chebpade as _m_chebpade
chebfun.chebpade = _m_chebpade.chebpade
from . import chebpoly as _m_chebpoly
chebfun.chebpoly = _m_chebpoly.chebpoly
from . import chebtune as _m_chebtune
chebfun.chebtune = _m_chebtune.chebtune
from . import circconv as _m_circconv
chebfun.circconv = _m_circconv.circconv
from . import complex as _m_complex
chebfun.complex = _m_complex.complex
from . import compose as _m_compose
chebfun.compose = _m_compose.compose
from . import cond as _m_cond
chebfun.cond = _m_cond.cond
from . import conj as _m_conj
chebfun.conj = _m_conj.conj
from . import constructODEsol as _m_constructODEsol
chebfun.constructODEsol = staticmethod(_m_constructODEsol.constructODEsol)
from . import constructor as _m_constructor
chebfun.constructor = staticmethod(_m_constructor.constructor)
from . import conv as _m_conv
chebfun.conv = _m_conv.conv
from . import cos as _m_cos
chebfun.cos = _m_cos.cos
from . import cosd as _m_cosd
chebfun.cosd = _m_cosd.cosd
from . import cosh as _m_cosh
chebfun.cosh = _m_cosh.cosh
from . import cot as _m_cot
chebfun.cot = _m_cot.cot
from . import cotd as _m_cotd
chebfun.cotd = _m_cotd.cotd
from . import coth as _m_coth
chebfun.coth = _m_coth.coth
from . import cov as _m_cov
chebfun.cov = _m_cov.cov
from . import csc as _m_csc
chebfun.csc = _m_csc.csc
from . import cscd as _m_cscd
chebfun.cscd = _m_cscd.cscd
from . import csch as _m_csch
chebfun.csch = _m_csch.csch
from . import ctranspose as _m_ctranspose
chebfun.ctranspose = _m_ctranspose.ctranspose
from . import cummax as _m_cummax
chebfun.cummax = _m_cummax.cummax
from . import cummin as _m_cummin
chebfun.cummin = _m_cummin.cummin
from . import cumprod as _m_cumprod
chebfun.cumprod = _m_cumprod.cumprod
from . import cumsum as _m_cumsum
chebfun.cumsum = _m_cumsum.cumsum
from . import dct as _m_dct
chebfun.dct = staticmethod(_m_dct.dct)
from . import define as _m_define
chebfun.define = _m_define.define
from . import defineInterval as _m_defineInterval
chebfun.defineInterval = _m_defineInterval.defineInterval
from . import definePoint as _m_definePoint
chebfun.definePoint = _m_definePoint.definePoint
from . import deflationFun as _m_deflationFun
chebfun.deflationFun = _m_deflationFun.deflationFun
from . import deriv as _m_deriv
chebfun.deriv = _m_deriv.deriv
from . import diag as _m_diag
chebfun.diag = _m_diag.diag
from . import diff as _m_diff
chebfun.diff = _m_diff.diff
from . import dimCheck as _m_dimCheck
chebfun.dimCheck = _m_dimCheck.dimCheck
from . import dirac as _m_dirac
chebfun.dirac = _m_dirac.dirac
from . import dispData as _m_dispData
chebfun.dispData = _m_dispData.dispData
from . import dlt as _m_dlt
chebfun.dlt = staticmethod(_m_dlt.dlt)
from . import domain as _m_domain
chebfun.domain = _m_domain.domain
from . import domainCheck as _m_domainCheck
chebfun.domainCheck = _m_domainCheck.domainCheck
from . import dst as _m_dst
chebfun.dst = staticmethod(_m_dst.dst)
from . import ellipj as _m_ellipj
chebfun.ellipj = _m_ellipj.ellipj
from . import ellipke as _m_ellipke
chebfun.ellipke = _m_ellipke.ellipke
from . import end as _m_end
chebfun.end = _m_end.end
from . import eq as _m_eq
chebfun.eq = _m_eq.eq
from . import erf as _m_erf
chebfun.erf = _m_erf.erf
from . import erfc as _m_erfc
chebfun.erfc = _m_erfc.erfc
from . import erfcinv as _m_erfcinv
chebfun.erfcinv = _m_erfcinv.erfcinv
from . import erfcx as _m_erfcx
chebfun.erfcx = _m_erfcx.erfcx
from . import erfinv as _m_erfinv
chebfun.erfinv = _m_erfinv.erfinv
from . import exp as _m_exp
chebfun.exp = _m_exp.exp
from . import expm1 as _m_expm1
chebfun.expm1 = _m_expm1.expm1
from . import extractColumns as _m_extractColumns
chebfun.extractColumns = _m_extractColumns.extractColumns
from . import feval as _m_feval
chebfun.feval = _m_feval.feval
from . import find as _m_find
chebfun.find = _m_find.find
from . import fix as _m_fix
chebfun.fix = _m_fix.fix
from . import fliplr as _m_fliplr
chebfun.fliplr = _m_fliplr.fliplr
from . import flipud as _m_flipud
chebfun.flipud = _m_flipud.flipud
from . import floor as _m_floor
chebfun.floor = _m_floor.floor
from . import fracDiff as _m_fracDiff
chebfun.fracDiff = _m_fracDiff.fracDiff
from . import fracInt as _m_fracInt
chebfun.fracInt = _m_fracInt.fracInt
from . import fred as _m_fred
chebfun.fred = _m_fred.fred
from . import fzero as _m_fzero
chebfun.fzero = _m_fzero.fzero
from . import gamma as _m_gamma
chebfun.gamma = _m_gamma.gamma
from . import ge as _m_ge
chebfun.ge = _m_ge.ge
from . import get as _m_get
chebfun.get = _m_get.get
from . import getRootsForBreaks as _m_getRootsForBreaks
chebfun.getRootsForBreaks = _m_getRootsForBreaks.getRootsForBreaks
from . import getValuesAtBreakpoints as _m_getValuesAtBreakpoints
chebfun.getValuesAtBreakpoints = staticmethod(_m_getValuesAtBreakpoints.getValuesAtBreakpoints)
from . import gmres as _m_gmres
chebfun.gmres = _m_gmres.gmres
from . import gt as _m_gt
chebfun.gt = _m_gt.gt
from . import heaviside as _m_heaviside
chebfun.heaviside = _m_heaviside.heaviside
from . import horzcat as _m_horzcat
chebfun.horzcat = _m_horzcat.horzcat
from . import hscale as _m_hscale
chebfun.hscale = _m_hscale.hscale
from . import hypot as _m_hypot
chebfun.hypot = _m_hypot.hypot
from . import idct as _m_idct
chebfun.idct = staticmethod(_m_idct.idct)
from . import idlt as _m_idlt
chebfun.idlt = staticmethod(_m_idlt.idlt)
from . import idst as _m_idst
chebfun.idst = staticmethod(_m_idst.idst)
from . import imag as _m_imag
chebfun.imag = _m_imag.imag
from . import innerProduct as _m_innerProduct
chebfun.innerProduct = _m_innerProduct.innerProduct
from . import integral as _m_integral
chebfun.integral = _m_integral.integral
from . import interp1 as _m_interp1
chebfun.interp1 = staticmethod(_m_interp1.interp1)
from . import inufft as _m_inufft
chebfun.inufft = staticmethod(_m_inufft.inufft)
from . import inv as _m_inv
chebfun.inv = _m_inv.inv
from . import isPeriodicTech as _m_isPeriodicTech
chebfun.isPeriodicTech = _m_isPeriodicTech.isPeriodicTech
from . import isQuasi as _m_isQuasi
chebfun.isQuasi = _m_isQuasi.isQuasi
from . import isdelta as _m_isdelta
chebfun.isdelta = _m_isdelta.isdelta
from . import isempty as _m_isempty
chebfun.isempty = _m_isempty.isempty
from . import isequal as _m_isequal
chebfun.isequal = _m_isequal.isequal
from . import isfinite as _m_isfinite
chebfun.isfinite = _m_isfinite.isfinite
from . import ishappy as _m_ishappy
chebfun.ishappy = _m_ishappy.ishappy
from . import isinf as _m_isinf
chebfun.isinf = _m_isinf.isinf
from . import isnan as _m_isnan
chebfun.isnan = _m_isnan.isnan
from . import isreal as _m_isreal
chebfun.isreal = _m_isreal.isreal
from . import issing as _m_issing
chebfun.issing = _m_issing.issing
from . import iszero as _m_iszero
chebfun.iszero = _m_iszero.iszero
from . import jaccoeffs as _m_jaccoeffs
chebfun.jaccoeffs = _m_jaccoeffs.jaccoeffs
from . import join as _m_join
chebfun.join = _m_join.join
from . import jump as _m_jump
chebfun.jump = _m_jump.jump
from . import kron as _m_kron
chebfun.kron = _m_kron.kron
from . import lagrange as _m_lagrange
chebfun.lagrange = staticmethod(_m_lagrange.lagrange)
from . import ldivide as _m_ldivide
chebfun.ldivide = _m_ldivide.ldivide
from . import le as _m_le
chebfun.le = _m_le.le
from . import legcoeffs as _m_legcoeffs
chebfun.legcoeffs = _m_legcoeffs.legcoeffs
from . import length as _m_length
chebfun.length = _m_length.length
from . import log as _m_log
chebfun.log = _m_log.log
from . import log10 as _m_log10
chebfun.log10 = _m_log10.log10
from . import log1p as _m_log1p
chebfun.log1p = _m_log1p.log1p
from . import log2 as _m_log2
chebfun.log2 = _m_log2.log2
from . import logical as _m_logical
chebfun.logical = _m_logical.logical
from . import loglog as _m_loglog
chebfun.loglog = _m_loglog.loglog
from . import lt as _m_lt
chebfun.lt = _m_lt.lt
from . import lu as _m_lu
chebfun.lu = _m_lu.lu
from . import mat2cell as _m_mat2cell
chebfun.mat2cell = _m_mat2cell.mat2cell
from . import max as _m_max
chebfun.max = _m_max.max
from . import mean as _m_mean
chebfun.mean = _m_mean.mean
from . import measure as _m_measure
chebfun.measure = _m_measure.measure
from . import merge as _m_merge
chebfun.merge = _m_merge.merge
from . import min as _m_min
chebfun.min = _m_min.min
from . import minandmax as _m_minandmax
chebfun.minandmax = _m_minandmax.minandmax
from . import minus as _m_minus
chebfun.minus = _m_minus.minus
from . import mldivide as _m_mldivide
chebfun.mldivide = _m_mldivide.mldivide
from . import mod as _m_mod
chebfun.mod = _m_mod.mod
from . import mpower as _m_mpower
chebfun.mpower = _m_mpower.mpower
from . import mrdivide as _m_mrdivide
chebfun.mrdivide = _m_mrdivide.mrdivide
from . import mtimes as _m_mtimes
chebfun.mtimes = _m_mtimes.mtimes
from . import nchoosek as _m_nchoosek
chebfun.nchoosek = _m_nchoosek.nchoosek
from . import ndct as _m_ndct
chebfun.ndct = staticmethod(_m_ndct.ndct)
from . import ne as _m_ne
chebfun.ne = _m_ne.ne
from . import newDomain as _m_newDomain
chebfun.newDomain = _m_newDomain.newDomain
from . import nextpow2 as _m_nextpow2
chebfun.nextpow2 = _m_nextpow2.nextpow2
from . import norm as _m_norm
chebfun.norm = _m_norm.norm
from . import normal as _m_normal
chebfun.normal = _m_normal.normal
from . import normest as _m_normest
chebfun.normest = _m_normest.normest
from . import not_ as _m_not_
chebfun.not_ = _m_not_.not_
from . import nufft as _m_nufft
chebfun.nufft = staticmethod(_m_nufft.nufft)
from . import nufft2 as _m_nufft2
chebfun.nufft2 = staticmethod(_m_nufft2.nufft2)
from . import null as _m_null
chebfun.null = _m_null.null
from . import num2cell as _m_num2cell
chebfun.num2cell = _m_num2cell.num2cell
from . import numColumns as _m_numColumns
chebfun.numColumns = _m_numColumns.numColumns
from . import ode113 as _m_ode113
chebfun.ode113 = staticmethod(_m_ode113.ode113)
from . import ode15s as _m_ode15s
chebfun.ode15s = staticmethod(_m_ode15s.ode15s)
from . import ode45 as _m_ode45
chebfun.ode45 = staticmethod(_m_ode45.ode45)
from . import ode78 as _m_ode78
chebfun.ode78 = staticmethod(_m_ode78.ode78)
from . import ode89 as _m_ode89
chebfun.ode89 = staticmethod(_m_ode89.ode89)
from . import odesol as _m_odesol
chebfun.odesol = staticmethod(_m_odesol.odesol)
from . import or_ as _m_or_
chebfun.or_ = _m_or_.or_
from . import orth as _m_orth
chebfun.orth = _m_orth.orth
from . import overlap as _m_overlap
chebfun.overlap = _m_overlap.overlap
from . import parsePlotStyle as _m_parsePlotStyle
chebfun.parsePlotStyle = staticmethod(_m_parsePlotStyle.parsePlotStyle)
from . import pchip as _m_pchip
chebfun.pchip = staticmethod(_m_pchip.pchip)
from . import pde15s as _m_pde15s
chebfun.pde15s = _m_pde15s.pde15s
from . import pde23t as _m_pde23t
chebfun.pde23t = _m_pde23t.pde23t
from . import pdeSolve as _m_pdeSolve
chebfun.pdeSolve = _m_pdeSolve.pdeSolve
from . import permute as _m_permute
chebfun.permute = _m_permute.permute
from . import pinv as _m_pinv
chebfun.pinv = _m_pinv.pinv
from . import plus as _m_plus
chebfun.plus = _m_plus.plus
from . import poly as _m_poly
chebfun.poly = _m_poly.poly
from . import polyfit as _m_polyfit
chebfun.polyfit = _m_polyfit.polyfit
from . import polyfitL1 as _m_polyfitL1
chebfun.polyfitL1 = _m_polyfitL1.polyfitL1
from . import polyval as _m_polyval
chebfun.polyval = _m_polyval.polyval
from . import pow2 as _m_pow2
chebfun.pow2 = _m_pow2.pow2
from . import power as _m_power
chebfun.power = _m_power.power
from . import prod as _m_prod
chebfun.prod = _m_prod.prod
from . import qr as _m_qr
chebfun.qr = _m_qr.qr
from . import quad as _m_quad
chebfun.quad = _m_quad.quad
from . import quantumstates as _m_quantumstates
chebfun.quantumstates = _m_quantumstates.quantumstates
from . import quasi2cheb as _m_quasi2cheb
chebfun.quasi2cheb = _m_quasi2cheb.quasi2cheb
from . import range as _m_range
chebfun.range = _m_range.range
from . import rank as _m_rank
chebfun.rank = _m_rank.rank
from . import rdivide as _m_rdivide
chebfun.rdivide = _m_rdivide.rdivide
from . import real as _m_real
chebfun.real = _m_real.real
from . import reallog as _m_reallog
chebfun.reallog = _m_reallog.reallog
from . import realpow as _m_realpow
chebfun.realpow = _m_realpow.realpow
from . import realsqrt as _m_realsqrt
chebfun.realsqrt = _m_realsqrt.realsqrt
from . import rem as _m_rem
chebfun.rem = _m_rem.rem
from . import remez as _m_remez
chebfun.remez = _m_remez.remez
from . import removeDeltas as _m_removeDeltas
chebfun.removeDeltas = _m_removeDeltas.removeDeltas
from . import repmat as _m_repmat
chebfun.repmat = _m_repmat.repmat
from . import resetPointValues as _m_resetPointValues
chebfun.resetPointValues = _m_resetPointValues.resetPointValues
from . import residue as _m_residue
chebfun.residue = _m_residue.residue
from . import restrict as _m_restrict
chebfun.restrict = _m_restrict.restrict
from . import roots as _m_roots
chebfun.roots = _m_roots.roots
from . import round as _m_round
chebfun.round = _m_round.round
from . import sample as _m_sample
chebfun.sample = _m_sample.sample
from . import sec as _m_sec
chebfun.sec = _m_sec.sec
from . import secd as _m_secd
chebfun.secd = _m_secd.secd
from . import sech as _m_sech
chebfun.sech = _m_sech.sech
from . import semilogx as _m_semilogx
chebfun.semilogx = _m_semilogx.semilogx
from . import semilogy as _m_semilogy
chebfun.semilogy = _m_semilogy.semilogy
from . import sign as _m_sign
chebfun.sign = _m_sign.sign
from . import simplify as _m_simplify
chebfun.simplify = _m_simplify.simplify
from . import sin as _m_sin
chebfun.sin = _m_sin.sin
from . import sinc as _m_sinc
chebfun.sinc = _m_sinc.sinc
from . import sind as _m_sind
chebfun.sind = _m_sind.sind
from . import sinh as _m_sinh
chebfun.sinh = _m_sinh.sinh
from . import size as _m_size
chebfun.size = _m_size.size
from . import spline as _m_spline
chebfun.spline = staticmethod(_m_spline.spline)
from . import sqrt as _m_sqrt
chebfun.sqrt = _m_sqrt.sqrt
from . import std as _m_std
chebfun.std = _m_std.std
from . import subsasgn as _m_subsasgn
chebfun.subsasgn = _m_subsasgn.subsasgn
from . import subspace as _m_subspace
chebfun.subspace = _m_subspace.subspace
from . import subsref as _m_subsref
chebfun.subsref = _m_subsref.subsref
from . import sum as _m_sum
chebfun.sum = _m_sum.sum
from . import svd as _m_svd
chebfun.svd = _m_svd.svd
from . import tan as _m_tan
chebfun.tan = _m_tan.tan
from . import tand as _m_tand
chebfun.tand = _m_tand.tand
from . import tanh as _m_tanh
chebfun.tanh = _m_tanh.tanh
from . import thresholdBreakpointValues as _m_thresholdBreakpointValues
chebfun.thresholdBreakpointValues = _m_thresholdBreakpointValues.thresholdBreakpointValues
from . import times as _m_times
chebfun.times = _m_times.times
from . import tolUnion as _m_tolUnion
chebfun.tolUnion = staticmethod(_m_tolUnion.tolUnion)
from . import tolUnique as _m_tolUnique
chebfun.tolUnique = staticmethod(_m_tolUnique.tolUnique)
from . import transpose as _m_transpose
chebfun.transpose = _m_transpose.transpose
from . import trigcoeffs as _m_trigcoeffs
chebfun.trigcoeffs = _m_trigcoeffs.trigcoeffs
from . import trigpade as _m_trigpade
chebfun.trigpade = _m_trigpade.trigpade
from . import trigremez as _m_trigremez
chebfun.trigremez = _m_trigremez.trigremez
from . import truncate as _m_truncate
chebfun.truncate = _m_truncate.truncate
from . import tweakDomain as _m_tweakDomain
chebfun.tweakDomain = _m_tweakDomain.tweakDomain
from . import uminus as _m_uminus
chebfun.uminus = _m_uminus.uminus
from . import unwrap as _m_unwrap
chebfun.unwrap = _m_unwrap.unwrap
from . import uplus as _m_uplus
chebfun.uplus = _m_uplus.uplus
from . import vander as _m_vander
chebfun.vander = _m_vander.vander
from . import var as _m_var
chebfun.var = _m_var.var
from . import vertcat as _m_vertcat
chebfun.vertcat = _m_vertcat.vertcat
from . import volt as _m_volt
chebfun.volt = _m_volt.volt
from . import vscale as _m_vscale
chebfun.vscale = _m_vscale.vscale
from . import whichInterval as _m_whichInterval
chebfun.whichInterval = staticmethod(_m_whichInterval.whichInterval)
from . import why as _m_why
chebfun.why = _m_why.why
from . import xor as _m_xor
chebfun.xor = _m_xor.xor

# --- Auto-wired Python operator dunders ---
def _dunder_add(self: Any, other: Any) -> Any:
    return chebfun.plus(self, other)
def _dunder_radd(self: Any, other: Any) -> Any:
    return chebfun.plus(other, self)
chebfun.__add__ = _dunder_add
chebfun.__radd__ = _dunder_radd
def _dunder_sub(self: Any, other: Any) -> Any:
    return chebfun.minus(self, other)
def _dunder_rsub(self: Any, other: Any) -> Any:
    return chebfun.minus(other, self)
chebfun.__sub__ = _dunder_sub
chebfun.__rsub__ = _dunder_rsub
chebfun.__neg__ = lambda self: chebfun.uminus(self)
chebfun.__pos__ = lambda self: chebfun.uplus(self)
def _dunder_mul(self: Any, other: Any) -> Any:
    if isinstance(other, chebfun):
        return chebfun.times(self, other)
    return chebfun.mtimes(self, other)
def _dunder_rmul(self: Any, other: Any) -> Any:
    return chebfun.mtimes(other, self)
chebfun.__mul__ = _dunder_mul
chebfun.__rmul__ = _dunder_rmul
chebfun.__matmul__ = lambda self, other: chebfun.mtimes(self, other)
def _dunder_truediv(self: Any, other: Any) -> Any:
    if isinstance(other, chebfun):
        return chebfun.rdivide(self, other)
    return chebfun.mrdivide(self, other)
def _dunder_rtruediv(self: Any, other: Any) -> Any:
    return chebfun.rdivide(other, self)
chebfun.__truediv__ = _dunder_truediv
chebfun.__rtruediv__ = _dunder_rtruediv
chebfun.__mldivide__ = lambda self, other: chebfun.mldivide(self, other)
chebfun.__pow__ = lambda self, other: chebfun.power(self, other)
chebfun.__rpow__ = lambda self, other: chebfun.power(other, self)
chebfun.__call__ = lambda self, *args: chebfun.feval(self, *args)
chebfun.__len__ = lambda self: int(ml.ml_scalar(chebfun.length(self)))
