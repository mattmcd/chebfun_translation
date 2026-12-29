"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/explain.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def explain(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    Ccfs = ml.ml_empty()
    Rcfs = ml.ml_empty()
    axPos = ml.ml_empty()
    figPos = ml.ml_empty()
    ml.assert_(ml.all(ml.ml_eq(ml.ml_getfield(f, 'domain'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))), 'CHEBFUN:CHEBFUN2:explain:domain', ml.ml_horzcat('Explain only supports chebfun2 objects that are defined on the ', 'unit interval [-1 1 -1 1].'))
    fig = figure
    shg
    ml.set(fig, 'DefaultLineLineWidth', 3)
    figPos = ml.get(fig, 'position')
    figPos = ml.ml_set_cow(figPos, ml.ml_add(ml.ml_get(figPos, 3), 400), 3)
    figPos = ml.ml_set_cow(figPos, ml.ml_add(ml.ml_get(figPos, 4), 100), 4)
    ml.set(fig, 'position', figPos)
    axPos = ml.get(gca, 'position')
    axPos = ml.ml_set_cow(axPos, ml.ml_add(ml.ml_get(axPos, 2), 0.2), 2)
    axPos = ml.ml_set_cow(axPos, ml.ml_sub(ml.ml_get(axPos, 4), 0.2), 4)
    ml.set(gca, 'position', axPos)
    shg
    if ml.ml_bool(ml.ml_gt(_nargin, 1)):
        if ml.ml_bool(ml.isnumeric(ml.ml_cell_get(varargin, 1))):
            mode = 'speed'
            speed = ml.ml_cell_get(varargin, 1)
        else:
            mode = ml.ml_cell_get(varargin, 1)
    else:
        mode = 'speed'
        speed = 1
    if ml.ml_bool(ml.strcmpi(mode, 'control')):
        ppan = 0.1
        pmove = 0.05
        pfade = 0.05
        pbreak = 0.2
        psectionbreak = ml.inf
    elif ml.ml_bool(ml.strcmpi(mode, 'speed')):
        c = ml.ml_mrdivide(1, speed)
        ppan = ml.ml_mtimes(0.1, c)
        pmove = ml.ml_mtimes(0.05, c)
        pfade = ml.ml_mtimes(0.05, c)
        pbreak = ml.ml_mtimes(0.2, c)
        psectionbreak = ml.ml_mtimes(2, c)
    co = ml.ml_vertcat(ml.ml_horzcat(0, 0.4470, 0.7410), ml.ml_horzcat(0.8500, 0.3250, 0.0980), ml.ml_horzcat(0.9290, 0.6940, 0.1250), ml.ml_horzcat(0.4940, 0.1840, 0.5560), ml.ml_horzcat(0.4660, 0.6740, 0.1880), ml.ml_horzcat(0.3010, 0.7450, 0.9330))
    firstSample = 9
    secondSample = 17
    rect = ml.ml_getfield(f, 'domain')
    str_ = ml.ml_cell(('This movie explains how a simplified version of the',), ('chebfun2 constructor works on your function.',))
    textBox = myTextbox(str_)
    txt = scribble('Your chebfun2 movie')
    ml.plot(txt)
    ml.axis(ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    # command: axis off
    mypause(psectionbreak)
    textBox = myTextbox('This is your chebfun2', textBox)
    sf = ml.plot(f)
    # command: axis equal
    # command: axis off
    ml.set(gca, 'position', axPos)
    sf = fullpan(sf, ppan)
    sf = tilt(sf, pmove, 1)
    fade(1, 0.5, sf, pfade)
    mypause(psectionbreak)
    str_ = ml.sprintf(ml.ml_horzcat('We first sample on a %u x %u Chebyshev grid obtaining ', 'a matrix A.'), firstSample, firstSample)
    textBox = myTextbox(str_, textBox)
    mypause(psectionbreak)
    numCoarsePivots = ml.min(2, ml.length(f))
    _out_0, _out_1, _out_2, _out_3, _out_4, _out_5 = ml.ml_call_nargout(6, myACA, f, firstSample, numCoarsePivots)
    P = _out_0
    ff = _out_1
    e = _out_2
    scl = _out_3
    sclinf = _out_4
    pts = _out_5
    str_ = ml.ml_cell((str_,), ('We then take entry with the largest absolute value.',))
    textBox = myTextbox(str_, textBox)
    mypause(psectionbreak)
    comet = newplot
    val = ml.feval(f, ml.ml_get(P, 1, 1), ml.ml_get(P, 1, 2))
    markers = ml.plot3(ml.ml_get(P, 1, 1), ml.ml_get(P, 1, 2), val, 'Marker', '.', 'Color', ml.ml_get(co, 1, ml.ML_COLON), 'MarkerSize', 40)
    str_ = "That's the big blue dot and the first pivot."
    textBox = myTextbox(str_, textBox)
    mypause(psectionbreak)
    str_ = ml.ml_cell((str_,), ("We take the entry's value a, column u and row v...",))
    textBox = myTextbox(str_, textBox)
    mypause(psectionbreak)
    str_ = ml.ml_vertcat(str_, 'and calculate the residual matrix A = A - uv^T/a.')
    textBox = myTextbox(str_, textBox)
    mypause(ml.ml_mtimes(2, psectionbreak))
    comets = mycomet(ml.ml_get(P, 1, ml.ML_COLON), comet, ml.ml_get(co, 1, ml.ML_COLON), ml.ml_mrdivide(pmove, 5))
    mypause(psectionbreak)
    str_ = ml.sprintf('The norm of the residual is %1.3e.', ml.ml_get(e, 1))
    textBox = myTextbox(str_, textBox)
    if ml.ml_bool(ml.ml_eq(ml.length(f), 1)):
        str_ = ml.ml_cell((str_,), ('Your function is of numerical rank one.',), ('The first step is complete.',))
        textBox = myTextbox(str_, textBox)
        mypause(psectionbreak)
    ml.delete(sf)
    sf = ml.plot(chebfun2(ml.ml_cell_get(ff, 1), rect))
    alpha(sf, 0.5)
    ml.axis(ml.ml_horzcat(rect, ml.ml_sub(ml.min(ml.min(ml.ml_cell_get(ff, 1))), 0.1), ml.ml_add(scl, 0.1)))
    if ml.ml_bool(ml.ml_eq(numCoarsePivots, 2)):
        str_ = ml.ml_cell(('We repeat for one more step on the residual matrix.',), ('As before taking the largest absolute value.',))
        textBox = myTextbox(str_, textBox)
        val = ml.feval(f, ml.ml_get(P, 2, 1), ml.ml_get(P, 2, 2))
        markers = ml.ml_horzcat(markers, ml.plot3(ml.ml_get(P, 2, 1), ml.ml_get(P, 2, 2), val, 'Marker', '.', 'Color', ml.ml_get(co, 2, ml.ML_COLON), 'MarkerSize', 40))
        str_ = ml.ml_vertcat(str_, "That's the red dot.")
        textBox = myTextbox(str_, textBox)
        mypause(psectionbreak)
        comets = ml.ml_horzcat(comets, mycomet(ml.ml_get(P, 2, ml.ML_COLON), comet, ml.ml_get(co, 2, ml.ML_COLON), ml.ml_mrdivide(pmove, 5)))
        mypause(psectionbreak)
        str_ = ml.ml_vertcat(str_, ml.sprintf('After the second step the norm of the residual is %1.3e.', ml.ml_get(e, 2)))
        textBox = myTextbox(str_, textBox)
        if ml.ml_bool(ml.ml_eq(ml.length(f), 2)):
            str_ = ml.ml_vertcat(str_, 'The first step is complete.')
            textBox = myTextbox(str_, textBox)
            mypause(psectionbreak)
        ml.delete(sf)
        sf = ml.plot(chebfun2(ml.ml_cell_get(ff, 2), rect))
        alpha(sf, 0.5)
        ml.axis(ml.ml_horzcat(rect, ml.ml_sub(ml.min(ml.min(ml.ml_cell_get(ff, 2))), 0.1), ml.ml_add(scl, 0.1)))
        mypause(psectionbreak)
    ml.delete(ml.ml_cell_get(comets, 1))
    if ml.ml_bool(ml.ml_gt(numCoarsePivots, 1)):
        ml.delete(ml.ml_cell_get(comets, 2))
    ml.delete(markers)
    ml.delete(pts)
    if ml.ml_bool(ml.ml_gt(ml.length(f), 2)):
        str_ = 'Your function requires more sampling points to resolve.'
        textBox = myTextbox(str_, textBox)
        mypause(psectionbreak)
        str_ = ml.ml_cell((str_,), (ml.sprintf('So we next sample it on a %u x %u Chebyshev grid.', secondSample, secondSample),))
        textBox = myTextbox(str_, textBox)
        mypause(psectionbreak)
        ml.delete(sf)
        sf = ml.plot(f)
        alpha(sf, 0.5)
        # command: axis equal
        # command: axis off
        mypause(psectionbreak)
        str_ = 'We repeat the same process as before, just on a larger matrix...'
        textBox = myTextbox(str_, textBox)
        numFinePivots = ml.min(6, ml.length(f))
        _out_0, _out_1, _out_2, _out_3, _out_4, _out_5 = ml.ml_call_nargout(6, myACA, f, secondSample, numFinePivots)
        P = _out_0
        ff = _out_1
        e = _out_2
        scl = _out_3
        sclinf = _out_4
        pts = _out_5
        markers = ml.ml_empty()
        comet = newplot
        comets = ml.ml_empty()
        for jj in ml.ml_iter(ml.ml_colon(1, ml.min(6, ml.length(f)))):
            val = ml.ml_add(ml.feval(f, ml.ml_get(P, jj, 1), ml.ml_get(P, jj, 2)), ml.eps)
            mark = ml.plot3(ml.ml_get(P, jj, 1), ml.ml_get(P, jj, 2), val, 'Marker', '.', 'Color', ml.ml_get(co, jj, ml.ML_COLON), 'MarkerSize', 40)
            # command: hold on
            ml.pause(pbreak)
            myline = mycomet(ml.ml_get(P, jj, ml.ML_COLON), comet, ml.ml_get(co, jj, ml.ML_COLON), ml.ml_mrdivide(pmove, 7))
            comets = ml.ml_horzcat(myline, comets)
            markers = ml.ml_horzcat(mark, markers)
            ml.delete(sf)
            rect = ml.ml_getfield(f, 'domain')
            sf = ml.plot(chebfun2(ml.ml_cell_get(ff, jj), rect))
            alpha(sf, 0.5)
            ml.axis(ml.ml_horzcat(rect, ml.ml_sub(ml.min(ml.min(ml.ml_cell_get(ff, jj))), 0.2), ml.ml_add(scl, 0.1)))
            mypause(psectionbreak)
        for comCounter in ml.ml_iter(ml.ml_colon(1, ml.length(comets))):
            ml.delete(ml.ml_cell_get(comets, comCounter))
        ml.delete(markers)
        ml.delete(pts)
        ml.delete(sf)
        sf = ml.plot(f)
        ml.axis(ml.ml_horzcat(rect, ml.ml_sub(sclinf, 0.1), ml.ml_add(scl, 0.1)))
        # command: axis equal
        # command: axis off
    else:
        ml.delete(sf)
        sf = ml.plot(f)
        ml.axis(ml.ml_horzcat(rect, ml.ml_sub(ml.ml_neg(scl), 0.1), ml.ml_add(scl, 0.1)))
        # command: axis equal
        # command: axis off
    mypause(psectionbreak)
    if ml.ml_bool(ml.ml_gt(ml.length(f), 6)):
        str_ = ml.ml_cell((str_,), (ml.sprintf(ml.ml_horzcat('This process continues and your function was ', 'eventually sampled on a %u x %u Chebyshev grid.'), ml.length(ml.ml_get(ml.ml_getfield(f, 'rows', False), ml.ML_COLON, 1)), ml.length(ml.ml_get(ml.ml_getfield(f, 'rows', False), ml.ML_COLON, 1))),))
    elif ml.ml_bool(ml.ml_gt(ml.length(f), 1)):
        str_ = 'The first stage is done.'
    textBox = myTextbox(str_, textBox)
    water = ml.ml_dispatch('waterfall', f, '-', 'nslices', ml.min(ml.length(f), 6), 'markersize', 35)
    sf = tilt(sf, pmove, ml.ml_neg(1))
    sf = fullpan(sf, ppan)
    ml.pause(pbreak)
    sf = tilt(sf, pmove, 1)
    campos(ml.ml_horzcat(0, 0, 10))
    # command: hold on
    str_ = ml.ml_cell(('To resolve your function we just need to resolve the',), ('selected columns and rows.',), ('Each column and row is a function of just one variable.',))
    textBox = myTextbox(str_, textBox)
    mypause(psectionbreak)
    ml.delete(sf)
    mypause(psectionbreak)
    P = ml.ml_getfield(f, 'pivotLocations')
    markers = ml.ml_empty()
    trun = ml.min(6, ml.length(f))
    P = ml.ml_get(P, ml.ml_colon(1, trun), ml.ML_COLON)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.ml_get(P, ml.ML_COLON, 1), chebpts(33))
    xx = _out_0
    yy = _out_1
    mark1 = ml.plot3(xx, yy, ml.ml_add(scl, ml.ml_mtimes(0, xx)), '.k', 'MarkerSize', 20)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, chebpts(33), ml.ml_get(P, ml.ML_COLON, 2))
    xx = _out_0
    yy = _out_1
    mark2 = ml.plot3(xx, yy, ml.ml_add(scl, ml.ml_mtimes(0, xx)), '.k', 'MarkerSize', 20)
    mypause(psectionbreak)
    ml.delete(water)
    clf
    str_ = 'We use Chebfun to approximate it!'
    textBox = myTextbox(str_, textBox)
    mypause(psectionbreak)
    str_ = ml.ml_cell((str_,), (ml.ml_horzcat('To check the columns and rows of your chebfun2 are resolved ', 'we can look at their Chebyshev coefficients.'),))
    textBox = myTextbox(str_, textBox)
    ml.set(gca, 'position', axPos)
    Ccfs = ml.get(ml.ml_getfield(f, 'cols'), 'coeffs')
    if ml.ml_bool(ml.ml_gt(ml.length(f), 6)):
        Ccfs = ml.ml_set_cow(Ccfs, ml.ml_empty(), ml.ML_COLON, ml.ml_colon(7, ml.length(f)))
    Ccfs = ml.log10(ml.abs(ml.flipud(Ccfs)))
    Ccfs = ml.ml_set_cow(Ccfs, ml.log10(ml.eps), ml.ml_eq(Ccfs, ml.ml_neg(ml.inf)))
    PivPos = ml.ml_getfield(f, 'pivotLocations')
    cols = ml.ml_empty()
    for jj in ml.ml_iter(ml.ml_colon(1, ml.min(6, ml.length(f)))):
        xx = ml.ml_mtimes(ml.ml_get(PivPos, jj, 1), ml.ones(ml.length(Ccfs), 1))
        yy = ml.linspace(ml.ml_neg(1), 1, ml.length(Ccfs))
        col = ml.plot3(xx, yy, ml.ml_get(Ccfs, ml.ML_COLON, jj), 'Color', ml.ml_get(co, jj, ml.ML_COLON))
        # command: hold on
        campos(ml.ml_horzcat(0, 0, 10))
        # command: axis equal
        # command: axis off
        cols = ml.ml_horzcat(col, cols)
    Rcfs = ml.get(ml.ml_getfield(f, 'rows'), 'coeffs')
    if ml.ml_bool(ml.ml_gt(ml.length(f), 6)):
        Rcfs = ml.ml_set_cow(Rcfs, ml.ml_empty(), ml.ML_COLON, ml.ml_colon(7, ml.length(f)))
    Rcfs = ml.log10(ml.abs(Rcfs))
    Rcfs = ml.ml_set_cow(Rcfs, ml.log10(ml.eps), ml.ml_eq(Rcfs, ml.ml_neg(ml.inf)))
    rows = ml.ml_empty()
    for jj in ml.ml_iter(ml.ml_colon(1, ml.min(6, ml.length(f)))):
        xx = ml.linspace(ml.ml_neg(1), 1, ml.length(Rcfs))
        yy = ml.ml_mtimes(ml.ml_get(PivPos, jj, 2), ml.ones(ml.length(Rcfs), 1))
        row = ml.plot3(xx, yy, ml.ml_get(Rcfs, ml.ML_COLON, jj), 'Color', ml.ml_get(co, jj, ml.ML_COLON))
        rows = ml.ml_horzcat(row, rows)
    ml.zlim(ml.ml_horzcat(ml.min(ml.min(ml.min(Ccfs)), ml.min(ml.min(Rcfs))), 0))
    # command: axis square
    shg
    sf = tilt(sf, pmove, ml.ml_neg(1))
    ml.pause(pbreak)
    k = 36
    for i in ml.ml_iter(ml.ml_colon(1, k)):
        camorbit(1, 0, 'data', ml.ml_horzcat(0, 0, 1))
        camorbit(0, 1, 'data', ml.ml_horzcat(0, 1, 0))
        ml.pause(pmove)
        ml.drawnow()
    str_ = 'This shows that the rows are resolved.'
    textBox = myTextbox(str_, textBox)
    mypause(psectionbreak)
    for i in ml.ml_iter(ml.ml_colon(1, k)):
        camorbit(ml.ml_neg(1), 0, 'data', ml.ml_horzcat(0, 0, 1))
        camorbit(0, ml.ml_neg(1), 'data', ml.ml_horzcat(0, 1, 0))
        ml.pause(pmove)
        ml.drawnow()
    ml.pause(pbreak)
    for i in ml.ml_iter(ml.ml_colon(1, k)):
        camorbit(ml.ml_neg(1.5), 0, 'data', ml.ml_horzcat(0, 0, 1))
        camorbit(0, 1, 'data', ml.ml_horzcat(0, 1, 0))
        ml.pause(pmove)
        ml.drawnow()
    str_ = 'This shows that the columns are resolved.'
    textBox = myTextbox(str_, textBox)
    mypause(psectionbreak)
    for i in ml.ml_iter(ml.ml_colon(1, k)):
        camorbit(1.5, 0, 'data', ml.ml_horzcat(0, 0, 1))
        camorbit(0, ml.ml_neg(1), 'data', ml.ml_horzcat(0, 1, 0))
        ml.pause(pmove)
        ml.drawnow()
    ml.pause(pbreak)
    sf = tilt(sf, pmove, 1)
    P = PivPos
    U = ml.ml_getfield(f, 'pivotValues')
    markers = ml.ml_empty()
    for jj in ml.ml_iter(ml.ml_colon(1, ml.min(6, ml.length(f)))):
        val = ml.ml_add(ml.feval(f, ml.ml_get(P, jj, 1), ml.ml_get(P, jj, 2)), ml.eps)
        mark = ml.plot3(ml.ml_get(P, jj, 1), ml.ml_get(P, jj, 2), val, 'Color', ml.ml_get(co, jj, ml.ML_COLON), 'Marker', '.', 'MarkerSize', 40)
        markers = ml.ml_horzcat(mark, markers)
    campos(ml.ml_horzcat(0, 0, 10))
    mypause(psectionbreak)
    clf
    txt = scribble('How is it stored?')
    ml.plot(txt)
    ml.axis(ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1))
    # command: axis off
    mypause(psectionbreak)
    clf
    crosses = ml.ml_get(PivPos, ml.ml_colon(1, ml.min(6, ml.length(f))), ml.ML_COLON)
    cols = line(ml.ml_transpose(ml.ml_horzcat(ml.ml_get(crosses, ml.ML_COLON, 1), ml.ml_get(crosses, ml.ML_COLON, 1))), ml.ml_horzcat(ml.ml_neg(1), 1))
    # command: hold on
    rows = line(ml.ml_horzcat(ml.ml_neg(1), 1), ml.ml_transpose(ml.ml_horzcat(ml.ml_get(crosses, ml.ML_COLON, 2), ml.ml_get(crosses, ml.ML_COLON, 2))))
    ml.axis(ml.ml_mtimes(2.3, ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)))
    # command: axis square
    # command: axis off
    P = PivPos
    U = ml.ml_getfield(f, 'pivotValues')
    markers = ml.ml_empty()
    for jj in ml.ml_iter(ml.ml_colon(1, ml.min(6, ml.length(f)))):
        mark = ml.plot(ml.ml_get(P, jj, 1), ml.ml_get(P, jj, 2), 'Marker', '.', 'MarkerSize', 40, 'Color', ml.ml_get(co, jj, ml.ML_COLON))
        markers = ml.ml_horzcat(mark, markers)
    if ml.ml_bool(ml.ml_gt(ml.length(f), 1)):
        cc = ml.linspace(ml.ml_neg(1.75), ml.ml_neg(1), ml.min(ml.length(f), 6))
        rr = ml.linspace(0.25, 1, ml.min(ml.length(f), 6))
        rr = ml.ml_get(rr, ml.ml_colon(ml.ml_end(rr, 0, 1), 1, ml.ml_neg(1)))
        dd = ml.linspace(ml.ml_neg(0.6), 0.15, ml.min(ml.length(f), 6))
    else:
        cc = ml.ml_neg(1)
        rr = 1
        dd = ml.ml_neg(0.6)
    str_ = "It's stored as two chebfun quasi-matrices just like this:"
    textBox = myTextbox(str_, textBox)
    ml.pause(pbreak)
    for t in ml.ml_iter(ml.ml_colon(0, 1, 0.1)):
        ml.delete(cols)
        ml.delete(rows)
        ml.delete(markers)
        cols = ml.ml_empty()
        for jj in ml.ml_iter(ml.ml_colon(1, ml.min(6, ml.length(f)))):
            st = ml.ml_mtimes(t, ml.ml_sub(ml.ml_get(cc, jj), ml.ml_get(crosses, jj, 1)))
            col = line(ml.ml_transpose(ml.ml_horzcat(ml.ml_add(ml.ml_get(crosses, jj, 1), st), ml.ml_add(ml.ml_get(crosses, jj, 1), st))), ml.ml_horzcat(ml.ml_neg(1), 1), 'Color', ml.ml_get(co, jj, ml.ML_COLON))
            # command: hold on
            cols = ml.ml_horzcat(col, cols)
        rows = ml.ml_empty()
        for jj in ml.ml_iter(ml.ml_colon(1, ml.min(6, ml.length(f)))):
            st = ml.ml_mtimes(t, ml.ml_sub(ml.ml_get(rr, jj), ml.ml_get(crosses, jj, 2)))
            row = line(ml.ml_horzcat(ml.ml_add(ml.ml_neg(1), ml.ml_mtimes(1.5, t)), ml.ml_add(1, ml.ml_mtimes(1.5, t))), ml.ml_transpose(ml.ml_horzcat(ml.ml_add(ml.ml_get(crosses, jj, 2), st), ml.ml_add(ml.ml_get(crosses, jj, 2), st))), 'Color', ml.ml_get(co, jj, ml.ML_COLON))
            rows = ml.ml_horzcat(row, rows)
        markers = ml.ml_empty()
        for jj in ml.ml_iter(ml.ml_colon(1, ml.min(6, ml.length(f)))):
            stx = ml.ml_mtimes(t, ml.ml_sub(ml.ml_get(dd, jj), ml.ml_get(P, jj, 1)))
            sty = ml.ml_mtimes(t, ml.ml_sub(ml.ml_get(rr, jj), ml.ml_get(P, jj, 2)))
            mark = ml.plot(ml.ml_add(ml.ml_get(P, jj, 1), stx), ml.ml_add(ml.ml_get(P, jj, 2), sty), 'Marker', '.', 'MarkerSize', 40, 'Color', ml.ml_get(co, jj, ml.ML_COLON))
            markers = ml.ml_horzcat(mark, markers)
        ml.pause(pbreak)
    ml.delete(textBox)
    annotation(gcf, 'textbox', ml.ml_horzcat(0.243441860465116, 0.701923076923077, 0.764988372093023, 0.0913461538461542), 'String', ml.ml_cell(('f(x,y) = C(y)         U          R(x)',)), 'FontSize', 20, 'FitBoxToText', 'off', 'LineStyle', 'none', 'LineWidth', 3)
    str_ = 'The end. Thanks for watching!'
    ml.pause(pbreak)
    textBox = myTextbox(str_, textBox)
    return None

