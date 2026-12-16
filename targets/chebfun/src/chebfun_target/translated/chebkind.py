"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/chebkind.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebkind(kind: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (kind,) if _a is not _UNSET])
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            tech = ml.feval(ml.ml_getfield(chebfunpref(), 'tech'))
            if ml.ml_bool(ml.isa(tech, 'chebtech')):
                tech = ml.class_(tech)
                kind = ml.str2double(ml.ml_get(tech, ml.ml_end(tech, 0, 1)))
            else:
                kind = 0
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(kind, 1)) or ml.ml_bool(ml.any(ml.strcmp(kind, ml.ml_cell(('1', '1st'))))))):
            chebfunpref.setDefaults('tech', chebtech1)
            kind = 1
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(kind, 2)) or ml.ml_bool(ml.any(ml.strcmp(kind, ml.ml_cell(('2', '2nd'))))))):
            chebfunpref.setDefaults('tech', chebtech2)
            kind = 2
        else:
            ml.error('CHEBFUN:chebkind:unknown', 'Unknown input to CHEBKIND(). Valid options are 1 or 2.')
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            varargout = ml.ml_cell_set(varargout, kind, 1)
        return ml.ml_unpack_varargout(varargout, _nargout)
