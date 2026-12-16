"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_plot_xylim.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plot_xylim(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    pass1 = ml.ml_empty()
    pass2 = ml.ml_empty()
    pass3 = ml.ml_empty()
    tol = 1e-4
    hfig = figure
    ml.set(hfig, 'visible', 'off')
    dom1 = ml.ml_horzcat(0, ml.pi)
    pass1 = ml.ml_empty()
    x = chebfun((lambda x: x), dom1)
    ml.plot(x)
    pass1 = ml.ml_set(pass1, ml.ml_lt(ml.norm(ml.ml_sub(dom1, ml.get(gca, 'xlim'))), tol), ml.ml_add(ml.length(pass1), 1))
    ml.plot(ml.ml_mtimes(0.62, ml.sin(x)))
    yl = ml.get(gca, 'ylim')
    ml.plot(ml.ml_mtimes(0.62, ml.ml_horzcat(ml.sin(x), ml.ml_mtimes(0, x), ml.ml_neg(ml.sin(x)))))
    yl = ml.get(gca, 'ylim')
    pass1 = ml.ml_set(pass1, ml.strcmp(ml.get(gca, 'ylimmode'), 'auto'), ml.ml_add(ml.length(pass1), 1))
    ml.plot(ml.sin(x))
    # command: hold on
    ml.plot(ml.ml_neg(ml.sin(x)))
    pass1 = ml.ml_set(pass1, ml.strcmp(ml.get(gca, 'ylimmode'), 'auto'), ml.ml_add(ml.length(pass1), 1))
    # command: hold off
    ml.plot(ml.ml_mtimes(0.62, ml.sin(x)))
    # command: hold on
    ml.plot(ml.ml_mtimes(ml.ml_neg(0.62), ml.sin(x)))
    yl = ml.get(gca, 'ylim')
    pass1 = ml.ml_set(pass1, ml.strcmp(ml.get(gca, 'ylimmode'), 'auto'), ml.ml_add(ml.length(pass1), 1))
    # command: hold off
    dom2 = ml.ml_horzcat(ml.ml_neg(ml.inf), 0)
    pass2 = ml.ml_empty()
    f = chebfun((lambda x: ml.exp(x)), dom2)
    ml.plot(f)
    pass2 = ml.ml_set(pass2, ml.strcmp(ml.get(gca, 'xlimmode'), 'manual'), ml.ml_add(ml.length(pass2), 1))
    pass2 = ml.ml_set(pass2, ml.strcmp(ml.get(gca, 'ylimmode'), 'auto'), ml.ml_add(ml.length(pass2), 1))
    xl = ml.get(gca, 'xlim')
    pass2 = ml.ml_set(pass2, ml.ml_lt(ml.norm(ml.ml_sub(xl, ml.ml_horzcat(ml.ml_neg(10), 0))), tol), ml.ml_add(ml.length(pass2), 1))
    g = chebfun((lambda x: ml.ml_mtimes(ml.ml_neg(0.62), ml.exp(x))), dom2)
    ml.plot(g)
    pass2 = ml.ml_set(pass2, ml.strcmp(ml.get(gca, 'ylimmode'), 'auto'), ml.ml_add(ml.length(pass2), 1))
    yl = ml.get(gca, 'ylim')
    pass2 = ml.ml_set(pass2, ml.ml_gt(ml.norm(ml.ml_sub(ml.ml_get(yl, 1), 0.62)), 0.05), ml.ml_add(ml.length(pass2), 1))
    dom3 = ml.ml_horzcat(ml.ml_neg(20), 20)
    h = chebfun((lambda x: ml.cos(x)), dom3)
    # command: hold on
    ml.plot(h, 'r')
    xl = ml.get(gca, 'xlim')
    pass2 = ml.ml_set(pass2, ml.ml_lt(ml.norm(ml.ml_sub(xl, dom3)), tol), ml.ml_add(ml.length(pass2), 1))
    # command: hold off
    ml.plot(h, 'g')
    # command: hold on
    ml.plot(g)
    xl = ml.get(gca, 'xlim')
    pass2 = ml.ml_set(pass2, ml.ml_lt(ml.norm(ml.ml_sub(xl, dom3)), tol), ml.ml_add(ml.length(pass2), 1))
    # command: hold off
    dom4 = ml.ml_horzcat(ml.ml_neg(2), 2)
    h = chebfun((lambda x: ml.cos(x)), dom4)
    ml.plot(g)
    # command: hold on
    ml.plot(h, 'r')
    xl = ml.get(gca, 'xlim')
    pass2 = ml.ml_set(pass2, ml.ml_lt(ml.norm(ml.ml_sub(xl, ml.ml_horzcat(ml.ml_neg(10), 2))), tol), ml.ml_add(ml.length(pass2), 1))
    # command: hold off
    ml.plot(h, 'g')
    # command: hold on
    ml.plot(g)
    xl = ml.get(gca, 'xlim')
    pass2 = ml.ml_set(pass2, ml.ml_lt(ml.norm(ml.ml_sub(xl, ml.ml_horzcat(ml.ml_neg(10), 2))), tol), ml.ml_add(ml.length(pass2), 1))
    # command: hold off
    pass3 = ml.ml_empty()
    f1 = ml.ml_mtimes(11.3, ml.sin(x))
    f2 = ml.ml_rdivide(1, x)
    ml.plot(f2)
    pass3 = ml.ml_set(pass3, ml.strcmp(ml.get(gca, 'xlimmode'), 'manual'), ml.ml_add(ml.length(pass3), 1))
    pass3 = ml.ml_set(pass3, ml.strcmp(ml.get(gca, 'ylimmode'), 'manual'), ml.ml_add(ml.length(pass3), 1))
    xl = ml.get(gca, 'xlim')
    yl = ml.get(gca, 'ylim')
    pass3 = ml.ml_set(pass3, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(yl, 1), ml.ml_mrdivide(1, ml.ml_get(xl, 2)))), tol)) and ml.ml_bool(ml.ml_lt(ml.ml_get(yl, 2), 10))), ml.ml_add(ml.length(pass3), 1))
    # command: hold on
    ml.plot(f1, 'r')
    yl = ml.get(gca, 'ylim')
    pass3 = ml.ml_set(pass3, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_get(yl, 1)), tol)) and ml.ml_bool(ml.ml_gt(ml.ml_get(yl, 2), 10))), ml.ml_add(ml.length(pass3), 1))
    # command: hold off
    ml.plot(f1, 'g')
    ylOld = ml.get(gca, 'ylim')
    # command: hold on
    ml.plot(f2)
    ylNew = ml.get(gca, 'ylim')
    pass3 = ml.ml_set(pass3, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(ylOld, 1), ml.ml_get(ylNew, 1))), tol)) and ml.ml_bool(ml.ml_gt(ml.ml_get(ylNew, 2), 10))), ml.ml_add(ml.length(pass3), 1))
    # command: hold off
    f = chebfun((lambda x: x), ml.ml_horzcat(ml.ml_neg(ml.inf), ml.inf))
    ml.plot(f)
    xl = ml.get(gca, 'xlim')
    yl = ml.get(gca, 'ylim')
    pass3 = ml.ml_set(pass3, (ml.ml_bool(ml.ml_lt(ml.abs(ml.sum(xl)), 1e-10)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.sum(yl)), 1e-10))), ml.ml_add(ml.length(pass3), 1))
    pass_ = ml.ml_horzcat(pass1, pass2, pass3)
    ml.close(hfig)
    return pass_