def fullpan(h: Any = _UNSET, p: Any = _UNSET) -> Any:
    ml.set(gca, 'cameraviewanglemode', 'manual')
    # command: axis vis3d
    k = 36
    for i in ml.ml_iter(ml.ml_colon(1, k)):
        camorbit(10, 0, 'data', ml.ml_horzcat(0, 0, 1))
        ml.pause(p)
        ml.drawnow()
    return h

def tilt(h: Any = _UNSET, p: Any = _UNSET, whichway: Any = _UNSET) -> Any:
    ml.set(gca, 'cameraviewanglemode', 'auto')
    k = 36
    s = whichway
    for i in ml.ml_iter(ml.ml_colon(1, k)):
        camorbit(0, ml.ml_mtimes(s, 1.665), 'data', ml.ml_horzcat(0, 1, 1))
        camorbit(ml.ml_mtimes(s, 1.04), 0, 'data', ml.ml_horzcat(0, 0, 1))
        ml.pause(p)
        ml.drawnow()
    return h

def fade(alpha1: Any = _UNSET, alpha2: Any = _UNSET, h: Any = _UNSET, p: Any = _UNSET) -> Any:
    for a in ml.ml_iter(ml.ml_colon(alpha1, alpha2, ml.ml_neg(0.1))):
        alpha(h, a)
        ml.pause(p)
    return None

