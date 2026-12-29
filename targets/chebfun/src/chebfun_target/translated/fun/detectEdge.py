"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@fun/detectEdge.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def detectEdge(f: Any = _UNSET, op: Any = _UNSET, hscale: Any = _UNSET, vscale: Any = _UNSET, pref: Any = _UNSET) -> Any:
    edge = ml.ml_empty()
    dom = ml.ml_getfield(f, 'domain')
    allowEdgeAtBdy = ml.isfinite(dom)
    exps = ml.get(f, 'exponents')
    if ml.ml_bool(ml.all(ml.isfinite(dom))):
        forHandle = (lambda x: x)
        derHandle = (lambda x: ml.ml_add(ml.ml_mtimes(0, x), 1))
        if ml.ml_bool(ml.any(exps)):
            op = (lambda dom=dom, exps=exps, op=op: (lambda x: ml.ml_rdivide(ml.ml_get(op, x), ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), ml.ml_get(exps, 1)), ml.ml_power(ml.ml_sub(ml.ml_get(dom, 2), x), ml.ml_get(exps, 2))))))()
    else:
        forHandle = ml.ml_getfield(ml.ml_getfield(f, 'mapping'), 'For')
        derHandle = ml.ml_getfield(ml.ml_getfield(f, 'mapping'), 'Der')
        dom = ml.ml_horzcat(ml.ml_add(ml.ml_neg(1), ml.eps), ml.ml_sub(1, ml.eps))
        op = (lambda forHandle=forHandle, op=op: (lambda x: ml.ml_get(op, ml.ml_get(forHandle, x))))()
        if ml.ml_bool(ml.any(exps)):
            op = (lambda exps=exps, op=op: (lambda x: ml.ml_times(ml.ml_get(op, x), ml.ml_times(ml.ml_power(ml.ml_add(x, 1), ml.ml_get(exps, 1)), ml.ml_power(ml.ml_sub(1, x), ml.ml_get(exps, 2))))))()
    vscale = ml.max(vscale)
    edge = detectedgeMain(op, dom, vscale, hscale, derHandle, pref)
    htol = ml.ml_mtimes(1e-14, hscale)
    if ml.ml_bool(ml.ml_le(ml.abs(ml.ml_sub(ml.ml_get(dom, 1), edge)), htol)):
        if ml.ml_bool(ml.ml_get(allowEdgeAtBdy, 1)):
            edge = ml.ml_add(ml.ml_get(dom, 1), ml.ml_mrdivide(ml.diff(dom), 100))
        else:
            edge = ml.ml_empty()
    elif ml.ml_bool(ml.ml_le(ml.abs(ml.ml_sub(ml.ml_get(dom, 2), edge)), htol)):
        if ml.ml_bool(ml.ml_get(allowEdgeAtBdy, 2)):
            edge = ml.ml_sub(ml.ml_get(dom, 2), ml.ml_mrdivide(ml.diff(dom), 100))
        else:
            edge = ml.ml_empty()
    if ml.ml_bool(ml.isempty(edge)):
        edge = ml.mean(dom)
    edge = ml.ml_get(forHandle, edge)
    return edge

def detectedgeMain(op: Any = _UNSET, dom: Any = _UNSET, vscale: Any = _UNSET, hscale: Any = _UNSET, derHandle: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (op, dom, vscale, hscale, derHandle, pref) if _a is not _UNSET])
    edge = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 5)):
        derHandle = (lambda x: ml.ml_add(ml.ml_mtimes(0, x), 1))
    edge = ml.ml_empty()
    numTestDers = 4
    gridSize1 = 50
    gridSize234 = 15
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, findMaxDer, op, dom, numTestDers, gridSize1, derHandle)
    new_a = _out_0
    new_b = _out_1
    maxDer = _out_2
    ends = ml.ml_horzcat(ml.ml_get(new_a, numTestDers), ml.ml_get(new_b, numTestDers))
    checkBlowUp = ml.ml_getfield(pref, 'blowup')
    while ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.ml_get(maxDer, numTestDers), ml.inf)) and ml.ml_bool(ml.ml_not(ml.isnan(ml.ml_get(maxDer, numTestDers)))))) and ml.ml_bool(ml.ml_gt(ml.diff(ends), ml.ml_mtimes(ml.eps, hscale))))):
        maxDerPrev = ml.ml_get(maxDer, ml.ml_colon(1, numTestDers))
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, findMaxDer, op, ends, numTestDers, gridSize234, derHandle)
        new_a = _out_0
        new_b = _out_1
        maxDer = _out_2
        numTestDers = ml.find(ml.ml_and(ml.ml_gt(maxDer, ml.ml_times(ml.ml_sub(5.5, ml.ml_ctranspose(ml.ml_colon(1, numTestDers))), maxDerPrev)), ml.ml_gt(maxDer, ml.ml_rdivide(ml.ml_mtimes(10, vscale), ml.ml_power(hscale, ml.ml_ctranspose(ml.ml_colon(1, numTestDers)))))), 1, 'first')
        if ml.ml_bool(ml.isempty(numTestDers)):
            return edge
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(numTestDers, 1)) and ml.ml_bool(ml.ml_lt(ml.diff(ends), ml.ml_mtimes(1e-3, hscale))))):
            edge = findJump(op, ends, vscale, hscale, derHandle)
            return edge
        ends = ml.ml_horzcat(ml.ml_get(new_a, numTestDers), ml.ml_get(new_b, numTestDers))
        if ml.ml_bool((ml.ml_bool(checkBlowUp) and ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_get(op, ml.mean(ends))), ml.ml_mtimes(1e2, vscale))))):
            blowUpPoint = findBlowup(op, ends, gridSize1, gridSize234, vscale)
            if ml.ml_bool(ml.isempty(blowUpPoint)):
                checkBlowUp = ml.false
            else:
                edge = blowUpPoint
                return edge
    edge = ml.mean(ends)
    return edge

