"""Pure-Python @spin* PDE tests, runtime invariants, and live MATLAB R2026a parity (M10.4)."""

from __future__ import annotations

from typing import Any

import numpy as np
import pytest
import scipy.sparse as sp_sparse
from numpy.typing import NDArray

import chebfun_nd
import matlab_runtime_numpy as ml


def _to_numpy(val: Any) -> NDArray[Any]:
    return ml.ml_array(np.asarray(val))


def _real_scalar(val: Any) -> float:
    c = complex(ml.ml_scalar(val))
    assert abs(c.imag) < 1e-12
    return float(c.real)


def test_spin_runtime_invariants_and_sparse_preservation() -> None:
    # 1. ml_anon + func2str + functions() closure workspace capture
    alpha = 2.5
    fn = ml.ml_anon(lambda u: ml.ml_mtimes(alpha, u), "@(u)alpha*u")
    assert ml.func2str(fn) == "@(u)alpha*u"
    info = ml.functions(fn)
    ws = ml.ml_cell_get(ml.ml_getfield(info, "workspace", False), 1)
    assert float(ml.ml_scalar(ml.ml_getfield(ws, "alpha"))) == pytest.approx(2.5)

    # 2. MATLAB 1-arg complex toeplitz(r): first row = r, first col = [r(1); conj(r(2:end))]
    t_mat = ml.toeplitz(ml.ml_horzcat(1.0 + 2.0j, 3.0 + 4.0j))
    expected_t = np.array([[1.0 + 2.0j, 3.0 + 4.0j], [3.0 - 4.0j, 1.0 + 2.0j]])
    np.testing.assert_allclose(t_mat, expected_t, atol=1e-15)

    # 3. Sparse preservation across power, diag, kron, round(S, N), mrdivide, fftshift, lu
    s = ml.spdiags(np.arange(1.0, 9.0), 0, 8, 8)
    assert sp_sparse.issparse(s)
    s2 = ml.ml_power(s, 2)
    assert sp_sparse.issparse(s2)
    np.testing.assert_allclose(s2.diagonal(), np.arange(1.0, 9.0) ** 2)

    d_col = ml.diag(s2)
    assert sp_sparse.issparse(d_col)
    assert d_col.shape == (8, 1)
    np.testing.assert_allclose(ml.full(d_col).ravel(), np.arange(1.0, 9.0) ** 2)

    s_kron = ml.kron(ml.speye(4), s)
    assert sp_sparse.issparse(s_kron)
    assert s_kron.shape == (32, 32)

    s_div = ml.ml_mrdivide(s2, 4.0)
    assert sp_sparse.issparse(s_div)
    s_rnd = ml.round(ml.ml_mtimes(s_div, 1.0 / 3.0), 6)
    assert sp_sparse.issparse(s_rnd)
    np.testing.assert_allclose(s_rnd.diagonal(), np.round((np.arange(1.0, 9.0) ** 2) / 12.0, 6))

    s_sh = ml.fftshift(s)
    assert sp_sparse.issparse(s_sh)
    assert s_sh.indices.dtype == np.int32

    l_fac, u_fac = ml.ml_call_nargout(2, ml.lu, ml.ml_add(s, ml.speye(8)))
    assert sp_sparse.issparse(l_fac) and sp_sparse.issparse(u_fac)
    np.testing.assert_allclose((l_fac @ u_fac).toarray(), (s + ml.speye(8)).toarray(), atol=1e-13)


def test_spin_dependent_properties_and_solvers() -> None:
    # 1. Dependent properties on spinop / spinop2 / spinopsphere
    s1 = chebfun_nd.spinop("KDV")
    assert _real_scalar(ml.ml_getfield(s1, "numVars")) == 1.0
    assert ml.ml_bool(ml.isprop(s1, "numVars"))
    assert ml.ml_bool(ml.isprop(s1, "nonlinearPartVals"))

    s2 = chebfun_nd.spinop2("GS")
    assert _real_scalar(ml.ml_getfield(s2, "numVars")) == 2.0

    # 2. 1D KdV short integration
    s1 = ml.ml_setfield(s1, "tspan", ml.ml_horzcat(0.0, 1e-4))
    u1 = chebfun_nd.spin(s1, 64, 1e-5, "plot", "off")
    assert np.isfinite(_real_scalar(ml.norm(u1, ml.inf)))
    assert _real_scalar(ml.norm(u1, ml.inf)) > 1.0

    # 3. 2D coupled Gray-Scott short integration
    s2 = ml.ml_setfield(s2, "tspan", ml.ml_horzcat(0.0, 0.2))
    u2 = chebfun_nd.spin2(s2, 32, 0.05, "plot", "off")
    assert _real_scalar(ml.size(u2, 1)) == 2.0
    u2_first = ml.ml_cell_get(u2, 1)
    assert np.isfinite(_real_scalar(ml.norm(u2_first, ml.inf)))

    # 4. 3D Ginzburg-Landau short integration (sparse discretize path)
    s3 = chebfun_nd.spinop3("GL")
    s3 = ml.ml_setfield(s3, "tspan", ml.ml_horzcat(0.0, 0.1))
    u3 = chebfun_nd.spin3(s3, 16, 0.05, "plot", "off")
    assert np.isfinite(_real_scalar(ml.norm(u3, ml.inf)))

    # 5. Sphere Allen-Cahn short integration: lirk4 vs imexbdf4 agreement
    ss = chebfun_nd.spinopsphere("AC")
    dt = 5e-4
    ss = ml.ml_setfield(ss, "tspan", ml.ml_horzcat(0.0, 10 * dt))
    us_lirk = chebfun_nd.spinsphere(ss, 64, dt, "plot", "off", "scheme", "lirk4")
    us_bdf = chebfun_nd.spinsphere(ss, 64, dt, "plot", "off", "scheme", "imexbdf4")
    rel_diff = _real_scalar(
        ml.ml_mrdivide(ml.norm(ml.ml_sub(us_lirk, us_bdf), ml.inf), ml.norm(us_lirk, ml.inf))
    )
    assert rel_diff < 1e-7


