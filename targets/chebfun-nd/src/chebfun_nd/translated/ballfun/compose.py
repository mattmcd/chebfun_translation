"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/compose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def compose(f: Any = _UNSET, op: Any = _UNSET, g: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, op, g) if _a is not _UNSET])
    if ml.ml_bool(ml.isempty(op)):
        return f
    elif ml.ml_bool(ml.isempty(f)):
        return f
    else:
        if ml.ml_bool(ml.ml_eq(_nargin, 2)):
            op = (lambda f=f, op=op: ml.ml_anon((lambda r, l, th: ml.feval(op, ml.feval(f, r, l, th, 'spherical'))), "@(r,l,th)feval(op,feval(f,r,l,th,'spherical'))"))()
            f = ballfun(op, 'spherical')
        else:
            if ml.ml_bool(ml.isempty(g)):
                f = g
            else:
                op = (lambda f=f, g=g, op=op: ml.ml_anon((lambda r, l, th: ml.feval(op, ml.feval(f, r, l, th, 'spherical'), ml.feval(g, r, l, th, 'spherical'))), "@(r,l,th)feval(op,feval(f,r,l,th,'spherical'),feval(g,r,l,th,'spherical'))"))()
                f = ballfun(op, 'spherical')
    return f
