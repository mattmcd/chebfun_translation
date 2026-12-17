"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_pde15s.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
pdeset = LazySymbol('chebfun_target.translated.pdeset', 'pdeset')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_pde15s(pref: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    pass_ = ml.ml_empty()
    bc = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e5, ml.ml_getfield(pref, 'chebfuneps'))
    globalPref = chebfunpref()
    try:
        chebfunpref.setDefaults('tech', chebtech1)
        f = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))), ml.ml_horzcat(ml.ml_neg(2.5), 3))
        bc = ml.ml_setfield(bc, 'left', (lambda u: ml.diff(u)))
        bc = ml.ml_setfield(bc, 'right', 0)
        opts = pdeset('plot', 'off')
        uu = ml.ml_dispatch('pde15s', (lambda t, x, u: ml.ml_add(ml.ml_mtimes(0.1, ml.diff(u, 2)), ml.diff(u))), ml.ml_colon(0, 1, 0.1), f, bc, opts)
        chebfunpref.setDefaults('tech', chebtech2)
        f = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))), ml.ml_horzcat(ml.ml_neg(2.5), 3))
        bc = ml.ml_setfield(bc, 'left', (lambda u: ml.diff(u)))
        bc = ml.ml_setfield(bc, 'right', 0)
        opts = pdeset('plot', 'off')
        vv = ml.ml_dispatch('pde15s', (lambda t, x, u: ml.ml_add(ml.ml_mtimes(0.1, ml.diff(u, 2)), ml.diff(u))), ml.ml_colon(0, 1, 0.1), f, bc, opts)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(uu, vv)), tol), 1)
        chebfunpref.setDefaults(globalPref)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        chebfunpref.setDefaults(globalPref)
        ml.rethrow(ME)
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        doTests()
    return pass_

