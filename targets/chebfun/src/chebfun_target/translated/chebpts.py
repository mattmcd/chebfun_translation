"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/chebpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebpts(n: Any = _UNSET, dom: Any = _UNSET, type: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (n, dom, type) if _a is not _UNSET])
        x = ml.ml_empty()
        w = ml.ml_empty()
        v = ml.ml_empty()
        t = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 2)):
            if ml.ml_bool(ml.ml_eq(ml.length(dom), 1)):
                type = dom
                dom = ml.ml_getfield(chebfunpref(), 'domain')
            else:
                type = 2
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            dom = ml.ml_getfield(chebfunpref(), 'domain')
            type = 2
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(n), 1)) and ml.ml_bool(ml.ml_gt(ml.length(dom), 1)))):
            dom = ml.ml_get(dom, ml.ml_horzcat(1, ml.ml_end(dom, 0, 1)))
        elif ml.ml_bool(ml.ml_ne(ml.length(n), ml.ml_sub(ml.length(dom), 1))):
            ml.error('CHEBFUN:chebpts:mismatchND', 'Vector N does not match domain D.')
        if ml.ml_bool(ml.ml_eq(type, 1)):
            f = chebtech1()
        elif ml.ml_bool(ml.ml_eq(type, 2)):
            f = chebtech2()
        else:
            ml.error('CHEBFUN:chebpts:type', 'Unknown point type.')
        if ml.ml_bool(ml.ml_eq(ml.length(n), 1)):
            x = f.chebpts(n)
            x = scaleNodes(x, dom)
            if ml.ml_bool(ml.ml_gt(_nargout, 1)):
                w = f.quadwts(n)
                w = scaleWeights(w, dom)
            if ml.ml_bool(ml.ml_gt(_nargout, 2)):
                v = f.barywts(n)
                if ml.ml_bool(ml.ml_eq(type, 1)):
                    v = ml.ml_mrdivide(v, ml.norm(v, ml.inf))
            if ml.ml_bool(ml.ml_gt(_nargout, 3)):
                t = f.angles(n)
        else:
            x = ml.cell(ml.length(n), 1)
            w = ml.cell(1, ml.length(n))
            v = ml.cell(ml.length(n), 1)
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(n))):
                x = ml.ml_cell_set(x, f.chebpts(ml.ml_get(n, k)), k)
                x = ml.ml_cell_set(x, scaleNodes(ml.ml_cell_get(x, k), ml.ml_get(dom, ml.ml_colon(k, ml.ml_add(k, 1)))), k)
                if ml.ml_bool(ml.ml_gt(_nargout, 1)):
                    w = ml.ml_cell_set(w, f.quadwts(ml.ml_get(n, k)), k)
                    w = ml.ml_cell_set(w, scaleWeights(ml.ml_cell_get(w, k), ml.ml_get(dom, ml.ml_colon(k, ml.ml_add(k, 1)))), k)
                if ml.ml_bool(ml.ml_gt(_nargout, 2)):
                    v = ml.ml_cell_set(v, f.barywts(ml.ml_get(n, k)), k)
            x = ml.cell2mat(x)
            w = ml.cell2mat(w)
            v = ml.cell2mat(v)
            if ml.ml_bool(ml.ml_gt(_nargout, 3)):
                a = ml.ml_get(dom, 1)
                b = ml.ml_get(dom, ml.ml_end(dom, 0, 1))
                tmp = ml.ml_sub(ml.ml_mrdivide(ml.ml_sub(x, a), ml.ml_sub(b, a)), ml.ml_mrdivide(ml.ml_sub(b, x), ml.ml_sub(b, a)))
                t = ml.acos(tmp)
        return ml.ml_return_n(_nargout, x, w, v, t)

def scaleNodes(x: Any = _UNSET, dom: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.ml_get(dom, 1), ml.ml_neg(1))) and ml.ml_bool(ml.ml_eq(ml.ml_get(dom, 2), 1)))):
        y = x
        return y
    y = ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(dom, 2), ml.ml_add(x, 1)), 2), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(dom, 1), ml.ml_sub(1, x)), 2))
    return y

def scaleWeights(w: Any = _UNSET, dom: Any = _UNSET) -> Any:
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.ml_get(dom, 1), ml.ml_neg(1))) and ml.ml_bool(ml.ml_eq(ml.ml_get(dom, 2), 1)))):
        return w
    w = ml.ml_mtimes(ml.ml_mrdivide(ml.diff(dom), 2), w)
    return w
