"""Synthetic regression tests for runtime & compiler fixes from *Exploring ODEs* chapters."""

from __future__ import annotations

import math
import time
from typing import Any

import numpy as np

import matlab_runtime_numpy as ml
from chebfun_target.prefs import chebfunpref, cheboppref

from .runner import AppendixBExample, run_single_python


def _run_v5(ex_id: str, code: str, timeout_sec: int = 15) -> list[float]:
    res = run_single_python(
        AppendixBExample(ex_id=ex_id, title=ex_id, category="regression", matlab_code=code),
        timeout_sec=timeout_sec,
    )
    assert res.python_status == "pass", f"{ex_id} failed: {res.python_status} — {res.python_error}"
    return res.python_values


def test_chebop_vectorize_op_without_dots() -> None:
    """Verify chebop.vectorizeOp rewrites scalar *, ^, / inside anonymous L.op closures."""
    vals = _run_v5(
        "reg_vectorize_op",
        """
        a = 0.5;
        L = chebop(0, 4);
        L.op = @(t, y) diff(y) - a*sin(t^2)*y;
        L.lbc = 1;
        y = L\\0;
        out = [y(0), y(2), y(4)];
        """,
    )
    assert math.isclose(vals[0], 1.0, rel_tol=1e-10, abs_tol=1e-10)
    assert all(math.isfinite(v) and v > 0.0 for v in vals)


def test_piecewise_pulse_and_step_ivp_solves() -> None:
    """Verify piecewise round/abs/lt and relational step-function IVP solves via ode113/deval."""
    t0 = time.perf_counter()
    vals_pulse = _run_v5(
        "reg_piecewise_pulse",
        """
        L = chebop(0, 8);
        L.op = @(t, y) diff(y) - cos(t) + 10*(y - sin(t));
        L.lbc = 0;
        t = chebfun('t', [0, 8]);
        g = 10*(abs((t + 1)/2 - round((t + 1)/2)) < 0.05);
        y = L\\g;
        out = [y(0), y(1), y(4), y(8)];
        """,
    )
    assert time.perf_counter() - t0 < 10.0
    assert math.isclose(vals_pulse[0], 0.0, abs_tol=1e-8)
    assert all(math.isfinite(v) for v in vals_pulse)

    vals_step = _run_v5(
        "reg_piecewise_step_decay",
        """
        k = log(2) / 6;
        L = chebop(@(t, c) diff(c) + k*c, [-2, 12]);
        t = chebfun('t', [-2, 12]);
        pulse = @(t0) 16*(t > t0)*(t < t0 + 0.5);
        rhs = pulse(0) + pulse(4);
        L.lbc = 0;
        c = L\\rhs;
        out = [c(-1), c(0.5), c(4.5), c(10)];
        """,
    )
    assert math.isclose(vals_step[0], 0.0, abs_tol=1e-10)
    k_val = math.log(2.0) / 6.0
    expected_05 = 16.0 * (1.0 - math.exp(-0.5 * k_val)) / k_val
    assert math.isclose(vals_step[1], expected_05, rel_tol=1e-6)
    assert vals_step[2] > vals_step[1]


def test_blowup_maxnorm_event_and_join() -> None:
    """Verify ode113 Events (N.maxnorm) and chebfun join cell-array concatenation."""
    vals = _run_v5(
        "reg_maxnorm_blowup",
        """
        N = chebop(0, 1);
        N.op = @(t, y) diff(y) - y^2;
        N.lbc = 1;
        N.maxnorm = 50;
        y = N\\0;
        out = [y(0), y(0.5), y(0.9)];
        """,
    )
    assert math.isclose(vals[0], 1.0, rel_tol=1e-8)
    assert math.isclose(vals[1], 2.0, rel_tol=1e-6)
    assert math.isclose(vals[2], 10.0, rel_tol=1e-5)


def test_long_domain_oscillatory_ivp_fast_feval() -> None:
    """Verify fast scalar chebfun feval and bytecode inline keep long-horizon IVPs fast."""
    t0 = time.perf_counter()
    vals = _run_v5(
        "reg_long_horizon_ivp",
        """
        L = chebop(0, 100);
        L.lbc = [0; 0];
        L.op = @(t, y) diff(y, 2) + y;
        t = chebfun('t', [0, 100]);
        f = sin(0.7*t);
        y = L\\f;
        out = [y(0), y(50), y(100)];
        """,
    )
    assert time.perf_counter() - t0 < 5.0
    w = 0.7
    for t_pt, got in zip((0.0, 50.0, 100.0), vals, strict=True):
        exact = (math.sin(w * t_pt) - w * math.sin(t_pt)) / (1.0 - w * w)
        assert math.isclose(got, exact, rel_tol=1e-5, abs_tol=1e-6)


def test_arrayfun_preserves_struct_elements() -> None:
    """Verify ml.arrayfun passes MatlabStruct elements unwrapped rather than 1x1 ndarrays."""
    chebfunpref.setDefaults("factory")
    cheboppref.setDefaults("factory")
    s1 = ml.MatlabStruct(x=np.array([[1.0, 2.0]]))
    s2 = ml.MatlabStruct(x=np.array([[3.0, 4.0]]))
    arr = np.empty((1, 2), dtype=object)
    arr[0, 0] = s1
    arr[0, 1] = s2
    res: Any = ml.arrayfun(lambda s: float(s.x[0, 0]), arr, "UniformOutput", ml.false)
    assert res == [[1.0, 3.0]]


def test_chebop_adjoint_lagrange_identity() -> None:
    """Verify L' (chebop/adjoint -> linopAdjoint eval rebinding) satisfies Lagrange's identity."""
    vals = _run_v5(
        "reg_chebop_adjoint",
        """
        L = chebop(-1, 1);
        L.op = @(x, y) diff(y, 2) + diff(y) + y;
        x = chebfun('x');
        v = exp(x);
        y = sin(2*x);
        lhs = v'*(L*y) - y'*(L'*v);
        Jfun = @(vb, u) vb.*diff(u) - u.*diff(vb) + vb.*u;
        rhs = feval(Jfun(conj(v), y), 1) - feval(Jfun(conj(v), y), -1);
        out = [real(lhs), real(rhs)];
        """,
    )
    assert math.isclose(vals[0], vals[1], rel_tol=1e-7, abs_tol=1e-7)


def test_maxnorm_at_initial_value_and_multicolumn_join() -> None:
    """Verify Events ignores exact t == t0 hits and 2D cell expansion works in chebfun.join."""
    vals = _run_v5(
        "reg_maxnorm_t0_and_2col",
        """
        N = chebop(0, 2);
        N.maxnorm = 4;
        N.op = @(t, y) diff(y) - y*abs(y) + t*y;
        N.lbc = -4;
        y = N\\0;
        L = chebop(0, 100);
        L.lbc = [0.02; 0];
        L.maxnorm = 0.9;
        L.op = @(t, u) diff(u, 2) - 2*(-2 + t/50)*u;
        u = L\\0;
        out = [y(0), u(0)];
        """,
    )
    assert math.isclose(vals[0], -4.0, rel_tol=1e-6)
    assert math.isclose(vals[1], 0.02, rel_tol=1e-6)


def test_quantumstates_headless_execution() -> None:
    """Verify translated @chebfun/quantumstates runs cleanly with headless ishold/drawnow/plot."""
    vals = _run_v5(
        "reg_quantumstates",
        """
        x = chebfun('x', [-3, 3]);
        V = x^2;
        [~, D] = quantumstates(V);
        out = diag(D);
        """,
    )
    assert len(vals) >= 4
    assert all(math.isfinite(v) and v > 0.0 for v in vals)