def test_spin_adversarial_inputs() -> None:
    # Unrecognized PDE identifiers raise MatlabError
    with pytest.raises(ml.MatlabError):
        chebfun_nd.spinop("NOT_A_REAL_PDE")
    with pytest.raises(ml.MatlabError):
        chebfun_nd.spinop2("NOT_A_REAL_PDE")
    with pytest.raises(ml.MatlabError):
        chebfun_nd.spinop3("NOT_A_REAL_PDE")
    with pytest.raises(ml.MatlabError):
        chebfun_nd.spinopsphere("NOT_A_REAL_PDE")

    # Invalid scheme name raises MatlabError
    with pytest.raises(ml.MatlabError):
        chebfun_nd.expinteg("bogus_scheme")
    with pytest.raises(ml.MatlabError):
        chebfun_nd.imex("bogus_scheme")

    # Invalid constructor arity / type raises MatlabError
    with pytest.raises(ml.MatlabError):
        chebfun_nd.spinopsphere(ml.ml_horzcat(0, 1), ml.ml_horzcat(0, 1))


@pytest.mark.matlab
def test_spin_parity_against_matlab_r2026a(matlab_oracle: Any) -> None:
    """Verify 1D spin, 2D spin2 (system), and spinsphere (lirk4 & imexbdf4) vs MATLAB R2026a."""
    eng = matlab_oracle.eng

    # 1. 1D KdV short run
    s1 = chebfun_nd.spinop("KDV")
    s1 = ml.ml_setfield(s1, "tspan", ml.ml_horzcat(0.0, 5e-5))
    u1_py = chebfun_nd.spin(s1, 128, 1e-5, "plot", "off")
    eng.eval(
        "S1 = spinop('KDV'); S1.tspan = [0 5e-5]; "
        "u1_ml = spin(S1, 128, 1e-5, 'plot', 'off');",
        nargout=0,
    )
    np.testing.assert_allclose(
        ml.ml_get(u1_py, 0.25),
        _to_numpy(eng.eval("u1_ml(0.25)", nargout=1)),
        rtol=1e-11,
        atol=1e-11,
    )

    # 2. 2D Gray-Scott coupled system short run
    s2 = chebfun_nd.spinop2("GS")
    s2 = ml.ml_setfield(s2, "tspan", ml.ml_horzcat(0.0, 0.1))
    u2_py = chebfun_nd.spin2(s2, 32, 0.02, "plot", "off")
    eng.eval(
        "S2 = spinop2('GS'); S2.tspan = [0 0.1]; "
        "u2_ml = spin2(S2, 32, 0.02, 'plot', 'off');",
        nargout=0,
    )
    u2_1_py = ml.ml_cell_get(u2_py, 1)
    u2_2_py = ml.ml_cell_get(u2_py, 2)
    np.testing.assert_allclose(
        ml.ml_get(u2_1_py, 0.1, -0.2),
        _to_numpy(eng.eval("u2_ml{1}(0.1, -0.2)", nargout=1)),
        rtol=1e-11,
        atol=1e-11,
    )
    np.testing.assert_allclose(
        ml.ml_get(u2_2_py, 0.1, -0.2),
        _to_numpy(eng.eval("u2_ml{2}(0.1, -0.2)", nargout=1)),
        rtol=1e-11,
        atol=1e-11,
    )

    # 3. Sphere Allen-Cahn: both lirk4 and imexbdf4 must match MATLAB R2026a tightly
    ss = chebfun_nd.spinopsphere("AC")
    dt = 5e-4
    ss = ml.ml_setfield(ss, "tspan", ml.ml_horzcat(0.0, 10 * dt))
    us_lirk_py = chebfun_nd.spinsphere(ss, 128, dt, "plot", "off", "scheme", "lirk4")
    us_bdf_py = chebfun_nd.spinsphere(ss, 128, dt, "plot", "off", "scheme", "imexbdf4")
    eng.eval(
        "SS = spinopsphere('AC'); dt = 5e-4; SS.tspan = [0 10*dt]; "
        "us_lirk_ml = spinsphere(SS, 128, dt, 'plot', 'off', 'scheme', 'lirk4'); "
        "us_bdf_ml = spinsphere(SS, 128, dt, 'plot', 'off', 'scheme', 'imexbdf4');",
        nargout=0,
    )
    np.testing.assert_allclose(
        ml.ml_get(us_lirk_py, 0.3, 0.4),
        _to_numpy(eng.eval("us_lirk_ml(0.3, 0.4)", nargout=1)),
        rtol=1e-11,
        atol=1e-11,
    )
    np.testing.assert_allclose(
        ml.ml_get(us_bdf_py, 0.3, 0.4),
        _to_numpy(eng.eval("us_bdf_ml(0.3, 0.4)", nargout=1)),
        rtol=1e-11,
        atol=1e-11,
    )
