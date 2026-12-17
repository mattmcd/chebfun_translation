"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_eigs_orrsom.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc1 = LazySymbol('chebfun_target.translated.chebcolloc1._class', 'chebcolloc1')
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_eigs_orrsom(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    A = ml.ml_empty()
    e = ml.ml_empty()
    pass_ = ml.true
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    pref = ml.ml_setfield(pref, 'bvpTol', 1e-9)
    Re = 5772.22
    alph = 1
    A = chebop((lambda Re=Re, alph=alph: (lambda x, u: ml.ml_sub(ml.ml_sub(ml.ml_mrdivide(ml.ml_add(ml.ml_sub(ml.diff(u, 4), ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_mpower(alph, 2)), ml.diff(u, 2))), ml.ml_mtimes(ml.ml_mpower(alph, 4), u)), Re), ml.ml_mtimes(ml.ml_mtimes(2j, alph), u)), ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(1j, alph), ml.ml_sub(1, ml.ml_power(x, 2))), ml.ml_sub(ml.diff(u, 2), ml.ml_mtimes(ml.ml_mpower(alph, 2), u))))))(), ml.ml_horzcat(ml.ml_neg(1), 1))
    B = chebop((lambda x, u: ml.ml_sub(ml.diff(u, 2), u)), ml.ml_horzcat(ml.ml_neg(1), 1))
    A = ml.ml_setfield(A, 'lbc', (lambda u: ml.ml_vertcat(u, ml.diff(u))))
    A = ml.ml_setfield(A, 'rbc', (lambda u: ml.ml_vertcat(u, ml.diff(u))))
    discType = ml.ml_cell((chebcolloc2, ultraS, chebcolloc1))
    tol = 5e-6
    for disc in ml.ml_iter(ml.ml_colon(1, 3)):
        pref = ml.ml_setfield(pref, 'discretization', ml.ml_cell_get(discType, disc))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.eigs, A, B, 20, 'LR', pref)
        V = _out_0
        D = _out_1
        e = ml.diag(D)
        e = ml.ml_set(e, ml.ml_empty(), ml.ml_gt(ml.abs(e), 1e5))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.real(e))
        ignored = _out_0
        idx = _out_1
        e_crit = ml.ml_get(e, idx)
        e_crit_v4 = ml.ml_sub(ml.ml_neg(0.000078029804093), 0.261565915010080j)
        err = ml.abs(ml.ml_sub(e_crit, e_crit_v4))
        pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), disc)
        pass_ = ml.ml_set(pass_, ml.ml_eq(ml.numel(e), 20), ml.ml_add(disc, 3))
    return pass_
