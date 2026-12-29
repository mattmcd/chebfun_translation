"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    out = ml.ml_empty()
    f = ml.ml_cell_get(varargin, 1)
    if ml.ml_bool(ml.isempty(f)):
        out = ml.ml_empty()
        return out
    isPolar = (ml.ml_bool(ml.any(ml.find(ml.strcmp(varargin, 'polar')))) or ml.ml_bool(ml.any(ml.find(ml.strcmp(varargin, 'spherical')))))
    if ml.ml_bool(ml.ml_not(isPolar)):
        X = ml.ml_cell_get(varargin, 2)
        Y = ml.ml_cell_get(varargin, 3)
        Z = ml.ml_cell_get(varargin, 4)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.cart2sph, X, Y, Z)
        Lam = _out_0
        Th = _out_1
        R = _out_2
        Th = ml.ml_sub(ml.ml_mrdivide(ml.pi, 2), Th)
        if ml.ml_bool(ml.any(ml.ml_gt(R, ml.ml_add(1, 1e-8)))):
            ml.error('CHEBFUN:BALLFUN:FEVAL:pointsNotOnDisk', ml.ml_horzcat('The specified points to evaluate the function do not ', 'lie sufficiently close to the unit ball.'))
        out = ml.feval(f, R, Lam, Th, 'spherical')
    else:
        R = ml.ml_cell_get(varargin, 2)
        Lam = ml.ml_cell_get(varargin, 3)
        Th = ml.ml_cell_get(varargin, 4)
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(R)) and ml.ml_bool(ml.isnumeric(Lam)))) and ml.ml_bool(ml.isnumeric(Th)))):
            if ml.ml_bool((ml.ml_bool(ml.isequal(ml.size(R), ml.size(Lam))) and ml.ml_bool(ml.isequal(ml.size(R), ml.size(Th))))):
                if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isscalar(R)) and ml.ml_bool(ml.isscalar(Lam)))) and ml.ml_bool(ml.isscalar(Th)))):
                    out = ml.ml_dispatch('fevalm', f, R, Lam, Th)
                else:
                    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, R)
                    m = _out_0
                    n = _out_1
                    p = _out_2
                    R_ndgrid = ml.reshape(ml.repmat(ml.ml_get(R, ml.ML_COLON, 1, 1), ml.ml_mtimes(n, p), 1), m, n, p)
                    Lam_ndgrid = ml.repmat(ml.kron(ml.reshape(ml.ml_get(Lam, 1, ml.ML_COLON, 1), n, 1), ml.ones(m, 1)), p, 1)
                    Th_ndgrid = ml.kron(ml.reshape(ml.ml_get(Th, 1, 1, ml.ML_COLON), p, 1), ml.ones(ml.ml_mtimes(m, n), 1))
                    ndgrid_test1 = (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(R, ml.ML_COLON), ml.ml_get(R_ndgrid, ml.ML_COLON)), ml.inf), 0)) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(Lam, ml.ML_COLON), ml.ml_get(Lam_ndgrid, ml.ML_COLON)), ml.inf), 0)))) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(Th, ml.ML_COLON), ml.ml_get(Th_ndgrid, ml.ML_COLON)), ml.inf), 0)))
                    R_ndgrid = ml.reshape(ml.repmat(ml.ml_get(R, ml.ML_COLON, 1, 1), ml.ml_mtimes(n, p), 1), m, n, p)
                    Lam_ndgrid = ml.kron(ml.reshape(ml.ml_get(Lam, 1, 1, ml.ML_COLON), p, 1), ml.ones(ml.ml_mtimes(m, n), 1))
                    Th_ndgrid = ml.repmat(ml.kron(ml.reshape(ml.ml_get(Th, 1, ml.ML_COLON, 1), n, 1), ml.ones(m, 1)), p, 1)
                    ndgrid_test2 = (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(R, ml.ML_COLON), ml.ml_get(R_ndgrid, ml.ML_COLON)), ml.inf), 0)) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(Lam, ml.ML_COLON), ml.ml_get(Lam_ndgrid, ml.ML_COLON)), ml.inf), 0)))) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(Th, ml.ML_COLON), ml.ml_get(Th_ndgrid, ml.ML_COLON)), ml.inf), 0)))
                    R_ndgrid = ml.repmat(ml.kron(ml.reshape(ml.ml_get(R, 1, ml.ML_COLON, 1), n, 1), ml.ones(m, 1)), p, 1)
                    Lam_ndgrid = ml.kron(ml.reshape(ml.ml_get(Lam, 1, 1, ml.ML_COLON), p, 1), ml.ones(ml.ml_mtimes(m, n), 1))
                    Th_ndgrid = ml.reshape(ml.repmat(ml.ml_get(Th, ml.ML_COLON, 1, 1), ml.ml_mtimes(n, p), 1), m, n, p)
                    ndgrid_test3 = (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(R, ml.ML_COLON), ml.ml_get(R_ndgrid, ml.ML_COLON)), ml.inf), 0)) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(Lam, ml.ML_COLON), ml.ml_get(Lam_ndgrid, ml.ML_COLON)), ml.inf), 0)))) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(Th, ml.ML_COLON), ml.ml_get(Th_ndgrid, ml.ML_COLON)), ml.inf), 0)))
                    R_ndgrid = ml.repmat(ml.kron(ml.reshape(ml.ml_get(R, 1, ml.ML_COLON, 1), n, 1), ml.ones(m, 1)), p, 1)
                    Th_ndgrid = ml.kron(ml.reshape(ml.ml_get(Th, 1, 1, ml.ML_COLON), p, 1), ml.ones(ml.ml_mtimes(m, n), 1))
                    Lam_ndgrid = ml.reshape(ml.repmat(ml.ml_get(Lam, ml.ML_COLON, 1, 1), ml.ml_mtimes(n, p), 1), m, n, p)
                    ndgrid_test4 = (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(R, ml.ML_COLON), ml.ml_get(R_ndgrid, ml.ML_COLON)), ml.inf), 0)) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(Lam, ml.ML_COLON), ml.ml_get(Lam_ndgrid, ml.ML_COLON)), ml.inf), 0)))) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(Th, ml.ML_COLON), ml.ml_get(Th_ndgrid, ml.ML_COLON)), ml.inf), 0)))
                    R_ndgrid = ml.kron(ml.reshape(ml.ml_get(R, 1, 1, ml.ML_COLON), p, 1), ml.ones(ml.ml_mtimes(m, n), 1))
                    Th_ndgrid = ml.repmat(ml.kron(ml.reshape(ml.ml_get(Th, 1, ml.ML_COLON, 1), n, 1), ml.ones(m, 1)), p, 1)
                    Lam_ndgrid = ml.reshape(ml.repmat(ml.ml_get(Lam, ml.ML_COLON, 1, 1), ml.ml_mtimes(n, p), 1), m, n, p)
                    ndgrid_test5 = (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(R, ml.ML_COLON), ml.ml_get(R_ndgrid, ml.ML_COLON)), ml.inf), 0)) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(Lam, ml.ML_COLON), ml.ml_get(Lam_ndgrid, ml.ML_COLON)), ml.inf), 0)))) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(Th, ml.ML_COLON), ml.ml_get(Th_ndgrid, ml.ML_COLON)), ml.inf), 0)))
                    R_ndgrid = ml.kron(ml.reshape(ml.ml_get(R, 1, 1, ml.ML_COLON), p, 1), ml.ones(ml.ml_mtimes(m, n), 1))
                    Lam_ndgrid = ml.repmat(ml.kron(ml.reshape(ml.ml_get(Lam, 1, ml.ML_COLON, 1), n, 1), ml.ones(m, 1)), p, 1)
                    Th_ndgrid = ml.reshape(ml.repmat(ml.ml_get(Th, ml.ML_COLON, 1, 1), ml.ml_mtimes(n, p), 1), m, n, p)
                    ndgrid_test6 = (ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(R, ml.ML_COLON), ml.ml_get(R_ndgrid, ml.ML_COLON)), ml.inf), 0)) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(Lam, ml.ML_COLON), ml.ml_get(Lam_ndgrid, ml.ML_COLON)), ml.inf), 0)))) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(Th, ml.ML_COLON), ml.ml_get(Th_ndgrid, ml.ML_COLON)), ml.inf), 0)))
                    if ml.ml_bool(ndgrid_test1):
                        out = ml.ml_dispatch('fevalm', f, ml.ml_get(R, ml.ML_COLON, 1, 1), ml.reshape(ml.ml_get(Lam, 1, ml.ML_COLON, 1), n, 1), ml.reshape(ml.ml_get(Th, 1, 1, ml.ML_COLON), p, 1))
                    elif ml.ml_bool(ndgrid_test2):
                        out = ml.ml_dispatch('fevalm', f, ml.ml_get(R, ml.ML_COLON, 1, 1), ml.reshape(ml.ml_get(Lam, 1, 1, ml.ML_COLON), p, 1), ml.reshape(ml.ml_get(Th, 1, ml.ML_COLON, 1), n, 1))
                        out = ml.permute(out, ml.ml_horzcat(1, 3, 2))
                    elif ml.ml_bool(ndgrid_test3):
                        out = ml.ml_dispatch('fevalm', f, ml.reshape(ml.ml_get(R, 1, ml.ML_COLON, 1), n, 1), ml.reshape(ml.ml_get(Lam, 1, 1, ml.ML_COLON), p, 1), ml.ml_get(Th, ml.ML_COLON, 1, 1))
                        out = ml.permute(out, ml.ml_horzcat(3, 1, 2))
                    elif ml.ml_bool(ndgrid_test4):
                        out = ml.ml_dispatch('fevalm', f, ml.reshape(ml.ml_get(R, 1, ml.ML_COLON, 1), n, 1), ml.ml_get(Lam, ml.ML_COLON, 1, 1), ml.reshape(ml.ml_get(Th, 1, 1, ml.ML_COLON), p, 1))
                        out = ml.permute(out, ml.ml_horzcat(2, 1, 3))
                    elif ml.ml_bool(ndgrid_test5):
                        out = ml.ml_dispatch('fevalm', f, ml.reshape(ml.ml_get(R, 1, 1, ml.ML_COLON), p, 1), ml.ml_get(Lam, ml.ML_COLON, 1, 1), ml.reshape(ml.ml_get(Th, 1, ml.ML_COLON, 1), n, 1))
                        out = ml.permute(out, ml.ml_horzcat(2, 3, 1))
                    elif ml.ml_bool(ndgrid_test6):
                        out = ml.ml_dispatch('fevalm', f, ml.reshape(ml.ml_get(R, 1, 1, ml.ML_COLON), p, 1), ml.reshape(ml.ml_get(Lam, 1, ml.ML_COLON, 1), n, 1), ml.ml_get(Th, ml.ML_COLON, 1, 1))
                        out = ml.permute(out, ml.ml_horzcat(3, 2, 1))
                    else:
                        out = ml.zeros(m, n, p)
                        for i1 in ml.ml_iter(ml.ml_colon(1, m)):
                            for j1 in ml.ml_iter(ml.ml_colon(1, n)):
                                for k1 in ml.ml_iter(ml.ml_colon(1, p)):
                                    out = ml.ml_set_cow(out, ml.feval(f, ml.ml_get(R, i1, j1, k1), ml.ml_get(Lam, i1, j1, k1), ml.ml_get(Th, i1, j1, k1), 'spherical'), i1, j1, k1)
            else:
                ml.error('CHEBFUN:BALLFUN:feval:inputdim', 'Evaluation points should all be the same dimension')
        else:
            ml.error('CHEBFUN:BALLFUN:feval:inputs', 'Unrecognized arguments for evaluation.')
    if ml.ml_bool(ml.ml_getfield(f, 'isReal')):
        out = ml.real(out)
    return out
