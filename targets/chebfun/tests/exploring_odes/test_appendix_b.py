"""Pytest verification of Milestone 8 ODE/BVP/IVP/EVP/Singularity stack & Appendix B corpus."""

from __future__ import annotations

import numpy as np
import pytest

import chebfun_target as cb
import matlab_runtime_numpy as ml

from .corpus import APPENDIX_B_EXAMPLES
from .runner import run_single_python

# Representative subset spanning all 7 Appendix B categories for fast CI/pytest execution
_CURATED_IDS = (
    "ex001",  # Linear Helmholtz BVP
    "ex003",  # Steep boundary layer via @ultraS
    "ex021",  # Piecewise abs(x) forcing with splitting='on'
    "ex024",  # Green's function derivative jump at x=0
    "ex028",  # Dirac delta impulse via @deltafun
    "ex034",  # Periodic BVP via @trigspec
    "ex035",  # Mathieu periodic eigenvalues
    "ex041",  # Nonlinear Bratu BVP (damped Newton + @adchebfun)
    "ex045",  # Nonlinear Carrier BVP via @ultraS
    "ex066",  # Van der Pol nonlinear IVP (@treeVar + solve_ivp)
    "ex069",  # Lorenz chaotic 3-variable IVP system
    "ex075",  # Final-value problem via rbc
    "ex077",  # Sturm-Liouville eigenvalues
    "ex086",  # Coupled 2-variable linear BVP system
    "ex088",  # Coupled 2-variable nonlinear BVP system
    "ex091",  # Integral constraint sum(u) == 2
    "ex095",  # Fredholm integral equation
    "ex097",  # Heat semigroup expm(L, t, u0)
    "ex099",  # Fractional endpoint singularity (@singfun)
    "ex100",  # Unbounded domain [0, inf] (@unbndfun)
)

_CURATED_EXAMPLES = [ex for ex in APPENDIX_B_EXAMPLES if ex.ex_id in _CURATED_IDS]


def test_appendix_b_corpus_has_100_examples() -> None:
    assert len(APPENDIX_B_EXAMPLES) == 100
    assert len({ex.ex_id for ex in APPENDIX_B_EXAMPLES}) == 100


@pytest.mark.parametrize("example", _CURATED_EXAMPLES, ids=lambda e: f"{e.ex_id}_{e.title[:28]}")
def test_appendix_b_curated_pure_python(example: object) -> None:
    from .runner import AppendixBExample

    assert isinstance(example, AppendixBExample)
    res = run_single_python(example, timeout_sec=25)
    assert res.python_status == "pass", f"{example.ex_id} failed: {res.python_error}"
    assert len(res.python_values) > 0
    assert all(np.isfinite(res.python_values))


def test_pythonic_chebop_m8_nonlinear_eigs_ivp_and_ultras() -> None:
    """Verify cb.chebop facade handles nonlinear BVPs, eigs, ultraS, periodic, and IVPs."""
    # 1. Nonlinear Bratu BVP via cb.chebop
    op_bratu = cb.chebop(lambda u: cb.diff(u, 2) + cb.exp(u), [0.0, 1.0], lbc=0.0, rbc=0.0)
    u_bratu = op_bratu.solve(0.0)
    res_bratu = float(ml.ml_scalar(cb.norm(cb.diff(u_bratu, 2) + cb.exp(u_bratu))))
    assert res_bratu < 1e-10
    np.testing.assert_allclose(float(ml.ml_scalar(u_bratu(0.5))), 0.1405392144, rtol=1e-8)

    # 2. Differential eigenvalues via cb.eigs
    op_eig = cb.chebop(lambda u: -cb.diff(u, 2), [0.0, np.pi], lbc=0.0, rbc=0.0)
    vals = np.sort(np.real(np.asarray(cb.eigs(op_eig, 4)).ravel()))
    np.testing.assert_allclose(vals, [1.0, 4.0, 9.0, 16.0], rtol=1e-10, atol=1e-10)

    # 3. Ultraspherical (@ultraS) solve via cheboppref
    pref = cb.cheboppref()
    pref.discretization = "ultraS"
    op_us = cb.chebop(lambda u: cb.diff(u, 2) - u, [0.0, 1.0], lbc=1.0, rbc=0.0)
    u_us = op_us.solve(0.0, pref=pref)
    np.testing.assert_allclose(
        float(ml.ml_scalar(u_us(0.5))), np.sinh(0.5) / np.sinh(1.0), rtol=1e-12
    )

    # 4. IVP via @treeVar + solve_ivp
    op_ivp = cb.chebop(lambda _t, u: cb.diff(u) + u, [0.0, 2.0], lbc=1.0)
    u_ivp = op_ivp.solve(0.0)
    np.testing.assert_allclose(float(ml.ml_scalar(u_ivp(2.0))), np.exp(-2.0), rtol=1e-10)
