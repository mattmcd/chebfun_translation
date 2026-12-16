"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/domain.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
_cls_domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def domain(f: Any = _UNSET, flag: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, flag) if _a is not _UNSET])
        A = ml.ml_empty()
        B = ml.ml_empty()
        dom = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargout, 2)):
            dom = ml.ml_get(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), 0, 1)))
            A = ml.ml_get(dom, 1)
            B = ml.ml_get(dom, 2)
        elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
            if ml.ml_bool(ml.strcmpi(flag, 'ends')):
                A = ml.ml_get(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), 0, 1)))
            else:
                ml.error('CHEBFUN:CHEBFUN:domain:unknown', 'Unexpected input.')
        elif ml.ml_bool(ml.ml_eq(ml.numel(f), 1)):
            A = ml.ml_getfield(f, 'domain')
        else:
            dom = ml.cell(1, ml.numel(f))
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
                dom = ml.ml_cell_set(dom, ml.ml_getfield(ml.ml_get(f, k), 'domain'), k)
            A = _cls_domain.merge(*ml.ml_cell_expand(dom))
        return ml.ml_return_n(_nargout, A, B)
