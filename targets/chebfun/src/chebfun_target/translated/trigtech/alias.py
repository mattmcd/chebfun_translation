"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/alias.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def alias(coeffs: Any = _UNSET, m: Any = _UNSET) -> Any:
    if coeffs is not _UNSET:
        coeffs = ml.ml_copy(coeffs)
    aliasedCoeffs = ml.ml_empty()
    e = ml.ml_empty()
    n = ml.size(coeffs, 1)
    if ml.ml_bool(ml.ml_gt(m, n)):
        k = ml.ceil(ml.ml_mrdivide(ml.ml_sub(m, n), 2))
        z = ml.zeros(k, ml.size(coeffs, 2))
        if ml.ml_bool(ml.ml_not(ml.mod(n, 2))):
            coeffs = ml.ml_vertcat(ml.ml_mrdivide(ml.ml_get(coeffs, 1, ml.ML_COLON), 2), ml.ml_get(coeffs, ml.ml_colon(2, n), ml.ML_COLON), ml.ml_mrdivide(ml.ml_get(coeffs, 1, ml.ML_COLON), 2))
            coeffs = ml.ml_vertcat(z, coeffs, ml.ml_get(z, ml.ml_colon(1, ml.ml_sub(ml.ml_end(z, 0, 2), 1)), ml.ML_COLON))
            if ml.ml_bool(ml.mod(m, 2)):
                coeffs = ml.ml_get(coeffs, ml.ml_colon(2, ml.ml_end(coeffs, 0, 2)), ml.ML_COLON)
        else:
            coeffs = ml.ml_vertcat(z, coeffs, z)
            if ml.ml_bool(ml.ml_not(ml.mod(m, 2))):
                coeffs = ml.ml_get(coeffs, ml.ml_colon(1, ml.ml_sub(ml.ml_end(coeffs, 0, 2), 1)), ml.ML_COLON)
        return coeffs
    if ml.ml_bool(ml.ml_not(ml.mod(n, 2))):
        coeffs = ml.ml_set_cow(coeffs, ml.ml_mtimes(0.5, ml.ml_get(coeffs, 1, ml.ML_COLON)), 1, ml.ML_COLON)
        coeffs = ml.ml_vertcat(coeffs, ml.ml_get(coeffs, 1, ml.ML_COLON))
        n = ml.ml_add(n, 1)
    if ml.ml_bool(ml.mod(m, 2)):
        if ml.ml_bool(ml.ml_eq(m, 1)):
            constCoeffs = ml.ml_get(coeffs, ml.ml_add(ml.ml_mrdivide(ml.ml_sub(n, 1), 2), 1), ml.ML_COLON)
            posCoeffs = ml.ml_get(coeffs, ml.ml_colon(ml.ml_mrdivide(ml.ml_sub(n, 1), 2), 1, ml.ml_neg(1)), ml.ML_COLON)
            negCoeffs = ml.ml_get(coeffs, ml.ml_colon(ml.ml_add(ml.ml_mrdivide(ml.ml_sub(n, 1), 2), 2), n), ml.ML_COLON)
            e = ml.ones(1, ml.ceil(ml.ml_mrdivide(ml.ml_sub(n, 1), 2)))
            e = ml.ml_set_cow(e, ml.ml_neg(1), ml.ml_colon(1, ml.ml_end(e, 0, 1), 2))
            coeffs = ml.ml_add(constCoeffs, ml.ml_add(ml.ml_mtimes(e, posCoeffs), ml.ml_mtimes(e, negCoeffs)))
        else:
            m2 = ml.ml_mrdivide(ml.ml_sub(m, 1), 2)
            n2 = ml.ml_mrdivide(ml.ml_sub(n, 1), 2)
            aliasedCoeffs = ml.ml_get(coeffs, ml.ml_colon(ml.ml_add(ml.ml_sub(n2, m2), 1), ml.ml_add(ml.ml_add(n2, m2), 1)), ml.ML_COLON)
            for j in ml.ml_iter(ml.ml_colon(ml.ml_neg(n2), ml.ml_sub(ml.ml_neg(m2), 1))):
                k = ml.ml_add(ml.mod(ml.ml_add(ml.ml_add(j, m2), 1), ml.ml_neg(m)), m2)
                coeffIndexK = ml.ml_add(ml.ml_add(k, m2), 1)
                coeffIndexJ = ml.ml_add(ml.ml_add(j, n2), 1)
                sgn = ml.ml_mpower(ml.ml_neg(1), ml.mod(ml.ml_add(j, k), 2))
                aliasedCoeffs = ml.ml_set_cow(aliasedCoeffs, ml.ml_add(ml.ml_get(aliasedCoeffs, coeffIndexK, ml.ML_COLON), ml.ml_mtimes(sgn, ml.ml_get(coeffs, coeffIndexJ, ml.ML_COLON))), coeffIndexK, ml.ML_COLON)
                coeffIndexK = ml.ml_add(ml.ml_add(ml.ml_neg(k), m2), 1)
                coeffIndexJ = ml.ml_add(ml.ml_add(ml.ml_neg(j), n2), 1)
                aliasedCoeffs = ml.ml_set_cow(aliasedCoeffs, ml.ml_add(ml.ml_get(aliasedCoeffs, coeffIndexK, ml.ML_COLON), ml.ml_mtimes(sgn, ml.ml_get(coeffs, coeffIndexJ, ml.ML_COLON))), coeffIndexK, ml.ML_COLON)
            coeffs = aliasedCoeffs
    else:
        m2 = ml.ml_mrdivide(m, 2)
        n2 = ml.ml_mrdivide(ml.ml_sub(n, 1), 2)
        aliasedCoeffs = ml.ml_get(coeffs, ml.ml_colon(ml.ml_sub(ml.ml_add(n2, 1), m2), ml.ml_add(n2, m2)), ml.ML_COLON)
        aliasedCoeffs = ml.ml_vertcat(aliasedCoeffs, ml.ml_neg(ml.ml_get(aliasedCoeffs, 1, ml.ML_COLON)))
        for j in ml.ml_iter(ml.ml_colon(ml.ml_neg(n2), ml.ml_neg(m2))):
            k = ml.ml_add(ml.mod(ml.ml_add(j, m2), ml.ml_neg(m)), m2)
            coeffIndexK = ml.ml_add(ml.ml_add(k, m2), 1)
            coeffIndexJ = ml.ml_add(ml.ml_add(j, n2), 1)
            aliasedCoeffs = ml.ml_set_cow(aliasedCoeffs, ml.ml_add(ml.ml_get(aliasedCoeffs, coeffIndexK, ml.ML_COLON), ml.ml_get(coeffs, coeffIndexJ, ml.ML_COLON)), coeffIndexK, ml.ML_COLON)
            coeffIndexK = ml.ml_add(ml.ml_add(ml.ml_neg(k), m2), 1)
            coeffIndexJ = ml.ml_add(ml.ml_add(ml.ml_neg(j), n2), 1)
            aliasedCoeffs = ml.ml_set_cow(aliasedCoeffs, ml.ml_add(ml.ml_get(aliasedCoeffs, coeffIndexK, ml.ML_COLON), ml.ml_get(coeffs, coeffIndexJ, ml.ML_COLON)), coeffIndexK, ml.ML_COLON)
        aliasedCoeffs = ml.ml_set_cow(aliasedCoeffs, ml.ml_add(ml.ml_get(aliasedCoeffs, 1, ml.ML_COLON), ml.ml_get(aliasedCoeffs, ml.ml_end(aliasedCoeffs, 0, 2), ml.ML_COLON)), 1, ml.ML_COLON)
        aliasedCoeffs = ml.ml_set_cow(aliasedCoeffs, ml.ml_empty(), ml.ml_end(aliasedCoeffs, 0, 2), ml.ML_COLON)
        coeffs = aliasedCoeffs
    return coeffs
