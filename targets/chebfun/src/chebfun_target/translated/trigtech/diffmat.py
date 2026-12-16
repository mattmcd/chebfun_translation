"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/diffmat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
_root_diffmat = LazySymbol('chebfun_target.translated.diffmat', 'diffmat')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diffmat(n: Any = _UNSET, p: Any = _UNSET) -> Any:
    D = ml.ml_empty()
    h = ml.ml_mrdivide(ml.ml_mtimes(2, ml.pi), n)
    sgn = ml.ml_power(ml.ml_neg(1), ml.ml_transpose(ml.ml_colon(1, ml.ml_sub(n, 1))))
    n1 = ml.floor(ml.ml_mrdivide(ml.ml_sub(n, 1), 2))
    n2 = ml.ceil(ml.ml_mrdivide(ml.ml_sub(n, 1), 2))
    v = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_ctranspose(ml.ml_colon(1, n2)), h), 2)
    if ml.ml_bool(ml.ml_eq(p, 0)):
        D = ml.eye(n)
    else:
        _switch_val = p
        if ml.ml_switch_match(_switch_val, 1):
            if ml.ml_bool(ml.rem(n, 2)):
                tmp = ml.csc(v)
                col = ml.ml_vertcat(0, ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 2), sgn), ml.ml_vertcat(tmp, ml.flipud(ml.ml_get(tmp, ml.ml_colon(1, n1))))))
            else:
                tmp = ml.cot(v)
                col = ml.ml_vertcat(0, ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, 2), sgn), ml.ml_vertcat(tmp, ml.ml_neg(ml.flipud(ml.ml_get(tmp, ml.ml_colon(1, n1)))))))
            row = ml.ml_neg(col)
        elif ml.ml_switch_match(_switch_val, 2):
            if ml.ml_bool(ml.rem(n, 2)):
                tmp = ml.ml_times(ml.csc(v), ml.cot(v))
                col = ml.ml_mtimes(ml.ml_mpower(ml.pi, 2), ml.ml_vertcat(ml.ml_add(ml.ml_mrdivide(ml.ml_neg(ml.ml_mpower(ml.pi, 2)), ml.ml_mtimes(3, ml.ml_mpower(h, 2))), ml.ml_mrdivide(1, 12)), ml.ml_times(ml.ml_mtimes(ml.ml_neg(0.5), sgn), ml.ml_vertcat(tmp, ml.ml_neg(ml.flipud(ml.ml_get(tmp, ml.ml_colon(1, n1))))))))
            else:
                tmp = ml.ml_power(ml.csc(v), 2)
                col = ml.ml_mtimes(ml.ml_mpower(ml.pi, 2), ml.ml_vertcat(ml.ml_sub(ml.ml_mrdivide(ml.ml_neg(ml.ml_mpower(ml.pi, 2)), ml.ml_mtimes(3, ml.ml_mpower(h, 2))), ml.ml_mrdivide(1, 6)), ml.ml_times(ml.ml_mtimes(ml.ml_neg(0.5), sgn), ml.ml_vertcat(tmp, ml.flipud(ml.ml_get(tmp, ml.ml_colon(1, n1)))))))
            row = col
        else:
            n3 = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(n), 2), ml.rem(ml.ml_add(p, 1), 2)), ml.ones(ml.rem(ml.ml_add(n, 1), 2)))
            waveNumber = ml.ml_mtimes(1j, ml.ml_horzcat(ml.ml_colon(0, n1), n3, ml.ml_colon(ml.ml_neg(n1), ml.ml_neg(1))))
            col = ml.ml_mtimes(ml.ml_mpower(ml.pi, p), ml.real(ml.ifft(ml.ml_times(ml.ml_power(waveNumber, p), ml.fft(ml.eye(1, n))))))
            if ml.ml_bool(ml.rem(p, 2)):
                col = ml.ml_ctranspose(ml.ml_horzcat(0, ml.ml_get(col, ml.ml_colon(2, n))))
                row = ml.ml_neg(col)
            else:
                row = col
        D = ml.toeplitz(col, row)
    return D
