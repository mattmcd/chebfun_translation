"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_addBreaksAtRoots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_addBreaksAtRoots(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun((lambda x: ml.ml_sub(ml.sin(x), 0.5)), pref)
    g = ml.ml_dispatch('addBreaksAtRoots', f)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_get(ml.ml_getfield(g, 'pointValues', False), 2), 0), 1)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.ml_sub(ml.sin(x), 0.5))), pref)
    g = ml.ml_dispatch('addBreaksAtRoots', f)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(g, 'pointValues', False), 2, 1), 0)) and ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(g, 'pointValues', False), 3, 2), 0))), 2)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    domCheck = ml.ml_horzcat(ml.ml_add(ml.ml_get(dom, 1), 0.1), ml.ml_sub(ml.ml_get(dom, 2), 0.1))
    pow1 = ml.ml_neg(0.5)
    pow2 = ml.ml_neg(1.2)
    op = (lambda dom=dom, pow1=pow1, pow2=pow2: (lambda x: ml.ml_times(ml.ml_times(ml.cos(ml.ml_mtimes(40, x)), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 1)), pow1)), ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), pow2))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(pow1, pow2), 'splitting', 'off')
    g = ml.ml_dispatch('addBreaksAtRoots', f)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    vals_g = ml.feval(g, x)
    vals_check = ml.feval(op, x)
    err = ml.ml_sub(vals_g, vals_check)
    r_exact = ml.ml_transpose(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_add(ml.ml_colon(ml.ml_neg(25), 88), ml.ml_mrdivide(1, 2)), ml.pi), 40))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e4, ml.eps), ml.norm(vals_check, ml.inf)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_vertcat(ml.ml_get(dom, 1), r_exact, ml.ml_get(dom, 2)), ml.ml_transpose(ml.ml_getfield(g, 'domain'))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e4, ml.eps), ml.norm(r_exact, ml.inf))))), 3)
    dom = ml.ml_horzcat(ml.ml_neg(ml.Inf), ml.Inf)
    domCheck = ml.ml_horzcat(ml.ml_neg(1e2), 1e2)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_rdivide(ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2)))), x))
    f = chebfun(op, dom)
    g = ml.ml_dispatch('addBreaksAtRoots', f)
    rExact = 0
    vals_g = ml.feval(g, x)
    vals_check = ml.feval(op, x)
    err = ml.ml_sub(vals_g, vals_check)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', f)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(rExact, ml.ml_transpose(ml.ml_get(ml.ml_getfield(g, 'domain', False), ml.ml_colon(2, ml.ml_sub(ml.ml_end(ml.ml_getfield(g, 'domain', False), 0, 1), 1))))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', f))))), 4)
    op = (lambda x: ml.ml_sub(ml.ml_times(ml.ml_power(x, 2), ml.ml_sub(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2))))), 2))
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(2, 2))
    g = ml.ml_dispatch('addBreaksAtRoots', f)
    rExact = ml.ml_vertcat(ml.ml_neg(1.4962104914103104707), 1.4962104914103104707)
    vals_g = ml.feval(g, x)
    vals_check = ml.feval(op, x)
    err = ml.ml_sub(vals_g, vals_check)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e7, ml.eps), ml.ml_dispatch('vscale', f)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(rExact, ml.ml_transpose(ml.ml_get(ml.ml_getfield(g, 'domain', False), ml.ml_colon(2, ml.ml_sub(ml.ml_end(ml.ml_getfield(g, 'domain', False), 0, 1), 1))))), ml.inf), ml.ml_mtimes(ml.ml_mtimes(1e5, ml.eps), ml.ml_dispatch('vscale', f))))), 5)
    dom = ml.ml_horzcat(0, ml.Inf)
    domCheck = ml.ml_horzcat(0, 100)
    x = ml.ml_add(ml.ml_mtimes(ml.diff(domCheck), ml.rand(100, 1)), ml.ml_get(domCheck, 1))
    op = (lambda x: ml.ml_add(0.15, ml.ml_rdivide(ml.sin(ml.ml_mtimes(10, x)), ml.exp(x))))
    f = chebfun(op, dom)
    g = ml.ml_dispatch('addBreaksAtRoots', f)
    rExact = ml.ml_vertcat(0.33529141416564289113, 0.60061694515161002799, 0.98375750309184861332, 1.2042605667187311146, 1.6619482204330474390, 1.7760894757659030239)
    vals_g = ml.feval(g, x)
    vals_check = ml.feval(op, x)
    err1 = ml.norm(ml.ml_sub(vals_g, vals_check), ml.inf)
    tol1 = ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', f))
    err2 = ml.norm(ml.ml_sub(rExact, ml.ml_transpose(ml.ml_get(ml.ml_getfield(g, 'domain', False), ml.ml_colon(2, ml.ml_sub(ml.ml_end(ml.ml_getfield(g, 'domain', False), 0, 1), 1))))), ml.inf)
    tol2 = ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', f))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(err1, tol1)) and ml.ml_bool(ml.ml_lt(err2, tol2))), 6)
    return pass_