def doTests() -> Any:
    bc = ml.ml_empty()
    # command: close all
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun('x', d)
    u = ml.exp(ml.ml_mtimes(3, ml.sin(ml.ml_mtimes(ml.pi, x))))
    ml.plot(u)
    # command: hold on
    f = (lambda u: ml.ml_neg(ml.diff(u)))
    opts = pdeset('eps', 1e-4, 'abstol', 1e-4, 'reltol', 1e-4, 'plot', 1)
    uu = ml.ml_dispatch('pde23t', f, ml.ml_colon(0, 2, 0.05), u, 'periodic', opts)
    # command: close all
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun('x', d)
    u = ml.exp(ml.ml_mtimes(3, ml.sin(ml.ml_mtimes(ml.pi, x))))
    f = (lambda t, x, u: ml.ml_times(ml.ml_neg(ml.ml_add(1, ml.ml_mtimes(0.3, ml.sin(ml.ml_mtimes(ml.pi, x))))), ml.diff(u)))
    opts = pdeset('eps', 1e-4, 'abstol', 1e-4, 'reltol', 1e-4, 'plot', 1)
    uu = ml.ml_dispatch('pde23t', f, ml.ml_colon(0, 2.5, 0.05), u, 'periodic', opts)
    # command: close all
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun('x', d)
    u = ml.ml_times(ml.ml_sub(1, ml.ml_power(x, 2)), ml.exp(ml.ml_mtimes(ml.ml_neg(30), ml.ml_power(ml.ml_add(x, 0.5), 2))))
    f = (lambda t, x, u: ml.ml_add(ml.ml_neg(ml.diff(u)), ml.ml_mtimes(0.002, ml.diff(u, 2))))
    opts = pdeset('plot', 1)
    uu = ml.ml_dispatch('pde15s', f, ml.ml_colon(0, 2, 0.05), u, 'dirichlet', opts)
    ml.ml_dispatch('waterfall', uu)
    shg
    # command: close all
    E = 1e-1
    d = ml.ml_horzcat(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(3), ml.pi), 4), ml.pi)
    x = chebfun('x', d)
    u = ml.sin(ml.ml_mtimes(2, x))
    f = (lambda E=E: (lambda t, x, u: ml.ml_add(ml.ml_mtimes(E, ml.diff(u, 2)), ml.diff(u))))()
    lbc = ml.ml_cell(('neumann', 0))
    rbc = ml.ml_cell(('dirichlet', 0))
    bc = struct
    bc = ml.ml_setfield(bc, 'left', lbc)
    bc = ml.ml_setfield(bc, 'right', rbc)
    opts = pdeset('HoldPlot', 'on')
    tt = ml.linspace(0, 5, 21)
    uu = ml.ml_dispatch('pde15s', f, tt, u, bc, opts)
    # command: close all
    E = 1e-1
    d = ml.ml_horzcat(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(3), ml.pi), 4), ml.pi)
    x = chebfun('x', d)
    u = ml.sin(ml.ml_mtimes(2, x))
    f = (lambda E=E: (lambda t, x, u: ml.ml_add(ml.ml_mtimes(E, ml.diff(u, 2)), ml.diff(u))))()
    lbc = 'neumann'
    rbc = (lambda t, u: ml.ml_sub(u, ml.ml_mtimes(0.1, ml.sin(t))))
    bc = struct
    bc = ml.ml_setfield(bc, 'left', lbc)
    bc = ml.ml_setfield(bc, 'right', rbc)
    opts = pdeset('holdPlot', 'on')
    tt = ml.linspace(0, 3, 51)
    uu = ml.ml_dispatch('pde15s', f, tt, u, bc, opts)
    # command: close all
    E = 1e-1
    d = ml.ml_horzcat(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(3), ml.pi), 4), ml.pi)
    x = chebfun('x', d)
    u = ml.sin(ml.ml_mtimes(2, x))
    f = (lambda E=E: (lambda t, x, u: ml.ml_add(ml.ml_mtimes(E, ml.diff(u, 2)), ml.diff(u))))()
    rbc = (lambda t, u: ml.ml_sub(u, ml.ml_mtimes(0.1, ml.sin(t))))
    mid = (lambda d=d: (lambda t, x, u: ml.ml_sub(ml.feval(u, ml.ml_get(d, 1)), 1)))()
    bc = struct
    bc = ml.ml_setfield(bc, 'left', ml.ml_empty())
    bc = ml.ml_setfield(bc, 'right', rbc)
    bc = ml.ml_setfield(bc, 'middle', mid)
    opts = pdeset('holdPlot', 'on')
    tt = ml.linspace(0, 3, 51)
    uu = ml.ml_dispatch('pde15s', f, tt, u, bc, opts)
    # command: close all
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun('x', d)
    u = ml.ml_mrdivide(ml.ml_times(ml.ml_power(ml.ml_sub(1, ml.ml_power(x, 2)), 2), ml.ml_add(1, ml.sin(ml.ml_mtimes(12, x)))), 2)
    f = (lambda u: ml.ml_add(ml.ml_times(u, ml.ml_sub(1, u)), ml.ml_mtimes(5e-4, ml.diff(u, 2))))
    ml.ml_dispatch('pde15s', f, ml.ml_colon(0, 5, 0.1), u, 'neumann')
    # command: close all
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun('x', d)
    u = ml.ml_sub(ml.ml_mtimes(0.53, x), ml.ml_mtimes(0.47, ml.sin(ml.ml_mtimes(ml.ml_mtimes(1.5, ml.pi), x))))
    f = (lambda u: ml.ml_add(ml.ml_times(u, ml.ml_sub(1, ml.ml_power(u, 2))), ml.ml_mtimes(5e-4, ml.diff(u, 2))))
    bc = struct
    bc = ml.ml_setfield(bc, 'left', (lambda u: ml.ml_add(u, 1)))
    bc = ml.ml_setfield(bc, 'right', (lambda u: ml.ml_sub(u, 1)))
    opts = pdeset('Ylim', ml.ml_horzcat(ml.ml_neg(1.1), 1.1))
    ml.ml_dispatch('pde15s', f, ml.ml_colon(0, 3, 0.1), u, bc, opts)
    # command: close all
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun('x', d)
    u = ml.ml_times(ml.ml_sub(1, ml.ml_power(x, 2)), ml.exp(ml.ml_mtimes(ml.ml_neg(30), ml.ml_power(ml.ml_add(x, 0.5), 2))))
    f = (lambda u: ml.ml_add(ml.ml_neg(ml.diff(ml.ml_power(u, 2))), ml.ml_mtimes(0.01, ml.diff(u, 2))))
    ml.ml_dispatch('pde15s', f, ml.ml_colon(0, 3, 0.1), u, 'dirichlet')
    # command: close all
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun('x', d)
    u = ml.ml_add(1, ml.ml_mtimes(0.5, ml.exp(ml.ml_mtimes(ml.ml_neg(40), ml.ml_power(x, 2)))))
    bc = struct
    bc = ml.ml_setfield(bc, 'left', (lambda u: ml.ml_vertcat(ml.ml_sub(u, 1), ml.diff(u))))
    bc = ml.ml_setfield(bc, 'right', (lambda u: ml.ml_vertcat(ml.ml_sub(u, 1), ml.diff(u))))
    f = (lambda u: ml.ml_sub(ml.ml_sub(ml.ml_times(u, ml.diff(u)), ml.diff(u, 2)), ml.ml_mtimes(0.006, ml.diff(u, 4))))
    u = ml.ml_dispatch('pde15s', f, ml.ml_colon(0, 0.5, 0.01), u, bc)
    # command: close all
    E = 1e-1
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun('x', d)
    u = ml.ml_sub(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(6), ml.pi), ml.ml_power(x, 2))))
    ml.plot(u)
    opts = pdeset('plot', 1)
    bc = struct
    bc = ml.ml_setfield(bc, 'left', (lambda u: ml.ml_vertcat(ml.ml_add(u, 1), ml.diff(u))))
    bc = ml.ml_setfield(bc, 'right', (lambda u: ml.ml_vertcat(ml.ml_add(u, 1), ml.diff(u))))
    f = (lambda t, x, u: ml.ml_sub(ml.ml_add(ml.ml_neg(ml.diff(u, 4)), ml.diff(ml.ml_power(u, 3), 2)), ml.diff(u, 2)))
    tt = ml.linspace(0, 0.02, 51)
    uu = ml.ml_dispatch('pde15s', f, tt, u, bc, opts)
    dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    t = ml.ml_colon(0, 4, 0.1)
    pdefun = (lambda t, x, u: ml.ml_add(ml.ml_times(0.02, ml.diff(u, 2)), ml.ml_times(ml.cumsum(u), ml.sum(u))))
    bc = ml.ml_setfield(bc, 'left', 'dirichlet')
    bc = ml.ml_setfield(bc, 'right', 'dirichlet')
    x = chebfun((lambda x: x), dom)
    u0 = ml.ml_times(ml.ml_sub(1, ml.ml_power(x, 2)), ml.exp(ml.ml_times(ml.ml_neg(30), ml.ml_power(ml.ml_add(x, 0.5), 2))))
    opts = pdeset('Eps', 1e-6, 'Ylim', ml.ml_horzcat(0, 1.4))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'pde15s', pdefun, t, u0, bc, opts)
    t = _out_0
    u = _out_1
    # command: close all
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun('x', d)
    u = ml.ml_vertcat(chebfun(1, d), chebfun(1, d))
    f = (lambda t, x, u, v: ml.ml_vertcat(ml.ml_add(ml.ml_add(ml.ml_neg(u), ml.ml_times(ml.ml_add(x, 1), v)), ml.ml_mtimes(0.1, ml.diff(u, 2))), ml.ml_add(ml.ml_sub(u, ml.ml_times(ml.ml_add(x, 1), v)), ml.ml_mtimes(0.2, ml.diff(v, 2)))))
    bc = ml.ml_setfield(bc, 'left', (lambda u, v: ml.ml_horzcat(ml.diff(u), ml.diff(v))))
    bc = ml.ml_setfield(bc, 'right', ml.ml_getfield(bc, 'left'))
    opts = pdeset('plot', 1)
    uu = ml.ml_dispatch('pde15s', f, ml.ml_colon(0, 3, 0.05), u, bc, opts)
    # command: close all
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun('x', d)
    u = ml.ml_vertcat(ml.ml_sub(1, ml.erf(ml.ml_mtimes(10, ml.ml_add(x, 0.7)))), ml.ml_add(1, ml.erf(ml.ml_mtimes(10, ml.ml_sub(x, 0.7)))), chebfun(0, d))
    f = (lambda u, v, w: ml.ml_vertcat(ml.ml_sub(ml.ml_mtimes(0.1, ml.diff(u, 2)), ml.ml_times(ml.ml_mtimes(100, u), v)), ml.ml_sub(ml.ml_mtimes(0.2, ml.diff(v, 2)), ml.ml_times(ml.ml_mtimes(100, u), v)), ml.ml_add(ml.ml_mtimes(0.001, ml.diff(w, 2)), ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, 100), u), v))))
    bc = 'neumann'
    uu = ml.ml_dispatch('pde15s', f, ml.ml_colon(0, 3, 0.1), u, bc)
    # command: close all
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun('x', d)
    u = ml.ml_vertcat(chebfun(1, d), chebfun(1, d))
    f = (lambda t, x, u, v: ml.ml_vertcat(ml.ml_add(ml.ml_add(ml.ml_neg(u), ml.ml_times(ml.ml_add(x, 1), v)), ml.ml_mtimes(0.1, ml.diff(u, 2))), ml.ml_add(ml.ml_sub(u, ml.ml_times(ml.ml_add(x, 1), v)), ml.ml_mtimes(0.2, ml.diff(v, 2)))))
    bc = struct
    bc = ml.ml_setfield(bc, 'left', (lambda t, x, u, v: ml.ml_vertcat(ml.ml_add(ml.diff(u), ml.ml_rdivide(ml.ml_mtimes(t, ml.sin(u)), v)), ml.diff(v))))
    bc = ml.ml_setfield(bc, 'right', (lambda t, x, u, v: ml.ml_vertcat(ml.diff(u), ml.ml_add(ml.ml_times(ml.diff(v), v), ml.sin(ml.ml_mtimes(ml.ml_mtimes(5, ml.pi), t))))))
    uu = ml.ml_dispatch('pde15s', f, ml.ml_colon(0, 1, 0.05), u, bc)
    # command: close all
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun('x', d)
    u = ml.ml_times(ml.exp(ml.ml_mtimes(ml.ml_neg(20), ml.ml_power(x, 2))), ml.sin(ml.ml_mtimes(14, x)))
    u = ml.ml_vertcat(u, ml.ml_neg(u))
    f = (lambda u, v: ml.ml_vertcat(ml.diff(v), ml.diff(u)))
    bc = ml.ml_setfield(bc, 'left', (lambda u, v: u))
    bc = ml.ml_setfield(bc, 'right', (lambda u, v: v))
    opt = pdeset('eps', 1e-6, 'Ylim', ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 2), ml.ml_horzcat(ml.ml_neg(1), 1)), 'AbsTol', 1e-6, 'RelTol', 1e-6)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'pde23t', f, ml.ml_colon(0, 2, 0.05), u, bc, opt)
    t = _out_0
    u = _out_1
    v = _out_2
    # command: close all
    x = chebfun('x')
    u = ml.ml_add(1, ml.ml_mtimes(0.5, ml.exp(ml.ml_mtimes(ml.ml_neg(40), ml.ml_power(x, 2)))))
    bcc = (lambda x, t, u: ml.ml_vertcat(ml.ml_sub(ml.ml_get(u, ml.ml_neg(1)), 1), ml.feval(ml.diff(u), ml.ml_neg(1)), ml.ml_sub(ml.ml_get(u, 1), 1), ml.feval(ml.diff(u), 1)))
    f = (lambda u: ml.ml_sub(ml.ml_sub(ml.ml_times(u, ml.diff(u)), ml.diff(u, 2)), ml.ml_mtimes(0.006, ml.diff(u, 4))))
    opts = pdeset('Ylim', ml.ml_horzcat(ml.ml_neg(30), 30), 'PlotStyle', ml.ml_cell(('LineWidth', 2)))
    uu = ml.ml_dispatch('pde15s', f, ml.ml_colon(0, 0.5, 0.025), u, bcc, opts)
    # command: close all
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    x = chebfun('x', d)
    u = ml.exp(ml.ml_mtimes(3, ml.sin(ml.ml_mtimes(ml.pi, x))))
    f = (lambda u, t, x, diff: ml.ml_times(ml.ml_neg(ml.ml_add(1, ml.ml_mtimes(0.3, ml.sin(ml.ml_mtimes(ml.pi, x))))), ml.ml_get(diff, u)))
    opts = pdeset('eps', 1e-4, 'abstol', 1e-4, 'reltol', 1e-4, 'plot', 1)
    uu = ml.ml_dispatch('pde23t', f, ml.ml_colon(0, 2, 0.05), u, 'periodic', opts)
    # command: close all
    d = domain(ml.ml_neg(1), 1)
    x = chebfun('x')
    I = ml.eye(d)
    D = ml.diff(d)
    u = ml.ml_add(1, ml.ml_mtimes(0.5, ml.exp(ml.ml_mtimes(ml.ml_neg(40), ml.ml_power(x, 2)))))
    bc = ml.ml_setfield(bc, 'left', ml.struct('op', ml.ml_cell((I, D)), 'val', ml.ml_cell((1, 2))))
    bc = ml.ml_setfield(bc, 'right', ml.struct('op', ml.ml_cell((I, D)), 'val', ml.ml_cell((1, 2))))
    f = (lambda u, diff: ml.ml_sub(ml.ml_sub(ml.ml_times(u, ml.ml_get(diff, u)), ml.ml_get(diff, u, 2)), ml.ml_mtimes(0.006, ml.ml_get(diff, u, 4))))
    try:
        uu = ml.ml_dispatch('pde15s', f, ml.ml_colon(0, 0.5, 0.01), u, bc)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        if ml.ml_bool(ml.ml_not(ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:pde15s:bcstruct'))):
            ml.rethrow(ME)
    x = chebfun('x', ml.ml_horzcat(ml.ml_neg(1), 1))
    u = ml.ml_horzcat(ml.ml_sub(1, ml.erf(ml.ml_mtimes(10, ml.ml_add(x, 0.7)))), ml.ml_add(1, ml.erf(ml.ml_mtimes(10, ml.ml_sub(x, 0.7)))), 0)
    f = (lambda u, v, w, diff: ml.ml_horzcat(ml.ml_sub(ml.ml_mtimes(0.1, ml.ml_get(diff, u, 2)), ml.ml_times(ml.ml_mtimes(100, u), v)), ml.ml_sub(ml.ml_mtimes(0.2, ml.ml_get(diff, v, 2)), ml.ml_times(ml.ml_mtimes(100, u), v)), ml.ml_add(ml.ml_mtimes(0.001, ml.ml_get(diff, w, 2)), ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, 100), u), v))))
    bc = 'neumann'
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'pde15s', f, ml.ml_colon(0, 3, 0.1), u, bc)
    t = _out_0
    u = _out_1
    v = _out_2
    w = _out_3
    dom = ml.ml_horzcat(0, 1)
    t = ml.ml_horzcat(0, 0.1)
    bc = 'periodic'
    pdefun = (lambda t, x, u, v: ml.ml_vertcat(ml.diff(v), ml.diff(u)))
    x = chebfun((lambda x: x), dom)
    ic = ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), 0)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'pde23t', pdefun, t, ic, bc)
    t = _out_0
    u = _out_1
    v = _out_2
    return None
