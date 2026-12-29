"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/subsref.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def subsref(f: Any = _UNSET, index: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if index is not _UNSET:
            index = ml.ml_copy(index)
        varargout = ml.ml_cell()
        idx = ml.ml_getfield(ml.ml_get(index, 1), 'subs')
        _switch_val = ml.ml_getfield(ml.ml_get(index, 1), 'type')
        if ml.ml_switch_match(_switch_val, '()'):
            if ml.ml_bool(ml.ml_eq(ml.numel(idx), 3)):
                x = ml.ml_cell_get(idx, 1)
                y = ml.ml_cell_get(idx, 2)
                z = ml.ml_cell_get(idx, 3)
                if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(x)) and ml.ml_bool(ml.isnumeric(y)))) and ml.ml_bool(ml.isnumeric(z)))):
                    out = ml.feval(f, x, y, z)
                elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(x)) and ml.ml_bool(ml.strcmpi(y, ':')))) and ml.ml_bool(ml.strcmpi(z, ':')))):
                    out = diskfun(f, 'x', x)
                elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmpi(x, ':')) and ml.ml_bool(ml.isnumeric(y)))) and ml.ml_bool(ml.strcmpi(z, ':')))):
                    out = diskfun(f, 'y', y)
                elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmpi(x, ':')) and ml.ml_bool(ml.strcmpi(y, ':')))) and ml.ml_bool(ml.isnumeric(z)))):
                    out = diskfun(f, 'z', z)
                elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmpi(x, ':')) and ml.ml_bool(ml.strcmpi(y, ':')))) and ml.ml_bool(ml.strcmpi(z, ':')))):
                    out = f
                else:
                    ml.error('CHEBFUN:BALLFUN:subsref:inputs3', 'Unrecognized inputs.')
            elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(idx), 4)) and ml.ml_bool(ml.strcmpi(ml.ml_get(idx, 4), 'cart')))):
                out = ml.feval(f, ml.ml_cell_get(idx, 1), ml.ml_cell_get(idx, 2), ml.ml_cell_get(idx, 3))
            elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(idx), 4)) and ml.ml_bool((ml.ml_bool(ml.strcmpi(ml.ml_get(idx, 4), 'spherical')) or ml.ml_bool(ml.strcmpi(ml.ml_get(idx, 4), 'polar')))))):
                r = ml.ml_cell_get(idx, 1)
                lam = ml.ml_cell_get(idx, 2)
                th = ml.ml_cell_get(idx, 3)
                if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(r)) and ml.ml_bool(ml.isnumeric(lam)))) and ml.ml_bool(ml.isnumeric(th)))):
                    out = ml.feval(f, r, lam, th, 'spherical')
                elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(r)) and ml.ml_bool(ml.strcmpi(lam, ':')))) and ml.ml_bool(ml.strcmpi(th, ':')))):
                    out = spherefun(f, r)
            else:
                ml.error('CHEBFUN:BALLFUN:subsref:inputs', 'Unrecognized inputs.')
            varargout = ml.ml_cell((out,))
        elif ml.ml_switch_match(_switch_val, '.'):
            out = ml.get(f, idx)
            if ml.ml_bool(ml.ml_gt(ml.numel(index), 1)):
                index = ml.ml_set_cow(index, ml.ml_empty(), 1)
                out = ml.subsref(out, index)
            varargout = ml.ml_cell((out,))
        elif ml.ml_switch_match(_switch_val, '{}'):
            ml.error('CHEBFUN:BALLFUN:subsref:restrict', ml.ml_horzcat('This syntax is reserved for restricting', 'the domain of a ballfun. This functionality', 'is not available in Ballfun.'))
        return ml.ml_unpack_varargout(varargout, _nargout)