def mycomet(pivot: Any = _UNSET, h: Any = _UNSET, color: Any = _UNSET, p: Any = _UNSET) -> Any:
    x = ml.ml_empty()
    y = ml.ml_empty()
    t = ml.ml_colon(0, 1, 0.01)
    x = ml.zeros(1, ml.length(t))
    xeven = ml.ml_add(ml.ml_get(pivot, 1), ml.ml_mtimes(ml.ml_get(t, ml.ml_colon(1, ml.ml_end(t, 0, 1), 2)), ml.ml_sub(1, ml.ml_get(pivot, 1))))
    xodd = ml.ml_add(ml.ml_get(pivot, 1), ml.ml_mtimes(ml.ml_get(t, ml.ml_colon(2, ml.ml_end(t, 0, 1), 2)), ml.ml_sub(ml.ml_neg(1), ml.ml_get(pivot, 1))))
    x = ml.ml_set_cow(x, xeven, ml.ml_colon(1, ml.ml_end(x, 0, 1), 2))
    x = ml.ml_set_cow(x, xodd, ml.ml_colon(2, ml.ml_end(x, 0, 1), 2))
    y = ml.ml_mtimes(ml.ml_get(pivot, 2), ml.ones(ml.length(t), 1))
    if ml.ml_bool(ml.verLessThan('matlab', '8.4')):
        body = line('parent', h, 'color', color, 'linestyle', '-', 'LineWidth', 3, 'erase', 'none', 'xdata', ml.ml_empty(), 'ydata', ml.ml_empty())
        for jj in ml.ml_iter(1):
            ml.set(body, 'xdata', ml.ml_get(x, jj), 'ydata', ml.ml_get(y, jj))
            ml.drawnow()
            # command: hold on
        for jj in ml.ml_iter(ml.ml_colon(2, ml.length(x))):
            j = ml.ml_colon(ml.ml_sub(jj, 1), jj)
            ml.set(body, 'xdata', ml.ml_get(x, j), 'ydata', ml.ml_get(y, j))
            ml.drawnow()
            ml.pause(p)
        body2 = line('parent', h, 'color', color, 'linestyle', '-', 'LineWidth', 2, 'erase', 'none', 'xdata', ml.ml_empty(), 'ydata', ml.ml_empty())
        x = ml.ml_mtimes(ml.ml_get(pivot, 1), ml.ones(ml.length(t), 1))
        yeven = ml.ml_add(ml.ml_get(pivot, 2), ml.ml_mtimes(ml.ml_get(t, ml.ml_colon(1, ml.ml_end(t, 0, 1), 2)), ml.ml_sub(1, ml.ml_get(pivot, 2))))
        yodd = ml.ml_add(ml.ml_get(pivot, 2), ml.ml_mtimes(ml.ml_get(t, ml.ml_colon(2, ml.ml_end(t, 0, 1), 2)), ml.ml_sub(ml.ml_neg(1), ml.ml_get(pivot, 2))))
        y = ml.ml_set_cow(y, yeven, ml.ml_colon(1, ml.ml_end(y, 0, 1), 2))
        y = ml.ml_set_cow(y, yodd, ml.ml_colon(2, ml.ml_end(y, 0, 1), 2))
        for jj in ml.ml_iter(1):
            ml.set(body2, 'xdata', ml.ml_get(x, jj), 'ydata', ml.ml_get(y, jj))
            ml.drawnow()
        for jj in ml.ml_iter(ml.ml_colon(2, ml.length(x))):
            j = ml.ml_colon(ml.ml_sub(jj, 1), jj)
            ml.set(body2, 'xdata', ml.ml_get(x, j), 'ydata', ml.ml_get(y, j))
            ml.drawnow()
            ml.pause(p)
    else:
        body = animatedline('parent', h, 'color', color, 'linestyle', '-', 'LineWidth', 3)
        body2 = animatedline('parent', h, 'color', color, 'linestyle', '-', 'LineWidth', 3)
        for k in ml.ml_iter(ml.ml_colon(1, ml.length(x))):
            addpoints(body, ml.ml_get(x, k), ml.ml_get(y, k))
            ml.pause(p)
            # command: drawnow update
        x = ml.ml_mtimes(ml.ml_get(pivot, 1), ml.ones(ml.length(t), 1))
        yeven = ml.ml_add(ml.ml_get(pivot, 2), ml.ml_mtimes(ml.ml_get(t, ml.ml_colon(1, ml.ml_end(t, 0, 1), 2)), ml.ml_sub(1, ml.ml_get(pivot, 2))))
        yodd = ml.ml_add(ml.ml_get(pivot, 2), ml.ml_mtimes(ml.ml_get(t, ml.ml_colon(2, ml.ml_end(t, 0, 1), 2)), ml.ml_sub(ml.ml_neg(1), ml.ml_get(pivot, 2))))
        y = ml.ml_set_cow(y, yeven, ml.ml_colon(1, ml.ml_end(y, 0, 1), 2))
        y = ml.ml_set_cow(y, yodd, ml.ml_colon(2, ml.ml_end(y, 0, 1), 2))
        for k in ml.ml_iter(ml.ml_colon(1, ml.length(x))):
            addpoints(body2, ml.ml_get(x, k), ml.ml_get(y, k))
            ml.pause(p)
            # command: drawnow update
    h = ml.ml_cell((ml.ml_horzcat(body, body2),))
    return h

