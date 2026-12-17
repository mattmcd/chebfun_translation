"""100-example MATLAB/Chebfun corpus modeled on *Exploring ODEs* Appendix B.

Each snippet is valid MATLAB/Chebfun code assigning a numeric scalar or vector to ``out``
so it can be compiled through ``matlab-antlr -> matlab-ir -> matlab-backends`` and
verified numerically against live MATLAB R2026a.
"""

from __future__ import annotations

from .runner import AppendixBExample

APPENDIX_B_EXAMPLES: tuple[AppendixBExample, ...] = (
    # =========================================================================
    # 1. Linear BVPs & Boundary Layers (18 examples: ex001 - ex018)
    # =========================================================================
    AppendixBExample(
        ex_id="ex001",
        title="Constant-coeff Helmholtz BVP: u'' - u = 0",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "L = chebop(0, 1);\n"
            "L.op = @(x, u) diff(u, 2) - u;\n"
            "L.lbc = 1; L.rbc = 0;\n"
            "u = L \\ 0;\n"
            "out = [u(0.25), u(0.5), u(0.75), sum(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex002",
        title="Advection-diffusion boundary layer (eps=0.02)",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "L = chebop(0, 1);\n"
            "L.op = @(x, u) 0.02*diff(u, 2) + diff(u);\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "u = L \\ 1;\n"
            "out = [u(0.05), u(0.5), sum(u), norm(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex003",
        title="Steep boundary layer via ultraS (eps=0.002)",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "p = cheboppref();\n"
            "p.discretization = @ultraS;\n"
            "L = chebop(0, 1);\n"
            "L.op = @(x, u) 0.002*diff(u, 2) + diff(u);\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "u = solvebvp(L, 1, p);\n"
            "out = [u(0.01), u(0.5), sum(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex004",
        title="Airy turning-point BVP (eps=0.01)",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "L = chebop(-1, 1);\n"
            "L.op = @(x, u) 0.01*diff(u, 2) - x.*u;\n"
            "L.lbc = 1; L.rbc = 0;\n"
            "u = L \\ 0;\n"
            "out = [u(-0.5), u(0), u(0.5), norm(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex005",
        title="Driven harmonic oscillator: u'' + 10u = sin(2x)",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "L = chebop(0, pi);\n"
            "L.op = @(x, u) diff(u, 2) + 10*u;\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "x = chebfun('x', [0, pi]);\n"
            "u = L \\ sin(2*x);\n"
            "out = [u(1), u(2), norm(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex006",
        title="Neumann-Dirichlet steady heat equation",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "L = chebop(0, 1);\n"
            "L.op = @(x, u) diff(u, 2) - u;\n"
            "L.lbc = @(u) diff(u);\n"
            "L.rbc = 1;\n"
            "x = chebfun('x', [0, 1]);\n"
            "u = L \\ (-x);\n"
            "out = [u(0), u(0.5), u(1)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex007",
        title="Robin boundary conditions on [0, 1]",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "L = chebop(0, 1);\n"
            "L.op = @(x, u) diff(u, 2) - 4*u;\n"
            "L.lbc = @(u) diff(u) - u - 1;\n"
            "L.rbc = @(u) diff(u) + 2*u;\n"
            "u = L \\ 0;\n"
            "out = [u(0), u(0.5), u(1)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex008",
        title="Fourth-order clamped Euler-Bernoulli beam",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "L = chebop(0, 1);\n"
            "L.op = @(x, u) diff(u, 4);\n"
            "L.lbc = [0; 0]; L.rbc = [0; 0];\n"
            "u = L \\ 1;\n"
            "out = [u(0.5), sum(u), norm(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex009",
        title="Fourth-order simply-supported beam on [0, pi]",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "L = chebop(0, pi);\n"
            "L.op = @(x, u) diff(u, 4) + u;\n"
            "L.lbc = @(u) [u; diff(u, 2)];\n"
            "L.rbc = @(u) [u; diff(u, 2)];\n"
            "x = chebfun('x', [0, pi]);\n"
            "u = L \\ sin(x);\n"
            "out = [u(pi/2), sum(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex010",
        title="Linear interior layer: eps*u'' + x*u' = 0",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "L = chebop(-1, 1);\n"
            "L.op = @(x, u) 0.01*diff(u, 2) + x.*diff(u);\n"
            "L.lbc = -1; L.rbc = 1;\n"
            "u = L \\ 0;\n"
            "out = [u(-0.2), u(0), u(0.2), norm(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex011",
        title="Two-layer turning point: eps*u'' - x*u' - u = 0",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "L = chebop(-1, 1);\n"
            "L.op = @(x, u) 0.02*diff(u, 2) - x.*diff(u) - u;\n"
            "L.lbc = 1; L.rbc = 2;\n"
            "u = L \\ 0;\n"
            "out = [u(-0.5), u(0), u(0.5)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex012",
        title="Euler-Cauchy equidimensional BVP on [1, 3]",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "L = chebop(1, 3);\n"
            "L.op = @(x, u) x.^2.*diff(u, 2) + x.*diff(u) - u;\n"
            "L.lbc = 1; L.rbc = 3;\n"
            "u = L \\ 0;\n"
            "out = [u(1.5), u(2), u(2.5)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex013",
        title="Bessel-type variable-coeff BVP on [1, 5]",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "L = chebop(1, 5);\n"
            "L.op = @(x, u) x.^2.*diff(u, 2) + x.*diff(u) + (x.^2 - 1).*u;\n"
            "L.lbc = 1; L.rbc = 0;\n"
            "u = L \\ 0;\n"
            "out = [u(2), u(3), u(4)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex014",
        title="Third-order linear BVP with mixed BCs",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "L = chebop(0, 1);\n"
            "L.op = @(x, u) diff(u, 3) + diff(u) + u;\n"
            "L.lbc = [1; 0]; L.rbc = 0;\n"
            "u = L \\ 1;\n"
            "out = [u(0.3), u(0.7), sum(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex015",
        title="Self-adjoint Sturm-Liouville BVP: ((1+x^2)u')' - u = exp(x)",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "L = chebop(-1, 1);\n"
            "L.op = @(x, u) diff((1 + x.^2).*diff(u)) - u;\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "x = chebfun('x');\n"
            "u = L \\ exp(x);\n"
            "out = [u(-0.5), u(0), u(0.5)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex016",
        title="High-frequency oscillatory Helmholtz (k=20) via ultraS",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "p = cheboppref();\n"
            "p.discretization = @ultraS;\n"
            "L = chebop(0, 1);\n"
            "L.op = @(x, u) diff(u, 2) + 400*u;\n"
            "L.lbc = 1; L.rbc = 0;\n"
            "u = solvebvp(L, 0, p);\n"
            "out = [u(0.25), u(0.5), u(0.75)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex017",
        title="Complex-valued Schrödinger scattering BVP",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "L = chebop(-1, 1);\n"
            "L.op = @(x, u) diff(u, 2) + (10 + 1i*x).*u;\n"
            "L.lbc = 1; L.rbc = 0;\n"
            "u = L \\ 0;\n"
            "out = [real(u(0)), imag(u(0)), norm(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex018",
        title="First-kind collocation (chebcolloc1) BVP",
        category="1. Linear BVPs & Boundary Layers",
        matlab_code=(
            "p = cheboppref();\n"
            "p.discretization = @chebcolloc1;\n"
            "L = chebop(0, 1);\n"
            "L.op = @(x, u) diff(u, 2) + x.*u;\n"
            "L.lbc = 1; L.rbc = 2;\n"
            "u = solvebvp(L, 0, p);\n"
            "out = [u(0.25), u(0.5), u(0.75)];"
        ),
    ),

    # =========================================================================
    # 2. Piecewise Coefficients, Jumps & Impulses (12 examples: ex019 - ex030)
    # =========================================================================
    AppendixBExample(
        ex_id="ex019",
        title="Piecewise constant forcing with breakpoint at 0",
        category="2. Piecewise, Jumps & Impulses",
        matlab_code=(
            "L = chebop([-1, 0, 1]);\n"
            "L.op = @(x, u) diff(u, 2) - u;\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "f = chebfun(@(x) sign(x), [-1, 0, 1]);\n"
            "u = L \\ f;\n"
            "out = [u(-0.5), u(0), u(0.5)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex020",
        title="Discontinuous reaction coefficient on [-1, 0, 1]",
        category="2. Piecewise, Jumps & Impulses",
        matlab_code=(
            "a = chebfun({@(x) 1 + 0*x, @(x) 10 + 0*x}, [-1, 0, 1]);\n"
            "L = chebop([-1, 0, 1]);\n"
            "L.op = @(x, u) diff(u, 2) - a.*u;\n"
            "L.lbc = 1; L.rbc = 0;\n"
            "u = L \\ 0;\n"
            "out = [u(-0.5), u(0), u(0.5)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex021",
        title="Absolute-value forcing via splitting='on'",
        category="2. Piecewise, Jumps & Impulses",
        matlab_code=(
            "f = chebfun(@(x) abs(x), [-1, 1], 'splitting', 'on');\n"
            "L = chebop(-1, 1);\n"
            "L.op = @(x, u) diff(u, 2) - u;\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "u = L \\ f;\n"
            "out = [u(-0.5), u(0), u(0.5), sum(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex022",
        title="Piecewise diffusion coefficient jump via ultraS",
        category="2. Piecewise, Jumps & Impulses",
        matlab_code=(
            "p = cheboppref(); p.discretization = @ultraS;\n"
            "c = chebfun({@(x) 1 + 0*x, @(x) 4 + 0*x}, [0, 0.5, 1]);\n"
            "L = chebop([0, 0.5, 1]);\n"
            "L.op = @(x, u) c.*diff(u, 2) - u;\n"
            "L.lbc = 0; L.rbc = 1;\n"
            "u = solvebvp(L, 1, p);\n"
            "out = [u(0.25), u(0.5), u(0.75)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex023",
        title="Jump condition in solution at interior point x=0",
        category="2. Piecewise, Jumps & Impulses",
        matlab_code=(
            "L = chebop([-1, 0, 1]);\n"
            "L.op = @(x, u) diff(u, 2) - u;\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "L.bc = @(x, u) [feval(u, 0, 'right') - feval(u, 0, 'left') - 1; "
            "feval(diff(u), 0, 'right') - feval(diff(u), 0, 'left')];\n"
            "u = L \\ 0;\n"
            "out = [feval(u, 0, 'left'), feval(u, 0, 'right'), u(0.5)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex024",
        title="Derivative jump (Green's function) at x=0",
        category="2. Piecewise, Jumps & Impulses",
        matlab_code=(
            "L = chebop([-1, 0, 1]);\n"
            "L.op = @(x, u) diff(u, 2) - u;\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "L.bc = @(x, u) [feval(u, 0, 'right') - feval(u, 0, 'left'); "
            "feval(diff(u), 0, 'right') - feval(diff(u), 0, 'left') - 1];\n"
            "u = L \\ 0;\n"
            "out = [u(-0.5), u(0), u(0.5)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex025",
        title="Multi-breakpoint domain [-2, -1, 0, 1, 2] BVP",
        category="2. Piecewise, Jumps & Impulses",
        matlab_code=(
            "L = chebop([-2, -1, 0, 1, 2]);\n"
            "L.op = @(x, u) diff(u, 2) - u;\n"
            "L.lbc = 1; L.rbc = 2;\n"
            "u = L \\ 0;\n"
            "out = [u(-1), u(0), u(1), sum(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex026",
        title="Sawtooth piecewise-linear forcing BVP",
        category="2. Piecewise, Jumps & Impulses",
        matlab_code=(
            "f = chebfun(@(x) x - floor(x), [0, 3], 'splitting', 'on');\n"
            "L = chebop(0, 3);\n"
            "L.op = @(x, u) diff(u, 2) - u;\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "u = L \\ f;\n"
            "out = [u(0.5), u(1.5), u(2.5)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex027",
        title="Piecewise step-function potential eigenvalue problem",
        category="2. Piecewise, Jumps & Impulses",
        matlab_code=(
            "V = chebfun({@(x) 0*x, @(x) 20 + 0*x, @(x) 0*x}, [-2, -0.5, 0.5, 2]);\n"
            "L = chebop([-2, -0.5, 0.5, 2]);\n"
            "L.op = @(x, u) -diff(u, 2) + V.*u;\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "d = sort(real(eigs(L, 4)));\n"
            "out = d(1:4);"
        ),
    ),
    AppendixBExample(
        ex_id="ex028",
        title="Dirac delta impulse via deltafun derivative of heaviside",
        category="2. Piecewise, Jumps & Impulses",
        matlab_code=(
            "chebfunpref.setDefaults('enableDeltaFunctions', true);\n"
            "h = chebfun(@(x) double(x >= 0), [-1, 0, 1]);\n"
            "d = diff(h);\n"
            "x = chebfun('x', [-1, 1]);\n"
            "out = [sum(d), sum(d.*cos(x)), sum(d.*(x.^2 + 3))];"
        ),
    ),
    AppendixBExample(
        ex_id="ex029",
        title="Convolution with shifted Dirac delta",
        category="2. Piecewise, Jumps & Impulses",
        matlab_code=(
            "chebfunpref.setDefaults('enableDeltaFunctions', true);\n"
            "h = chebfun(@(x) double(x >= 0.3), [-1, 0.3, 1]);\n"
            "d = diff(h);\n"
            "x = chebfun('x', [-1, 1]);\n"
            "out = [sum(d), sum(d.*exp(x)), sum(d.*sin(2*x))];"
        ),
    ),
    AppendixBExample(
        ex_id="ex030",
        title="Piecewise nonlinear BVP with discontinuous forcing",
        category="2. Piecewise, Jumps & Impulses",
        matlab_code=(
            "f = chebfun({@(x) 1 + 0*x, @(x) -1 + 0*x}, [-1, 0, 1]);\n"
            "N = chebop([-1, 0, 1]);\n"
            "N.op = @(x, u) diff(u, 2) - u.^3;\n"
            "N.lbc = 0; N.rbc = 0;\n"
            "u = N \\ f;\n"
            "out = [u(-0.5), u(0), u(0.5)];"
        ),
    ),

    # =========================================================================
    # 3. Periodic BVPs & Floquet / Mathieu (10 examples: ex031 - ex040)
    # =========================================================================
    AppendixBExample(
        ex_id="ex031",
        title="Periodic Helmholtz BVP: u'' - u = cos(3x)",
        category="3. Periodic BVPs & Mathieu",
        matlab_code=(
            "L = chebop(-pi, pi);\n"
            "L.op = @(x, u) diff(u, 2) - u;\n"
            "L.bc = 'periodic';\n"
            "x = chebfun('x', [-pi, pi]);\n"
            "u = L \\ cos(3*x);\n"
            "out = [u(0), u(1), norm(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex032",
        title="Periodic advection-diffusion: 0.1*u'' + u' - u = exp(sin(x))",
        category="3. Periodic BVPs & Mathieu",
        matlab_code=(
            "L = chebop(-pi, pi);\n"
            "L.op = @(x, u) 0.1*diff(u, 2) + diff(u) - u;\n"
            "L.bc = 'periodic';\n"
            "f = chebfun(@(x) exp(sin(x)), [-pi, pi], 'trig');\n"
            "u = L \\ f;\n"
            "out = [u(0), u(1), sum(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex033",
        title="Periodic variable-coeff BVP: u'' - (2+cos(x))u = sin(2x)",
        category="3. Periodic BVPs & Mathieu",
        matlab_code=(
            "L = chebop(-pi, pi);\n"
            "L.op = @(x, u) diff(u, 2) - (2 + cos(x)).*u;\n"
            "L.bc = 'periodic';\n"
            "f = chebfun(@(x) sin(2*x), [-pi, pi], 'trig');\n"
            "u = L \\ f;\n"
            "out = [u(0), u(pi/4), u(pi/2)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex034",
        title="Periodic BVP via trigspec Fourier spectral method",
        category="3. Periodic BVPs & Mathieu",
        matlab_code=(
            "p = cheboppref(); p.discretization = @trigspec;\n"
            "L = chebop(-pi, pi);\n"
            "L.op = @(x, u) diff(u, 2) - (1 + 0.5*cos(x)).*u;\n"
            "L.bc = 'periodic';\n"
            "f = chebfun(@(x) cos(2*x), [-pi, pi], 'trig');\n"
            "u = solvebvp(L, f, p);\n"
            "out = [u(0), u(1), sum(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex035",
        title="Mathieu eigenvalues (q = 2) on [-pi, pi]",
        category="3. Periodic BVPs & Mathieu",
        matlab_code=(
            "L = chebop(-pi, pi);\n"
            "L.op = @(x, u) -diff(u, 2) + 4*cos(2*x).*u;\n"
            "L.bc = 'periodic';\n"
            "d = sort(real(eigs(L, 5)));\n"
            "out = d(1:5);"
        ),
    ),
    AppendixBExample(
        ex_id="ex036",
        title="Periodic fourth-order Swift-Hohenberg linear operator",
        category="3. Periodic BVPs & Mathieu",
        matlab_code=(
            "L = chebop(-pi, pi);\n"
            "L.op = @(x, u) diff(u, 4) + 2*diff(u, 2) + 2*u;\n"
            "L.bc = 'periodic';\n"
            "f = chebfun(@(x) exp(cos(x)), [-pi, pi], 'trig');\n"
            "u = L \\ f;\n"
            "out = [u(0), u(1), norm(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex037",
        title="Nonlinear periodic BVP: u'' - u - u^3 = cos(x)",
        category="3. Periodic BVPs & Mathieu",
        matlab_code=(
            "N = chebop(-pi, pi);\n"
            "N.op = @(x, u) diff(u, 2) - u - u.^3;\n"
            "N.bc = 'periodic';\n"
            "f = chebfun(@(x) cos(x), [-pi, pi], 'trig');\n"
            "u = N \\ f;\n"
            "out = [u(0), u(pi/2), u(pi)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex038",
        title="Nonlinear periodic pendulum forcing: u'' + sin(u) - 2u = cos(x)",
        category="3. Periodic BVPs & Mathieu",
        matlab_code=(
            "N = chebop(-pi, pi);\n"
            "N.op = @(x, u) diff(u, 2) + sin(u) - 2*u;\n"
            "N.bc = 'periodic';\n"
            "f = chebfun(@(x) cos(x), [-pi, pi], 'trig');\n"
            "u = N \\ f;\n"
            "out = [u(0), u(1), norm(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex039",
        title="Periodic first-order operator: u' + 2u = sin(3x)",
        category="3. Periodic BVPs & Mathieu",
        matlab_code=(
            "L = chebop(-pi, pi);\n"
            "L.op = @(x, u) diff(u) + 2*u;\n"
            "L.bc = 'periodic';\n"
            "f = chebfun(@(x) sin(3*x), [-pi, pi], 'trig');\n"
            "u = L \\ f;\n"
            "out = [u(0), u(1), u(-1)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex040",
        title="Periodic Hill equation eigenvalues: -u'' + (2cos(2x)+cos(4x))u",
        category="3. Periodic BVPs & Mathieu",
        matlab_code=(
            "L = chebop(-pi, pi);\n"
            "L.op = @(x, u) -diff(u, 2) + (2*cos(2*x) + cos(4*x)).*u;\n"
            "L.bc = 'periodic';\n"
            "d = sort(real(eigs(L, 4)));\n"
            "out = d(1:4);"
        ),
    ),

    # =========================================================================
    # 4. Nonlinear BVPs (20 examples: ex041 - ex060)
    # =========================================================================
    AppendixBExample(
        ex_id="ex041",
        title="Bratu / Frank-Kamenetskii BVP (lambda=1)",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "N = chebop(0, 1);\n"
            "N.op = @(x, u) diff(u, 2) + exp(u);\n"
            "N.lbc = 0; N.rbc = 0;\n"
            "u = N \\ 0;\n"
            "out = [u(0.25), u(0.5), sum(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex042",
        title="Bratu BVP (lambda=2, near fold)",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "N = chebop(0, 1);\n"
            "N.op = @(x, u) diff(u, 2) + 2*exp(u);\n"
            "N.lbc = 0; N.rbc = 0;\n"
            "u = N \\ 0;\n"
            "out = [u(0.5), sum(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex043",
        title="Bratu upper branch via non-zero initial guess",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "x = chebfun('x', [0, 1]);\n"
            "N = chebop(0, 1);\n"
            "N.op = @(x, u) diff(u, 2) + exp(u);\n"
            "N.lbc = 0; N.rbc = 0;\n"
            "N.init = 16*x.*(1 - x);\n"
            "u = N \\ 0;\n"
            "out = [u(0.5), sum(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex044",
        title="Carrier nonlinear BVP (eps=0.05)",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "N = chebop(-1, 1);\n"
            "N.op = @(x, u) 0.05*diff(u, 2) + 2*(1 - x.^2).*u + u.^2;\n"
            "N.lbc = 0; N.rbc = 0;\n"
            "u = N \\ 1;\n"
            "out = [u(-0.5), u(0), u(0.5)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex045",
        title="Carrier BVP via ultraS spectral method (eps=0.05)",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "p = cheboppref(); p.discretization = @ultraS;\n"
            "N = chebop(-1, 1);\n"
            "N.op = @(x, u) 0.05*diff(u, 2) + 2*(1 - x.^2).*u + u.^2;\n"
            "N.lbc = 0; N.rbc = 0;\n"
            "u = solvebvp(N, 1, p);\n"
            "out = [u(-0.5), u(0), u(0.5)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex046",
        title="Troesch nonlinear BVP (lambda=2)",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "N = chebop(0, 1);\n"
            "N.op = @(x, u) diff(u, 2) - 2*sinh(2*u);\n"
            "N.lbc = 0; N.rbc = 1;\n"
            "u = N \\ 0;\n"
            "out = [u(0.25), u(0.5), u(0.75)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex047",
        title="Nonlinear pendulum BVP on [0, 2]",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "N = chebop(0, 2);\n"
            "N.op = @(t, u) diff(u, 2) + sin(u);\n"
            "N.lbc = 1; N.rbc = 1;\n"
            "u = N \\ 0;\n"
            "out = [u(0.5), u(1), u(1.5)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex048",
        title="Steady Allen-Cahn BVP: 0.02*u'' + u - u^3 = 0",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "x = chebfun('x');\n"
            "N = chebop(-1, 1);\n"
            "N.op = @(x, u) 0.02*diff(u, 2) + u - u.^3;\n"
            "N.lbc = -1; N.rbc = 1;\n"
            "N.init = tanh(5*x);\n"
            "u = N \\ 0;\n"
            "out = [u(-0.3), u(0), u(0.3)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex049",
        title="Nonlinear interior layer: 0.02*u'' + u*u' - u = 0",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "x = chebfun('x');\n"
            "N = chebop(-1, 1);\n"
            "N.op = @(x, u) 0.02*diff(u, 2) + u.*diff(u) - u;\n"
            "N.lbc = -1; N.rbc = 1;\n"
            "N.init = x;\n"
            "u = N \\ 0;\n"
            "out = [u(-0.5), u(0), u(0.5)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex050",
        title="Steady Burgers equation: 0.05*u'' - u*u' = 0",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "x = chebfun('x');\n"
            "N = chebop(-1, 1);\n"
            "N.op = @(x, u) 0.05*diff(u, 2) - u.*diff(u);\n"
            "N.lbc = 1; N.rbc = -1;\n"
            "N.init = -x;\n"
            "u = N \\ 0;\n"
            "out = real([u(-0.2), u(0), u(0.2)]);"
        ),
    ),
    AppendixBExample(
        ex_id="ex051",
        title="Blasius boundary-layer 3rd-order nonlinear BVP",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "L = 10;\n"
            "x = chebfun('x', [0, L]);\n"
            "N = chebop(0, L);\n"
            "N.op = @(x, f) 2*diff(f, 3) + f.*diff(f, 2);\n"
            "N.lbc = [0; 0];\n"
            "N.rbc = @(f) diff(f) - 1;\n"
            "N.init = x;\n"
            "f = N \\ 0;\n"
            "df2 = diff(f, 2);\n"
            "out = [df2(0), f(5), f(L)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex052",
        title="Falkner-Skan wedge flow (beta = 0.5)",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "L = 8;\n"
            "x = chebfun('x', [0, L]);\n"
            "N = chebop(0, L);\n"
            "N.op = @(x, f) diff(f, 3) + f.*diff(f, 2) + 0.5*(1 - diff(f).^2);\n"
            "N.lbc = [0; 0];\n"
            "N.rbc = @(f) diff(f) - 1;\n"
            "N.init = x;\n"
            "f = N \\ 0;\n"
            "df2 = diff(f, 2);\n"
            "out = [df2(0), f(4)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex053",
        title="Steady Fisher-KPP nonlinear reaction-diffusion BVP",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "x = chebfun('x', [0, 1]);\n"
            "N = chebop(0, 1);\n"
            "N.op = @(x, u) 0.05*diff(u, 2) + u.*(1 - u);\n"
            "N.lbc = 0; N.rbc = 1;\n"
            "N.init = x;\n"
            "u = N \\ 0;\n"
            "out = [u(0.25), u(0.5), u(0.75)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex054",
        title="Painleve II BVP: u'' - x*u - 2*u^3 = 0",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "N = chebop(-2, 2);\n"
            "N.op = @(x, u) diff(u, 2) - x.*u - 2*u.^3;\n"
            "N.lbc = 0.5; N.rbc = 0;\n"
            "u = N \\ 0;\n"
            "out = [u(-1), u(0), u(1)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex055",
        title="Emden-Fowler nonlinear BVP on [0.1, 1]",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "N = chebop(0.1, 1);\n"
            "N.op = @(x, u) diff(u, 2) + (2./x).*diff(u) + u.^3;\n"
            "N.lbc = 1; N.rbc = 0;\n"
            "u = N \\ 0;\n"
            "out = [u(0.3), u(0.5), u(0.8)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex056",
        title="Nonlinear diffusion: ((1 + u^2)*u')' = 0",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "N = chebop(0, 1);\n"
            "N.op = @(x, u) diff((1 + u.^2).*diff(u));\n"
            "N.lbc = 0; N.rbc = 1;\n"
            "u = N \\ 0;\n"
            "out = [u(0.25), u(0.5), u(0.75)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex057",
        title="Minimal surface catenoid BVP: (u'/sqrt(1+u'^2))' = 0",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "N = chebop(-0.5, 0.5);\n"
            "N.op = @(x, u) diff(u, 2).*u - (1 + diff(u).^2);\n"
            "N.lbc = 1; N.rbc = 1;\n"
            "N.init = chebfun(1, [-0.5, 0.5]);\n"
            "u = N \\ 0;\n"
            "out = [u(0), u(0.25), sum(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex058",
        title="Nonlinear Robin boundary condition: u(1)^2 + u'(1) = 1",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "N = chebop(0, 1);\n"
            "N.op = @(x, u) diff(u, 2) - u.^2;\n"
            "N.lbc = 0;\n"
            "N.rbc = @(u) u.^2 + diff(u) - 1;\n"
            "N.init = chebfun(@(x) 0.5*x, [0, 1]);\n"
            "u = N \\ 0;\n"
            "out = [u(0.5), u(1)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex059",
        title="Duffing nonlinear BVP: u'' + u + 0.5*u^3 = cos(x)",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "N = chebop(0, pi);\n"
            "N.op = @(x, u) diff(u, 2) + u + 0.5*u.^3;\n"
            "N.lbc = 0; N.rbc = 0;\n"
            "x = chebfun('x', [0, pi]);\n"
            "u = N \\ cos(x);\n"
            "out = [u(1), u(2), norm(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex060",
        title="Nonlinear 4th-order beam on nonlinear foundation",
        category="4. Nonlinear BVPs",
        matlab_code=(
            "N = chebop(0, 1);\n"
            "N.op = @(x, u) diff(u, 4) + u + u.^3;\n"
            "N.lbc = [0; 0]; N.rbc = [0; 0];\n"
            "u = N \\ 10;\n"
            "out = [u(0.25), u(0.5), sum(u)];"
        ),
    ),

    # =========================================================================
    # 5. Initial- & Final-Value Problems (16 examples: ex061 - ex076)
    # =========================================================================
    AppendixBExample(
        ex_id="ex061",
        title="Linear exponential decay IVP: u' + 2u = 0",
        category="5. IVPs & FVPs (treeVar)",
        matlab_code=(
            "N = chebop(0, 2);\n"
            "N.op = @(t, u) diff(u) + 2*u;\n"
            "N.lbc = 1;\n"
            "u = N \\ 0;\n"
            "out = [u(0.5), u(1), u(2)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex062",
        title="Harmonic oscillator 2nd-order IVP: u'' + 4u = 0",
        category="5. IVPs & FVPs (treeVar)",
        matlab_code=(
            "N = chebop(0, 4);\n"
            "N.op = @(t, u) diff(u, 2) + 4*u;\n"
            "N.lbc = [1; 0];\n"
            "u = N \\ 0;\n"
            "out = [u(1), u(2), u(4)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex063",
        title="Damped driven oscillator IVP",
        category="5. IVPs & FVPs (treeVar)",
        matlab_code=(
            "N = chebop(0, 5);\n"
            "N.op = @(t, u) diff(u, 2) + 0.4*diff(u) + u - sin(2*t);\n"
            "N.lbc = [0; 0];\n"
            "u = N \\ 0;\n"
            "out = [u(1), u(3), u(5)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex064",
        title="Nonlinear logistic growth IVP: u' - u*(1-u) = 0",
        category="5. IVPs & FVPs (treeVar)",
        matlab_code=(
            "N = chebop(0, 4);\n"
            "N.op = @(t, u) diff(u) - u.*(1 - u);\n"
            "N.lbc = 0.1;\n"
            "u = N \\ 0;\n"
            "out = [u(1), u(2), u(4)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex065",
        title="Nonlinear Riccati IVP: u' + u^2 = t",
        category="5. IVPs & FVPs (treeVar)",
        matlab_code=(
            "N = chebop(0, 2);\n"
            "N.op = @(t, u) diff(u) + u.^2 - t;\n"
            "N.lbc = 1;\n"
            "u = N \\ 0;\n"
            "out = [u(0.5), u(1), u(2)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex066",
        title="Van der Pol oscillator IVP (mu = 2)",
        category="5. IVPs & FVPs (treeVar)",
        matlab_code=(
            "N = chebop(0, 10);\n"
            "N.op = @(t, u) diff(u, 2) - 2*(1 - u.^2).*diff(u) + u;\n"
            "N.lbc = [2; 0];\n"
            "u = N \\ 0;\n"
            "out = [u(2), u(5), u(10)];"
        ),
        rtol=1e-5,
        atol=1e-5,
    ),
    AppendixBExample(
        ex_id="ex067",
        title="Stiff Van der Pol oscillator via ode15s (mu = 15)",
        category="5. IVPs & FVPs (treeVar)",
        matlab_code=(
            "p = cheboppref(); p.ivpSolver = @ode15s;\n"
            "N = chebop(0, 15);\n"
            "N.op = @(t, u) diff(u, 2) - 15*(1 - u.^2).*diff(u) + u;\n"
            "N.lbc = [2; 0];\n"
            "u = solveivp(N, 0, p);\n"
            "out = [u(5), u(10), u(15)];"
        ),
        rtol=1e-4,
        atol=1e-4,
    ),
    AppendixBExample(
        ex_id="ex068",
        title="Nonlinear pendulum IVP on [0, 6]",
        category="5. IVPs & FVPs (treeVar)",
        matlab_code=(
            "N = chebop(0, 6);\n"
            "N.op = @(t, u) diff(u, 2) + sin(u);\n"
            "N.lbc = [1; 0];\n"
            "u = N \\ 0;\n"
            "out = [u(2), u(4), u(6)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex069",
        title="Lorenz chaotic system IVP on [0, 5]",
        category="5. IVPs & FVPs (treeVar)",
        matlab_code=(
            "N = chebop(0, 5);\n"
            "N.op = @(t, u, v, w) [diff(u) - 10*(v - u); "
            "diff(v) - u.*(28 - w) + v; diff(w) - u.*v + (8/3)*w];\n"
            "N.lbc = @(u, v, w) [u + 14; v + 15; w - 20];\n"
            "[u, v, w] = N \\ 0;\n"
            "out = [u(2), v(2), w(2), u(5)];"
        ),
        rtol=1e-4,
        atol=1e-4,
    ),
    AppendixBExample(
        ex_id="ex070",
        title="Lotka-Volterra predator-prey IVP system",
        category="5. IVPs & FVPs (treeVar)",
        matlab_code=(
            "N = chebop(0, 8);\n"
            "N.op = @(t, u, v) [diff(u) - u + 0.5*u.*v; diff(v) + 0.75*v - 0.25*u.*v];\n"
            "N.lbc = @(u, v) [u - 2; v - 1];\n"
            "[u, v] = N \\ 0;\n"
            "out = [u(4), v(4), u(8), v(8)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex071",
        title="SIR epidemic model IVP system",
        category="5. IVPs & FVPs (treeVar)",
        matlab_code=(
            "N = chebop(0, 10);\n"
            "N.op = @(t, S, I, R) [diff(S) + 0.5*S.*I; "
            "diff(I) - 0.5*S.*I + 0.2*I; diff(R) - 0.2*I];\n"
            "N.lbc = @(S, I, R) [S - 0.99; I - 0.01; R];\n"
            "[S, I, R] = N \\ 0;\n"
            "out = [S(5), I(5), R(5), S(10) + I(10) + R(10)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex072",
        title="Rossler attractor 3-variable IVP system",
        category="5. IVPs & FVPs (treeVar)",
        matlab_code=(
            "N = chebop(0, 8);\n"
            "N.op = @(t, x, y, z) [diff(x) + y + z; diff(y) - x - 0.2*y; "
            "diff(z) - 0.2 - z.*(x - 5.7)];\n"
            "N.lbc = @(x, y, z) [x - 1; y - 1; z - 1];\n"
            "[x, y, z] = N \\ 0;\n"
            "out = [x(4), y(4), z(4), x(8)];"
        ),
        rtol=1e-4,
        atol=1e-4,
    ),
    AppendixBExample(
        ex_id="ex073",
        title="Third-order scalar IVP: u''' + u = cos(t)",
        category="5. IVPs & FVPs (treeVar)",
        matlab_code=(
            "N = chebop(0, 3);\n"
            "N.op = @(t, u) diff(u, 3) + u - cos(t);\n"
            "N.lbc = [1; 0; 0];\n"
            "u = N \\ 0;\n"
            "out = [u(1), u(2), u(3)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex074",
        title="Airy IVP on [0, 4]: u'' - t*u = 0",
        category="5. IVPs & FVPs (treeVar)",
        matlab_code=(
            "N = chebop(0, 4);\n"
            "N.op = @(t, u) diff(u, 2) - t.*u;\n"
            "N.lbc = [1; 0];\n"
            "u = N \\ 0;\n"
            "out = [u(1), u(2), u(3)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex075",
        title="Final-value problem (FVP via rbc): u' - u = 0, u(2)=1",
        category="5. IVPs & FVPs (treeVar)",
        matlab_code=(
            "N = chebop(0, 2);\n"
            "N.op = @(t, u) diff(u) - u;\n"
            "N.rbc = 1;\n"
            "u = N \\ 0;\n"
            "out = [u(0), u(1), u(2)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex076",
        title="Global spectral IVP solve via chebcolloc2",
        category="5. IVPs & FVPs (treeVar)",
        matlab_code=(
            "p = cheboppref(); p.ivpSolver = @chebcolloc2;\n"
            "N = chebop(0, 3);\n"
            "N.op = @(t, u) diff(u, 2) + u;\n"
            "N.lbc = [0; 1];\n"
            "u = mldivide(N, 0, p);\n"
            "out = [u(1), u(2), u(3)];"
        ),
    ),

    # =========================================================================
    # 6. Eigenvalues (eigs) & Coupled ODE Systems (14 examples: ex077 - ex090)
    # =========================================================================
    AppendixBExample(
        ex_id="ex077",
        title="Sturm-Liouville eigenvalues: -u'' = lam*u on [0, pi]",
        category="6. Eigenvalues & ODE Systems",
        matlab_code=(
            "L = chebop(0, pi);\n"
            "L.op = @(x, u) -diff(u, 2);\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "d = sort(real(eigs(L, 5)));\n"
            "out = d(1:5);"
        ),
    ),
    AppendixBExample(
        ex_id="ex078",
        title="Quantum harmonic oscillator eigenvalues on [-5, 5]",
        category="6. Eigenvalues & ODE Systems",
        matlab_code=(
            "L = chebop(-5, 5);\n"
            "L.op = @(x, u) -diff(u, 2) + x.^2.*u;\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "d = sort(real(eigs(L, 5)));\n"
            "out = d(1:5);"
        ),
    ),
    AppendixBExample(
        ex_id="ex079",
        title="Double-well Schrodinger tunneling eigenvalues",
        category="6. Eigenvalues & ODE Systems",
        matlab_code=(
            "L = chebop(-3, 3);\n"
            "L.op = @(x, u) -0.1*diff(u, 2) + (x.^2 - 1).^2.*u;\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "d = sort(real(eigs(L, 4)));\n"
            "out = d(1:4);"
        ),
    ),
    AppendixBExample(
        ex_id="ex080",
        title="Advection-diffusion eigenvalues on [0, pi]",
        category="6. Eigenvalues & ODE Systems",
        matlab_code=(
            "L = chebop(0, pi);\n"
            "L.op = @(x, u) -diff(u, 2) + 2*diff(u);\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "d = sort(real(eigs(L, 4)));\n"
            "out = d(1:4);"
        ),
    ),
    AppendixBExample(
        ex_id="ex081",
        title="Fourth-order vibrating clamped beam eigenvalues",
        category="6. Eigenvalues & ODE Systems",
        matlab_code=(
            "L = chebop(0, 1);\n"
            "L.op = @(x, u) diff(u, 4);\n"
            "L.lbc = [0; 0]; L.rbc = [0; 0];\n"
            "d = sort(real(eigs(L, 3)));\n"
            "out = d(1:3);"
        ),
        rtol=5e-4,
        atol=5e-4,
    ),
    AppendixBExample(
        ex_id="ex082",
        title="Davies complex harmonic oscillator eigenvalues",
        category="6. Eigenvalues & ODE Systems",
        matlab_code=(
            "L = chebop(-5, 5);\n"
            "L.op = @(x, u) -diff(u, 2) + 1i*x.^2.*u;\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "d = eigs(L, 4, 'SM');\n"
            "[~, idx] = sort(abs(d));\n"
            "d = d(idx);\n"
            "out = [real(d(1:3)); imag(d(1:3))];"
        ),
        rtol=1e-5,
        atol=1e-5,
    ),
    AppendixBExample(
        ex_id="ex083",
        title="Generalized eigenvalue problem: -u'' = lam*(1+x^2)*u",
        category="6. Eigenvalues & ODE Systems",
        matlab_code=(
            "A = chebop(-1, 1); A.op = @(x, u) -diff(u, 2); A.lbc = 0; A.rbc = 0;\n"
            "B = chebop(-1, 1); B.op = @(x, u) (1 + x.^2).*u;\n"
            "d = sort(real(eigs(A, B, 4)));\n"
            "out = d(1:4);"
        ),
    ),
    AppendixBExample(
        ex_id="ex084",
        title="Orr-Sommerfeld hydrodynamic stability leading eigenvalue (Re=100)",
        category="6. Eigenvalues & ODE Systems",
        matlab_code=(
            "Re = 100;\n"
            "A = chebop(-1, 1);\n"
            "A.op = @(x, u) (diff(u, 4) - 2*diff(u, 2) + u)/Re "
            "- 2i*u - 1i*(1 - x.^2).*(diff(u, 2) - u);\n"
            "A.lbc = [0; 0]; A.rbc = [0; 0];\n"
            "B = chebop(-1, 1);\n"
            "B.op = @(x, u) diff(u, 2) - u;\n"
            "d = eigs(A, B, 4, 'LR');\n"
            "[~, idx] = sort(-real(d));\n"
            "out = [real(d(idx(1))), imag(d(idx(1)))];"
        ),
        rtol=1e-5,
        atol=1e-5,
    ),
    AppendixBExample(
        ex_id="ex085",
        title="Quantumstates Schrodinger helper on harmonic potential",
        category="6. Eigenvalues & ODE Systems",
        matlab_code=(
            "x = chebfun('x', [-3, 3]);\n"
            "V = x.^2;\n"
            "D = quantumstates(V, 4, 0.2, 'noplot');\n"
            "out = sort(real(D));"
        ),
    ),
    AppendixBExample(
        ex_id="ex086",
        title="Coupled 2-variable linear BVP system",
        category="6. Eigenvalues & ODE Systems",
        matlab_code=(
            "L = chebop(0, 1);\n"
            "L.op = @(x, u, v) [diff(u, 2) - v; diff(v, 2) + u];\n"
            "L.lbc = @(u, v) [u - 1; v];\n"
            "L.rbc = @(u, v) [u; v - 1];\n"
            "[u, v] = L \\ [0; 0];\n"
            "out = [u(0.5), v(0.5), sum(u), sum(v)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex087",
        title="Coupled 2-variable system with coupled BCs",
        category="6. Eigenvalues & ODE Systems",
        matlab_code=(
            "L = chebop(0, 1);\n"
            "L.op = @(x, u, v) [diff(u) + v; diff(v) - u];\n"
            "L.bc = @(x, u, v) [u(0) + v(1) - 1; v(0) - u(1)];\n"
            "[u, v] = L \\ [0; 0];\n"
            "out = [u(0), u(0.5), v(0), v(0.5)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex088",
        title="Coupled nonlinear 2-variable BVP system",
        category="6. Eigenvalues & ODE Systems",
        matlab_code=(
            "N = chebop(0, 1);\n"
            "N.op = @(x, u, v) [diff(u, 2) - u.*v; diff(v, 2) - u.^2 - v];\n"
            "N.lbc = @(u, v) [u - 1; v - 1];\n"
            "N.rbc = @(u, v) [u; v];\n"
            "[u, v] = N \\ [0; 0];\n"
            "out = [u(0.5), v(0.5), norm(u), norm(v)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex089",
        title="Coupled 2-variable linear BVP via ultraS",
        category="6. Eigenvalues & ODE Systems",
        matlab_code=(
            "p = cheboppref(); p.discretization = @ultraS;\n"
            "L = chebop(-1, 1);\n"
            "L.op = @(x, u, v) [diff(u, 2) + x.*v; diff(v, 2) - u];\n"
            "L.lbc = @(u, v) [u - 1; v];\n"
            "L.rbc = @(u, v) [u; v - 1];\n"
            "uv = solvebvp(L, [0; 0], p);\n"
            "u = uv{1}; v = uv{2};\n"
            "out = [u(0), v(0), sum(u), sum(v)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex090",
        title="Parameter-dependent nonlinear BVP (unknown scalar parameter)",
        category="6. Eigenvalues & ODE Systems",
        matlab_code=(
            "N = chebop(0, 1);\n"
            "N.op = @(x, u, p) diff(u, 2) + p.*u;\n"
            "N.lbc = @(u, p) u;\n"
            "N.rbc = @(u, p) u;\n"
            "N.bc = @(x, u, p) [sum(u) - 1];\n"
            "x = chebfun('x', [0, 1]);\n"
            "N.init = [sin(pi*x); chebfun(9, [0, 1])];\n"
            "[u, p_sol] = N \\ 0;\n"
            "out = [u(0.5), p_sol(0.5)];"
        ),
        rtol=1e-5,
        atol=1e-5,
    ),

    # =========================================================================
    # 7. Singularities, Constraints, Integro-Diff & Unbounded (10 examples: ex091 - ex100)
    # =========================================================================
    AppendixBExample(
        ex_id="ex091",
        title="Integral constraint BVP: u'' - u = 0, u(0)=1, sum(u)=2",
        category="7. Singularities, Constraints & Unbounded",
        matlab_code=(
            "L = chebop(0, 1);\n"
            "L.op = @(x, u) diff(u, 2) - u;\n"
            "L.lbc = 1;\n"
            "L.bc = @(x, u) sum(u) - 2;\n"
            "u = L \\ 0;\n"
            "out = [u(0), u(0.5), u(1), sum(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex092",
        title="Interior point condition: u'' + u = 0, u(0)=1, u(0.5)=2",
        category="7. Singularities, Constraints & Unbounded",
        matlab_code=(
            "L = chebop(0, 1);\n"
            "L.op = @(x, u) diff(u, 2) + u;\n"
            "L.bc = @(x, u) [u(0) - 1; u(0.5) - 2];\n"
            "u = L \\ 0;\n"
            "out = [u(0), u(0.5), u(1)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex093",
        title="Integral boundary condition + nonlinear ODE",
        category="7. Singularities, Constraints & Unbounded",
        matlab_code=(
            "N = chebop(0, 1);\n"
            "N.op = @(x, u) diff(u, 2) - u.^2;\n"
            "N.lbc = 0;\n"
            "N.bc = @(x, u) sum(u) - 1;\n"
            "u = N \\ 0;\n"
            "out = [u(0.5), u(1), sum(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex094",
        title="Volterra integro-differential equation: u' + cumsum(u) = 1",
        category="7. Singularities, Constraints & Unbounded",
        matlab_code=(
            "L = chebop(0, 2);\n"
            "L.op = @(x, u) diff(u) + cumsum(u);\n"
            "L.lbc = 0;\n"
            "p = cheboppref(); p.ivpSolver = @chebcolloc2;\n"
            "u = mldivide(L, 1, p);\n"
            "out = [u(0.5), u(1), u(2)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex095",
        title="Fredholm integral equation of 2nd kind: u + fred(K, u) = f",
        category="7. Singularities, Constraints & Unbounded",
        matlab_code=(
            "L = chebop(0, 1);\n"
            "L.op = @(x, u) u + fred(@(x, y) exp(x.*y), u);\n"
            "x = chebfun('x', [0, 1]);\n"
            "u = L \\ (1 + x);\n"
            "out = [u(0), u(0.5), u(1), sum(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex096",
        title="Fredholm integro-differential BVP: u'' - u + sum(u) = 1",
        category="7. Singularities, Constraints & Unbounded",
        matlab_code=(
            "L = chebop(0, 1);\n"
            "L.op = @(x, u) diff(u, 2) - u + sum(u);\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "u = L \\ 1;\n"
            "out = [u(0.25), u(0.5), sum(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex097",
        title="Heat equation semigroup evolution via expm(L, t, u0)",
        category="7. Singularities, Constraints & Unbounded",
        matlab_code=(
            "L = chebop(0, pi);\n"
            "L.op = @(x, u) diff(u, 2);\n"
            "L.lbc = 0; L.rbc = 0;\n"
            "x = chebfun('x', [0, pi]);\n"
            "u0 = sin(x) + 0.5*sin(2*x);\n"
            "u = expm(L, 0.5, u0);\n"
            "out = [u(pi/4), u(pi/2), norm(u)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex098",
        title="Singularity (blowup='on'): tan(x) poles on [0, 2]",
        category="7. Singularities, Constraints & Unbounded",
        matlab_code=(
            "f = chebfun(@(x) 1./(x - 1), [0, 1, 2], 'blowup', 'on', 'exps', [0, -1, -1, 0]);\n"
            "out = [f(0.5), f(1.5), feval(diff(f), 0.5)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex099",
        title="Fractional endpoint singularity (singfun): 1/sqrt(1-x^2)",
        category="7. Singularities, Constraints & Unbounded",
        matlab_code=(
            "f = chebfun(@(x) 1./sqrt(1 - x.^2), [-1, 1], 'exps', [-0.5, -0.5]);\n"
            "out = [f(0), f(0.5), sum(f)];"
        ),
    ),
    AppendixBExample(
        ex_id="ex100",
        title="Unbounded domain [0, inf] integration & calculus (unbndfun)",
        category="7. Singularities, Constraints & Unbounded",
        matlab_code=(
            "f = chebfun(@(x) exp(-x).*cos(x), [0, inf]);\n"
            "df = diff(f);\n"
            "out = [f(0), f(1), sum(f), df(0)];"
        ),
    ),
)
