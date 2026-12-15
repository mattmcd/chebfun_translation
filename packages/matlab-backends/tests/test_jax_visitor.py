"""Tests for IR-to-JAX lowering (JaxBackendVisitor) and differentiable spectral kernels."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import jax
import jax.numpy as jnp
import numpy as np

from chebfun_target import chebtech, chebtech2
from matlab_backends import jax_runtime as jl
from matlab_backends import translate_file_jax
from matlab_ir import MatlabSymbolTable


def _find_chebfun_root() -> Path:
    origin = Path(__file__).resolve()
    for candidate in (origin, *origin.parents):
        d = candidate / "vendor" / "chebfun"
        if d.is_dir():
            return d
    msg = f"Could not locate vendor/chebfun from {origin}"
    raise FileNotFoundError(msg)


def _exec_jax(code: str) -> dict[str, Any]:
    ns: dict[str, Any] = {}
    exec(compile(code, "<translated-jax>", "exec"), ns)
    return ns


def test_ir_to_jax_translated_clenshaw_is_differentiable() -> None:
    """Translate vendor/chebfun/@chebtech/clenshaw.m via IR -> JAX and verify jax.grad."""
    chebfun_root = _find_chebfun_root()
    table = MatlabSymbolTable.from_directories([chebfun_root])
    jax_code = translate_file_jax(chebfun_root / "@chebtech" / "clenshaw.m", symbol_table=table)
    ns = _exec_jax(jax_code)
    clenshaw_fn = ns["clenshaw"]

    # Polynomial p(x) = T_0(x) + 2*T_1(x) + 3*T_2(x) = 1 + 2x + 3(2x^2 - 1) = 6x^2 + 2x - 2
    # Exact derivative: p'(x) = 12x + 2
    coeffs = jnp.array([[1.0], [2.0], [3.0]], dtype=jnp.float64)
    x_pts = np.array([[-0.5], [0.0], [0.5]], dtype=np.float64)

    # Parity vs Phase 4 NumPy translated clenshaw
    py_out = chebtech.clenshaw(x_pts, np.asarray(coeffs))
    jax_out = clenshaw_fn(jnp.asarray(x_pts), coeffs)
    np.testing.assert_allclose(jax_out, py_out, rtol=1e-12, atol=1e-12)

    # Differentiate IR-translated Clenshaw w.r.t. x via jax.grad
    def eval_scalar(x_val: jax.Array) -> jax.Array:
        return jnp.asarray(clenshaw_fn(x_val.reshape((1, 1)), coeffs)[0, 0])

    grad_fn = jax.grad(eval_scalar)
    for x0 in (-0.5, 0.0, 0.5, 0.75):
        g = float(grad_fn(jnp.asarray(x0, dtype=jnp.float64)))
        expected = 12.0 * x0 + 2.0
        np.testing.assert_allclose(g, expected, rtol=1e-12, atol=1e-12)


def test_ir_to_jax_translated_quadwts_and_fixed_degree_kernels() -> None:
    chebfun_root = _find_chebfun_root()
    table = MatlabSymbolTable.from_directories([chebfun_root])
    quadwts_code = translate_file_jax(
        chebfun_root / "@chebtech2" / "quadwts.m", symbol_table=table
    )
    ns = _exec_jax(quadwts_code)

    w_jax = jnp.real(ns["quadwts"](17))
    w_np = chebtech2.quadwts(17)
    np.testing.assert_allclose(w_jax, w_np, rtol=1e-12, atol=1e-12)

    # Differentiate through vals2coeffs_jax -> clenshaw_jax + diffmat_jax under jax.jit
    n = 25
    x = jl.chebpts_jax(n, (-1.0, 1.0))
    d1 = jl.diffmat_jax(n, 1, (-1.0, 1.0))

    @jax.jit
    def deriv_at_origin(omega: jax.Array) -> jax.Array:
        vals = jnp.sin(omega * x)
        dvals = d1 @ vals
        coeffs = jl.vals2coeffs_jax(dvals)
        return jl.clenshaw_jax(jnp.array([[0.0]]), coeffs)[0, 0]

    # d/dx sin(omega * x) at x=0 is omega; d/d(omega) of that is 1.0
    np.testing.assert_allclose(deriv_at_origin(jnp.array(2.5)), 2.5, rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(
        jax.grad(deriv_at_origin)(jnp.array(2.5)), 1.0, rtol=1e-11, atol=1e-11
    )