def findJump(op: Any = _UNSET, dom: Any = _UNSET, vscale: Any = _UNSET, hscale: Any = _UNSET, derHandle: Any = _UNSET) -> Any:
    edge = ml.ml_empty()
    a = ml.ml_get(dom, 1)
    b = ml.ml_get(dom, 2)
    edge = ml.ml_empty()
    y = ml.ml_get(op, ml.ml_vertcat(a, b))
    ya = ml.ml_get(y, 1, ml.ML_COLON)
    yb = ml.ml_get(y, 2, ml.ML_COLON)
    maxDer = ml.ml_mrdivide(ml.abs(ml.ml_sub(ya, yb)), ml.ml_mrdivide(ml.ml_times(ml.ml_sub(b, a), ml.ml_get(derHandle, ml.ml_add(b, a))), 2))
    if ml.ml_bool(ml.ml_lt(maxDer, ml.ml_mrdivide(ml.ml_mtimes(1e-5, vscale), hscale))):
        return edge
    cont = 0
    e1 = ml.ml_mrdivide(ml.ml_add(b, a), 2)
    e0 = ml.ml_add(e1, 1)
    while ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(cont, 2)) or ml.ml_bool(ml.any(ml.ml_eq(maxDer, ml.inf))))) and ml.ml_bool(ml.ml_ne(e0, e1)))):
        c = ml.ml_mrdivide(ml.ml_add(a, b), 2)
        yc = ml.ml_get(op, c)
        dyl = ml.max(ml.ml_mrdivide(ml.abs(ml.ml_sub(yc, ya)), ml.ml_get(derHandle, ml.ml_mrdivide(ml.ml_add(a, c), 2))))
        dyr = ml.max(ml.ml_mrdivide(ml.abs(ml.ml_sub(yb, yc)), ml.ml_get(derHandle, ml.ml_mrdivide(ml.ml_add(b, c), 2))))
        maxd1 = maxDer
        if ml.ml_bool(ml.ml_gt(dyl, dyr)):
            b = c
            yb = yc
            maxDer = ml.ml_mrdivide(dyl, ml.ml_sub(b, a))
        else:
            a = c
            ya = yc
            maxDer = ml.ml_mrdivide(dyr, ml.ml_sub(b, a))
        e0 = e1
        e1 = ml.ml_mrdivide(ml.ml_add(a, b), 2)
        if ml.ml_bool(ml.ml_lt(maxDer, ml.ml_mtimes(maxd1, 1.5))):
            cont = ml.ml_add(cont, 1)
    if ml.ml_bool(ml.ml_le(ml.ml_sub(e0, e1), ml.ml_mtimes(2, ml.ml_eps(e0)))):
        yright = ml.ml_get(op, ml.ml_add(b, ml.ml_eps(b)))
        if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(yright, yb)), ml.ml_mtimes(ml.ml_mtimes(ml.eps, 100), vscale))):
            edge = b
        else:
            edge = a
    return edge

