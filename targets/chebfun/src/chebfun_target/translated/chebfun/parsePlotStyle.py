"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/parsePlotStyle.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def parsePlotStyle(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        lineStyle = ml.ml_empty()
        pointStyle = ml.ml_empty()
        jumpStyle = ml.ml_empty()
        deltaStyle = ml.ml_empty()
        out = ml.ml_empty()
        lineOpts = ml.ml_cell(('LineStyle', 'LineWidth'))
        pointOpts = ml.ml_cell(('Marker', 'MarkerSize', 'MarkerFaceColor', 'MarkerEdgeColor'))
        lineStyle = ml.ml_cell()
        pointStyle = ml.ml_cell()
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, parseLineStyle, *(varargin[0] if varargin else ()))
        jumpStyle = _out_0
        deltaStyle = _out_1
        varargin = _out_2
        k = 1
        while ml.ml_bool(ml.ml_lt(k, ml.numel(varargin))):
            vk = ml.ml_cell_get(varargin, k)
            if ml.ml_bool(ml.any(ml.strncmpi(vk, lineOpts, 5))):
                lineStyle = ml.ml_horzcat(lineStyle, vk, ml.ml_cell_get(varargin, ml.ml_add(k, 1)))
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_colon(k, ml.ml_add(k, 1)))
            elif ml.ml_bool(ml.any(ml.strncmpi(vk, pointOpts, 6))):
                pointStyle = ml.ml_horzcat(pointStyle, vk, ml.ml_cell_get(varargin, ml.ml_add(k, 1)))
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_colon(k, ml.ml_add(k, 1)))
            elif ml.ml_bool(ml.strcmpi(vk, 'color')):
                lineStyle = ml.ml_horzcat(lineStyle, vk, ml.ml_cell_get(varargin, ml.ml_add(k, 1)))
                pointStyle = ml.ml_horzcat(pointStyle, vk, ml.ml_cell_get(varargin, ml.ml_add(k, 1)))
                jumpStyle = ml.ml_horzcat(jumpStyle, vk, ml.ml_cell_get(varargin, ml.ml_add(k, 1)))
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_colon(k, ml.ml_add(k, 1)))
            else:
                k = ml.ml_add(k, 1)
        out = varargin
        return ml.ml_return_n(_nargout, lineStyle, pointStyle, jumpStyle, deltaStyle, out)

def parseLineStyle(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        jumpStyle = ml.ml_empty()
        deltaStyle = ml.ml_empty()
        jumpStyle = ml.ml_cell()
        deltaStyle = ml.ml_cell()
        N = ml.numel(varargin)
        k = 1
        while ml.ml_bool(ml.ml_le(k, N)):
            if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, k), 'jumpline')):
                jumpStyle = parseStyle(ml.ml_cell_get(varargin, ml.ml_add(k, 1)))
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_colon(k, ml.ml_add(k, 1)))
                N = ml.ml_sub(N, 2)
            elif ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, k), 'deltaline')):
                deltaStyle = parseStyle(ml.ml_cell_get(varargin, ml.ml_add(k, 1)))
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_colon(k, ml.ml_add(k, 1)))
                N = ml.ml_sub(N, 2)
            k = ml.ml_add(k, 1)
        return ml.ml_return_n(_nargout, jumpStyle, deltaStyle, varargin)

def parseStyle(styleString: Any = _UNSET) -> Any:
    style = ml.ml_empty()
    if ml.ml_bool(ml.iscell(styleString)):
        _out_0, _out_1 = ml.ml_call_nargout(2, parseMATLABLineStyle, ml.ml_cell_get(styleString, 1))
        styleArgs = _out_0
        isValidStyle = _out_1
        if ml.ml_bool(isValidStyle):
            style = ml.ml_horzcat(styleArgs, ml.ml_cell_get(styleString, ml.ml_colon(2, ml.ml_end(styleString, 0, 1))))
        else:
            style = styleString
        return style
    style = parseMATLABLineStyle(styleString)
    if ml.ml_bool(ml.any(ml.strcmpi(styleString, ml.ml_cell(('none', 'off', ''))))):
        style = ml.ml_cell(('LineStyle', 'none'))
    return style

def parseMATLABLineStyle(str_: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        if str_ is not _UNSET:
            str_ = ml.ml_copy(str_)
        styleArgs = ml.ml_empty()
        isValidStyle = ml.ml_empty()
        styleArgs = ml.ml_cell()
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.regexp, str_, '--|-\\.|-|:')
        indS = _out_0
        indE = _out_1
        line = _out_3
        str_ = ml.ml_set_cow(str_, ml.ml_empty(), ml.ml_colon(indS, indE))
        if ml.ml_bool(ml.ml_not(ml.isempty(line))):
            styleArgs = ml.ml_horzcat(styleArgs, 'LineStyle', line)
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.regexp, str_, '[.ox+*sdv^<>ph]')
        indS = _out_0
        indE = _out_1
        marker = _out_3
        str_ = ml.ml_set_cow(str_, ml.ml_empty(), ml.ml_colon(indS, indE))
        if ml.ml_bool(ml.ml_not(ml.isempty(marker))):
            styleArgs = ml.ml_horzcat(styleArgs, 'Marker', marker)
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.regexp, str_, '[bgrcmykw]')
        indS = _out_0
        indE = _out_1
        color = _out_3
        str_ = ml.ml_set_cow(str_, ml.ml_empty(), ml.ml_colon(indS, indE))
        if ml.ml_bool(ml.ml_not(ml.isempty(color))):
            styleArgs = ml.ml_horzcat(styleArgs, 'Color', color)
        isValidStyle = ml.isempty(str_)
        return ml.ml_return_n(_nargout, styleArgs, isValidStyle)