def mypause(n: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.ml_eq(n, ml.inf)):
        pause
    else:
        ml.pause(n)
    return None

def myTextbox(str_: Any = _UNSET, oldBox: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (str_, oldBox) if _a is not _UNSET])
    textBox = ml.ml_empty()
    if ml.ml_bool(ml.ml_gt(_nargin, 1)):
        try:
            ml.delete(oldBox)
        except Exception:
            pass
    textBox = annotation('textbox', ml.ml_horzcat(0.05, 0.025, 0.9, 0.25), 'String', str_, 'fontsize', 18, 'linewidth', 1)
    return textBox

def myACA(f: Any = _UNSET, nGridPoints: Any = _UNSET, nIter: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        P = ml.ml_empty()
        ff = ml.ml_empty()
        e = ml.ml_empty()
        scl = ml.ml_empty()
        sclinf = ml.ml_empty()
        pts = ml.ml_empty()
        nPlotGrid = 200
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, chebpts(nPlotGrid))
        xx = _out_0
        yy = _out_1
        B = ml.feval(f, xx, yy)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, chebpts(nGridPoints))
        xx = _out_0
        yy = _out_1
        A = ml.feval(f, xx, yy)
        scl = ml.max(ml.max(A))
        sclinf = ml.min(ml.min(A))
        zz = ml.ml_mtimes(ml.ml_sub(ml.max(ml.max(A)), 1e-1), ml.ones(ml.ml_mpower(nGridPoints, 2), 1))
        # command: hold on
        pts = ml.plot3(ml.ml_get(xx, ml.ML_COLON), ml.ml_get(yy, ml.ML_COLON), zz, 'Marker', '.', 'MarkerSize', 20, 'Color', 'k', 'LineStyle', 'none')
        xpts = chebpts(nGridPoints)
        P = ml.zeros(nIter, 2)
        ff = ml.cell(nIter, 1)
        e = ml.zeros(nIter, 1)
        for j in ml.ml_iter(ml.ml_colon(1, nIter)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.reshape(A, ml.numel(A), 1)))
            ind = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ind2sub, ml.size(A), ind)
            row = _out_0
            col = _out_1
            P = ml.ml_set_cow(P, ml.ml_horzcat(ml.ml_get(xpts, col), ml.ml_get(xpts, row)), j, ml.ML_COLON)
            A = ml.ml_sub(A, ml.ml_rdivide(ml.ml_mtimes(ml.ml_get(A, ml.ML_COLON, col), ml.ml_get(A, row, ml.ML_COLON)), ml.ml_get(A, row, col)))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(ml.reshape(B, ml.numel(B), 1)))
            ind = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ind2sub, ml.size(B), ind)
            row = _out_0
            col = _out_1
            B = ml.ml_sub(B, ml.ml_rdivide(ml.ml_mtimes(ml.ml_get(B, ml.ML_COLON, col), ml.ml_get(B, row, ml.ML_COLON)), ml.ml_get(B, row, col)))
            ff = ml.ml_cell_set(ff, B, j)
            e = ml.ml_set_cow(e, ml.norm(A), j)
        return ml.ml_return_n(_nargout, P, ff, e, scl, sclinf, pts)
