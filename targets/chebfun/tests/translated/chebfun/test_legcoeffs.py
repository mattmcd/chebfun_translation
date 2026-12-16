"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_legcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
legpoly = LazySymbol('chebfun_target.translated.legpoly', 'legpoly')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_legcoeffs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    Q = legpoly(ml.ml_colon(0, 4))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('legcoeffs', Q), ml.eye(5)), 'fro'), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', Q)), ml.eps)), 1)
    Q = legpoly(ml.ml_colon(0, 9))
    v = ml.ml_transpose(ml.ml_colon(1, 10, 1))
    Qv = ml.ml_mtimes(Q, v)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('legcoeffs', Qv), v), ml.Inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', Qv)), ml.eps)), 2)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(ml.ml_sub(x, 0.3)), ml.cos(ml.ml_sub(x, 0.3)))))
    c = ml.ml_dispatch('legcoeffs', f, 5)
    c_exact = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(0.2486716793299505096289379), 0.8038879363274420091869815), ml.ml_horzcat(0.8631522851187122776801783, 0.2670042907205986623437124), ml.ml_horzcat(0.0916630569532407635738723, ml.ml_neg(0.2963217439563513424659842)), ml.ml_horzcat(ml.ml_neg(0.0602302090841307493414730), ml.ml_neg(0.0186313869912884662151106)), ml.ml_horzcat(ml.ml_neg(0.0026889804057628215030252), 0.0086927426357443276344859))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(c, ml.ML_COLON), ml.ml_get(c_exact, ml.ML_COLON)), ml.Inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 3)
    f = chebfun((lambda x: ml.abs(ml.ml_sub(x, 0.3))), ml.ml_horzcat(ml.ml_neg(1), 0.3, 1))
    c = ml.ml_dispatch('legcoeffs', f, 5)
    c_exact = ml.ml_vertcat(0.5450000000, ml.ml_neg(0.4365000000), 0.5175625000, 0.2173762500, ml.ml_neg(0.0574494375))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c, c_exact), ml.Inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 4)
    f = chebfun((lambda x: ml.ml_horzcat(ml.ml_power(ml.abs(ml.ml_sub(x, 0.3)), 3), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0.3, 0.5, 1))
    c = ml.ml_dispatch('legcoeffs', f, 5)
    c_exact = ml.ml_vertcat(ml.ml_horzcat(0.38702500000000000000000, 1.175201193643801456882382), ml.ml_horzcat(ml.ml_neg(0.71513550000000000000000), 1.103638323514326964786571), ml.ml_horzcat(0.78877862500000000000000, 0.357814350647372460479053), ml.ml_horzcat(ml.ml_neg(0.24012341250000000000000), 0.070455633668489027815297), ml.ml_horzcat(0.09643353890625000000000, 0.009965128148869178524617))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(c, ml.ML_COLON), ml.ml_get(c_exact, ml.ML_COLON)), ml.Inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 5)
    c = ml.ml_dispatch('legcoeffs', ml.ml_transpose(f), 5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(c, ml.ML_COLON), ml.ml_get(c_exact, ml.ML_COLON)), ml.Inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 6)
    return pass_