def findMaxDer(op: Any = _UNSET, dom: Any = _UNSET, numTestDers: Any = _UNSET, gridSize: Any = _UNSET, derHandle: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        na = ml.ml_empty()
        nb = ml.ml_empty()
        maxDer = ml.ml_empty()
        a = ml.ml_get(dom, 1)
        b = ml.ml_get(dom, 2)
        maxDer = ml.zeros(numTestDers, 1)
        na = ml.ml_mtimes(a, ml.ones(numTestDers, 1))
        nb = ml.ml_mtimes(b, ml.ones(numTestDers, 1))
        dx = ml.ml_mrdivide(ml.ml_sub(b, a), ml.ml_sub(gridSize, 1))
        x = ml.ml_transpose(ml.ml_horzcat(ml.ml_add(a, ml.ml_mtimes(ml.ml_colon(0, ml.ml_sub(gridSize, 2)), dx)), b))
        y = ml.ml_get(op, x)
        dy = y
        for j in ml.ml_iter(ml.ml_colon(1, numTestDers)):
            dy = ml.diff(dy)
            x = ml.ml_mrdivide(ml.ml_add(ml.ml_get(x, ml.ml_colon(1, ml.ml_sub(ml.ml_end(x, 0, 1), 1))), ml.ml_get(x, ml.ml_colon(2, ml.ml_end(x, 0, 1)))), 2)
            dydH = ml.max(ml.abs(ml.bsxfun(ml.ml_rdivide, dy, ml.ml_get(derHandle, x))), ml.ml_empty(), 2)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, dydH)
            maxDer = ml.ml_set_cow(maxDer, _out_0, j)
            ind = _out_1
            if ml.ml_bool(ml.ml_gt(ind, 1)):
                na = ml.ml_set_cow(na, ml.ml_get(x, ml.ml_sub(ind, 1)), j)
            if ml.ml_bool(ml.ml_lt(ind, ml.ml_sub(ml.length(x), 1))):
                nb = ml.ml_set_cow(nb, ml.ml_get(x, ml.ml_add(ind, 1)), j)
        if ml.ml_bool(ml.ml_le(ml.ml_mpower(dx, numTestDers), ml.ml_eps(0))):
            maxDer = ml.ml_add(ml.inf, maxDer)
        else:
            maxDer = ml.ml_rdivide(maxDer, ml.ml_power(dx, ml.ml_ctranspose(ml.ml_colon(1, numTestDers))))
        return ml.ml_return_n(_nargout, na, nb, maxDer)

def findBlowup(op: Any = _UNSET, dom: Any = _UNSET, gridSize1: Any = _UNSET, gridSize234: Any = _UNSET, vscale: Any = _UNSET) -> Any:
    blowUpPoint = ml.ml_empty()
    a = ml.ml_get(dom, 1)
    b = ml.ml_get(dom, 2)
    x = ml.ml_vertcat(a, b)
    y = ml.abs(ml.ml_get(op, x))
    ya = ml.ml_get(y, 1)
    yb = ml.ml_get(y, 2)
    while ml.ml_bool(ml.ml_gt(ml.ml_sub(b, a), ml.ml_mtimes(1e7, ml.ml_eps(a)))):
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, zoomIn, op, a, b, ya, yb, gridSize1)
        a = _out_0
        b = _out_1
        ya = _out_2
        yb = _out_3
    while ml.ml_bool(ml.ml_gt(ml.ml_sub(b, a), ml.ml_mtimes(50, ml.ml_eps(a)))):
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, zoomIn, op, a, b, ya, yb, gridSize234)
        a = _out_0
        b = _out_1
        ya = _out_2
        yb = _out_3
    while ml.ml_bool(ml.ml_ge(ml.ml_sub(b, a), ml.ml_mtimes(4, ml.ml_eps(a)))):
        x = ml.ml_transpose(ml.linspace(a, b, 4))
        y = ml.abs(ml.ml_get(op, ml.ml_get(x, ml.ml_colon(2, ml.ml_sub(ml.ml_end(x, 0, 1), 1)))))
        y = ml.ml_vertcat(ya, ml.ml_get(y, ml.ML_COLON), yb)
        if ml.ml_bool(ml.ml_gt(ml.ml_get(y, 2), ml.ml_get(y, 3))):
            b = ml.ml_get(x, 3)
            yb = ml.ml_get(y, 3)
        else:
            a = ml.ml_get(x, 2)
            ya = ml.ml_get(y, 2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, y)
    maxy = _out_0
    ind = _out_1
    blowUpPoint = ml.ml_get(x, ind)
    if ml.ml_bool(ml.ml_lt(maxy, ml.ml_mtimes(1e5, vscale))):
        blowUpPoint = ml.ml_empty()
    return blowUpPoint

def zoomIn(op: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET, ya: Any = _UNSET, yb: Any = _UNSET, gridSize: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_transpose(ml.linspace(a, b, gridSize))
        y = ml.abs(ml.ml_get(op, ml.ml_get(x, ml.ml_colon(2, ml.ml_sub(ml.ml_end(x, 0, 1), 1)))))
        y = ml.ml_vertcat(ya, ml.ml_get(y, ml.ML_COLON), yb)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(y))
        ignored = _out_0
        ind = _out_1
        if ml.ml_bool(ml.ml_eq(ind, 1)):
            b = ml.ml_get(x, 3)
            yb = ml.ml_get(y, 3)
        elif ml.ml_bool(ml.ml_eq(ind, gridSize)):
            a = ml.ml_get(x, ml.ml_sub(gridSize, 2))
            ya = ml.ml_get(y, ml.ml_sub(gridSize, 2))
        else:
            a = ml.ml_get(x, ml.ml_sub(ind, 1))
            ya = ml.ml_get(y, ml.ml_sub(ind, 1))
            b = ml.ml_get(x, ml.ml_add(ind, 1))
            yb = ml.ml_get(y, ml.ml_add(ind, 1))
        return ml.ml_return_n(_nargout, a, b, ya, yb)
