# *Exploring ODEs* Appendix B ('100 More Examples') Benchmark Scoreboard

**Overall MATLAB R2026a Parity Passing:** **100 / 100 (100.0%)**

All 100 examples are authored as self-contained MATLAB/Chebfun snippets compiled through the full `matlab-antlr -> matlab-ir -> matlab-backends` pipeline and executed on our pure-Python NumPy/SciPy runtime (`chebfun_target.translated.*`).

## Per-Category Summary

| Category | Parity Pass | Pass Rate | Python OK | Mismatch | Python Fail | MATLAB Fail |
|---|---:|---:|---:|---:|---:|---:|
| 1. Linear BVPs & Boundary Layers | 18 / 18 | 100.0% | 18 | 0 | 0 | 0 |
| 2. Piecewise, Jumps & Impulses | 12 / 12 | 100.0% | 12 | 0 | 0 | 0 |
| 3. Periodic BVPs & Mathieu | 10 / 10 | 100.0% | 10 | 0 | 0 | 0 |
| 4. Nonlinear BVPs | 20 / 20 | 100.0% | 20 | 0 | 0 | 0 |
| 5. IVPs & FVPs (treeVar) | 16 / 16 | 100.0% | 16 | 0 | 0 | 0 |
| 6. Eigenvalues & ODE Systems | 14 / 14 | 100.0% | 14 | 0 | 0 | 0 |
| 7. Singularities, Constraints & Unbounded | 10 / 10 | 100.0% | 10 | 0 | 0 | 0 |

## Full 100-Example Matrix

| ID | Category | Title | Parity | Max Abs Err | Max Rel Err | Py Time | ML Time | Note |
|---|---|---|---|---:|---:|---:|---:|---|
| `ex001` | 1. Linear BVPs & Boundary Layers | Constant-coeff Helmholtz BVP: u'' - u = 0 | `pass` | 2.89e-15 | 9.04e-15 | 0.20s | 0.68s |  |
| `ex002` | 1. Linear BVPs & Boundary Layers | Advection-diffusion boundary layer (eps=0.02) | `pass` | 3.11e-15 | 3.58e-15 | 0.23s | 0.14s |  |
| `ex003` | 1. Linear BVPs & Boundary Layers | Steep boundary layer via ultraS (eps=0.002) | `pass` | 1.11e-16 | 2.23e-16 | 0.44s | 0.33s |  |
| `ex004` | 1. Linear BVPs & Boundary Layers | Airy turning-point BVP (eps=0.01) | `pass` | 1.69e-14 | 2.64e-13 | 0.24s | 0.12s |  |
| `ex005` | 1. Linear BVPs & Boundary Layers | Driven harmonic oscillator: u'' + 10u = sin(2x) | `pass` | 2.78e-16 | 1.83e-15 | 0.23s | 0.14s |  |
| `ex006` | 1. Linear BVPs & Boundary Layers | Neumann-Dirichlet steady heat equation | `pass` | 5.82e-14 | 7.64e-14 | 0.20s | 0.08s |  |
| `ex007` | 1. Linear BVPs & Boundary Layers | Robin boundary conditions on [0, 1] | `pass` | 1.20e-14 | 4.28e-14 | 0.12s | 0.08s |  |
| `ex008` | 1. Linear BVPs & Boundary Layers | Fourth-order clamped Euler-Bernoulli beam | `pass` | 2.06e-14 | 7.91e-12 | 0.12s | 0.10s |  |
| `ex009` | 1. Linear BVPs & Boundary Layers | Fourth-order simply-supported beam on [0, pi] | `pass` | 8.77e-12 | 8.80e-12 | 0.16s | 0.13s |  |
| `ex010` | 1. Linear BVPs & Boundary Layers | Linear interior layer: eps*u'' + x*u' = 0 | `pass` | 2.43e-14 | 9.28e+00 | 0.23s | 0.14s |  |
| `ex011` | 1. Linear BVPs & Boundary Layers | Two-layer turning point: eps*u'' - x*u' - u = 0 | `pass` | 4.61e-14 | 3.42e-04 | 0.23s | 0.16s |  |
| `ex012` | 1. Linear BVPs & Boundary Layers | Euler-Cauchy equidimensional BVP on [1, 3] | `pass` | 2.58e-14 | 1.72e-14 | 0.15s | 0.09s |  |
| `ex013` | 1. Linear BVPs & Boundary Layers | Bessel-type variable-coeff BVP on [1, 5] | `pass` | 6.08e-14 | 2.31e-13 | 0.26s | 0.11s |  |
| `ex014` | 1. Linear BVPs & Boundary Layers | Third-order linear BVP with mixed BCs | `pass` | 1.70e-12 | 3.52e-12 | 0.13s | 0.06s |  |
| `ex015` | 1. Linear BVPs & Boundary Layers | Self-adjoint Sturm-Liouville BVP: ((1+x^2)u')' - u = exp(x) | `pass` | 1.55e-15 | 5.37e-15 | 0.20s | 0.09s |  |
| `ex016` | 1. Linear BVPs & Boundary Layers | High-frequency oscillatory Helmholtz (k=20) via ultraS | `pass` | 1.22e-15 | 1.71e-15 | 0.19s | 0.12s |  |
| `ex017` | 1. Linear BVPs & Boundary Layers | Complex-valued Schrödinger scattering BVP | `pass` | 7.00e-12 | 3.02e-13 | 0.13s | 0.08s |  |
| `ex018` | 1. Linear BVPs & Boundary Layers | First-kind collocation (chebcolloc1) BVP | `pass` | 1.42e-14 | 8.86e-15 | 0.13s | 0.13s |  |
| `ex019` | 2. Piecewise, Jumps & Impulses | Piecewise constant forcing with breakpoint at 0 | `pass` | 1.45e-15 | 1.45e+00 | 21.48s | 1.23s |  |
| `ex020` | 2. Piecewise, Jumps & Impulses | Discontinuous reaction coefficient on [-1, 0, 1] | `pass` | 9.44e-15 | 5.60e-14 | 0.15s | 0.12s |  |
| `ex021` | 2. Piecewise, Jumps & Impulses | Absolute-value forcing via splitting='on' | `pass` | 1.34e-14 | 1.18e-13 | 0.19s | 0.14s |  |
| `ex022` | 2. Piecewise, Jumps & Impulses | Piecewise diffusion coefficient jump via ultraS | `pass` | 1.55e-14 | 4.60e-14 | 0.23s | 0.17s |  |
| `ex023` | 2. Piecewise, Jumps & Impulses | Jump condition in solution at interior point x=0 | `pass` | 6.88e-14 | 1.38e-13 | 0.17s | 0.15s |  |
| `ex024` | 2. Piecewise, Jumps & Impulses | Derivative jump (Green's function) at x=0 | `pass` | 3.44e-14 | 9.02e-14 | 0.15s | 0.12s |  |
| `ex025` | 2. Piecewise, Jumps & Impulses | Multi-breakpoint domain [-2, -1, 0, 1, 2] BVP | `pass` | 9.05e-13 | 7.82e-13 | 0.22s | 0.08s |  |
| `ex026` | 2. Piecewise, Jumps & Impulses | Sawtooth piecewise-linear forcing BVP | `pass` | 1.86e-14 | 6.94e-14 | 0.23s | 0.10s |  |
| `ex027` | 2. Piecewise, Jumps & Impulses | Piecewise step-function potential eigenvalue problem | `pass` | 7.59e-10 | 1.65e-10 | 1.10s | 0.28s |  |
| `ex028` | 2. Piecewise, Jumps & Impulses | Dirac delta impulse via deltafun derivative of heaviside | `pass` | 5.68e-10 | 1.89e-10 | 11.88s | 0.10s |  |
| `ex029` | 2. Piecewise, Jumps & Impulses | Convolution with shifted Dirac delta | `pass` | 1.14e-10 | 1.72e-10 | 11.78s | 0.09s |  |
| `ex030` | 2. Piecewise, Jumps & Impulses | Piecewise nonlinear BVP with discontinuous forcing | `pass` | 8.66e-15 | 8.66e+00 | 0.57s | 0.31s |  |
| `ex031` | 3. Periodic BVPs & Mathieu | Periodic Helmholtz BVP: u'' - u = cos(3x) | `pass` | 2.36e-16 | 2.36e-15 | 0.30s | 0.23s |  |
| `ex032` | 3. Periodic BVPs & Mathieu | Periodic advection-diffusion: 0.1*u'' + u' - u = exp(sin(x)) | `pass` | 4.53e-14 | 5.69e-15 | 0.29s | 0.22s |  |
| `ex033` | 3. Periodic BVPs & Mathieu | Periodic variable-coeff BVP: u'' - (2+cos(x))u = sin(2x) | `pass` | 4.04e-15 | 1.07e+00 | 0.29s | 0.14s |  |
| `ex034` | 3. Periodic BVPs & Mathieu | Periodic BVP via trigspec Fourier spectral method | `pass` | 2.91e-16 | 6.90e-15 | 0.33s | 0.15s |  |
| `ex035` | 3. Periodic BVPs & Mathieu | Mathieu eigenvalues (q = 2) on [-pi, pi] | `pass` | 2.16e-13 | 1.41e-13 | 5.31s | 0.69s |  |
| `ex036` | 3. Periodic BVPs & Mathieu | Periodic fourth-order Swift-Hohenberg linear operator | `pass` | 1.51e-10 | 6.03e-11 | 0.43s | 0.09s |  |
| `ex037` | 3. Periodic BVPs & Mathieu | Nonlinear periodic BVP: u'' - u - u^3 = cos(x) | `pass` | 1.51e-14 | 1.62e-01 | 0.85s | 0.26s |  |
| `ex038` | 3. Periodic BVPs & Mathieu | Nonlinear periodic pendulum forcing: u'' + sin(u) - 2u = cos(x) | `pass` | 2.12e-13 | 6.60e-13 | 0.89s | 0.20s |  |
| `ex039` | 3. Periodic BVPs & Mathieu | Periodic first-order operator: u' + 2u = sin(3x) | `pass` | 2.78e-16 | 1.11e-15 | 0.17s | 0.07s |  |
| `ex040` | 3. Periodic BVPs & Mathieu | Periodic Hill equation eigenvalues: -u'' + (2cos(2x)+cos(4x))u | `pass` | 3.60e-13 | 1.01e-11 | 5.25s | 0.50s |  |
| `ex041` | 4. Nonlinear BVPs | Bratu / Frank-Kamenetskii BVP (lambda=1) | `pass` | 1.39e-17 | 1.49e-16 | 0.41s | 0.18s |  |
| `ex042` | 4. Nonlinear BVPs | Bratu BVP (lambda=2, near fold) | `pass` | 1.11e-16 | 5.12e-16 | 0.41s | 0.10s |  |
| `ex043` | 4. Nonlinear BVPs | Bratu upper branch via non-zero initial guess | `pass` | 8.88e-16 | 2.17e-16 | 0.68s | 0.15s |  |
| `ex044` | 4. Nonlinear BVPs | Carrier nonlinear BVP (eps=0.05) | `pass` | 1.11e-15 | 1.23e-15 | 1.99s | 0.27s |  |
| `ex045` | 4. Nonlinear BVPs | Carrier BVP via ultraS spectral method (eps=0.05) | `pass` | 6.66e-16 | 6.49e-16 | 2.00s | 0.75s |  |
| `ex046` | 4. Nonlinear BVPs | Troesch nonlinear BVP (lambda=2) | `pass` | 1.11e-16 | 8.22e-16 | 0.55s | 0.16s |  |
| `ex047` | 4. Nonlinear BVPs | Nonlinear pendulum BVP on [0, 2] | `pass` | 2.22e-16 | 1.62e-16 | 0.43s | 0.13s |  |
| `ex048` | 4. Nonlinear BVPs | Steady Allen-Cahn BVP: 0.02*u'' + u - u^3 = 0 | `pass` | 6.33e-15 | 1.02e-02 | 0.60s | 0.13s |  |
| `ex049` | 4. Nonlinear BVPs | Nonlinear interior layer: 0.02*u'' + u*u' - u = 0 | `pass` | 0.00e+00 | 0.00e+00 | 0.11s | 0.04s |  |
| `ex050` | 4. Nonlinear BVPs | Steady Burgers equation: 0.05*u'' - u*u' = 0 | `pass` | 6.68e-09 | 9.61e-01 | 1.91s | 0.30s |  |
| `ex051` | 4. Nonlinear BVPs | Blasius boundary-layer 3rd-order nonlinear BVP | `pass` | 1.62e-14 | 4.88e-14 | 2.23s | 0.27s |  |
| `ex052` | 4. Nonlinear BVPs | Falkner-Skan wedge flow (beta = 0.5) | `pass` | 4.14e-13 | 4.46e-13 | 2.66s | 0.30s |  |
| `ex053` | 4. Nonlinear BVPs | Steady Fisher-KPP nonlinear reaction-diffusion BVP | `pass` | 0.00e+00 | 0.00e+00 | 0.72s | 0.11s |  |
| `ex054` | 4. Nonlinear BVPs | Painleve II BVP: u'' - x*u - 2*u^3 = 0 | `pass` | 1.11e-16 | 3.71e-16 | 0.66s | 0.09s |  |
| `ex055` | 4. Nonlinear BVPs | Emden-Fowler nonlinear BVP on [0.1, 1] | `pass` | 1.55e-15 | 3.18e-14 | 0.78s | 0.14s |  |
| `ex056` | 4. Nonlinear BVPs | Nonlinear diffusion: ((1 + u^2)*u')' = 0 | `pass` | 1.11e-16 | 1.72e-16 | 0.50s | 0.08s |  |
| `ex057` | 4. Nonlinear BVPs | Minimal surface catenoid BVP: (u'/sqrt(1+u'^2))' = 0 | `pass` | 1.11e-16 | 1.25e-16 | 0.46s | 0.06s |  |
| `ex058` | 4. Nonlinear BVPs | Nonlinear Robin boundary condition: u(1)^2 + u'(1) = 1 | `pass` | 1.67e-16 | 5.97e-16 | 3.63s | 0.42s |  |
| `ex059` | 4. Nonlinear BVPs | Duffing nonlinear BVP: u'' + u + 0.5*u^3 = cos(x) | `pass` | 3.88e-14 | 1.97e-13 | 0.86s | 0.10s |  |
| `ex060` | 4. Nonlinear BVPs | Nonlinear 4th-order beam on nonlinear foundation | `pass` | 4.16e-17 | 3.00e-15 | 0.47s | 0.07s |  |
| `ex061` | 5. IVPs & FVPs (treeVar) | Linear exponential decay IVP: u' + 2u = 0 | `pass` | 1.56e-11 | 1.59e-10 | 0.07s | 0.22s |  |
| `ex062` | 5. IVPs & FVPs (treeVar) | Harmonic oscillator 2nd-order IVP: u'' + 4u = 0 | `pass` | 3.08e-11 | 1.52e-10 | 0.08s | 0.14s |  |
| `ex063` | 5. IVPs & FVPs (treeVar) | Damped driven oscillator IVP | `pass` | 2.10e-11 | 2.37e-09 | 0.48s | 0.12s |  |
| `ex064` | 5. IVPs & FVPs (treeVar) | Nonlinear logistic growth IVP: u' - u*(1-u) = 0 | `pass` | 3.21e-11 | 9.54e-11 | 0.06s | 0.07s |  |
| `ex065` | 5. IVPs & FVPs (treeVar) | Nonlinear Riccati IVP: u' + u^2 = t | `pass` | 2.00e-12 | 1.60e-12 | 0.15s | 0.05s |  |
| `ex066` | 5. IVPs & FVPs (treeVar) | Van der Pol oscillator IVP (mu = 2) | `pass` | 8.83e-11 | 1.05e-10 | 0.43s | 0.08s |  |
| `ex067` | 5. IVPs & FVPs (treeVar) | Stiff Van der Pol oscillator via ode15s (mu = 15) | `pass` | 1.61e-09 | 1.15e-09 | 3.14s | 0.25s |  |
| `ex068` | 5. IVPs & FVPs (treeVar) | Nonlinear pendulum IVP on [0, 6] | `pass` | 1.19e-11 | 1.68e-11 | 0.09s | 0.07s |  |
| `ex069` | 5. IVPs & FVPs (treeVar) | Lorenz chaotic system IVP on [0, 5] | `pass` | 7.18e-09 | 1.50e-09 | 1.29s | 0.11s |  |
| `ex070` | 5. IVPs & FVPs (treeVar) | Lotka-Volterra predator-prey IVP system | `pass` | 9.36e-11 | 3.49e-11 | 0.22s | 0.08s |  |
| `ex071` | 5. IVPs & FVPs (treeVar) | SIR epidemic model IVP system | `pass` | 8.53e-11 | 1.72e-09 | 0.14s | 0.06s |  |
| `ex072` | 5. IVPs & FVPs (treeVar) | Rossler attractor 3-variable IVP system | `pass` | 2.06e-10 | 5.72e-09 | 0.22s | 0.06s |  |
| `ex073` | 5. IVPs & FVPs (treeVar) | Third-order scalar IVP: u''' + u = cos(t) | `pass` | 3.75e-11 | 7.53e-11 | 0.23s | 0.08s |  |
| `ex074` | 5. IVPs & FVPs (treeVar) | Airy IVP on [0, 4]: u'' - t*u = 0 | `pass` | 3.81e-10 | 3.33e-11 | 0.26s | 0.05s |  |
| `ex075` | 5. IVPs & FVPs (treeVar) | Final-value problem (FVP via rbc): u' - u = 0, u(2)=1 | `pass` | 1.41e-11 | 8.25e-11 | 0.05s | 0.05s |  |
| `ex076` | 5. IVPs & FVPs (treeVar) | Global spectral IVP solve via chebcolloc2 | `pass` | 1.15e-14 | 8.14e-14 | 0.10s | 0.09s |  |
| `ex077` | 6. Eigenvalues & ODE Systems | Sturm-Liouville eigenvalues: -u'' = lam*u on [0, pi] | `pass` | 2.23e-12 | 3.04e-13 | 0.44s | 0.11s |  |
| `ex078` | 6. Eigenvalues & ODE Systems | Quantum harmonic oscillator eigenvalues on [-5, 5] | `pass` | 3.02e-13 | 1.53e-13 | 0.66s | 0.10s |  |
| `ex079` | 6. Eigenvalues & ODE Systems | Double-well Schrodinger tunneling eigenvalues | `pass` | 2.24e-13 | 1.20e-13 | 0.72s | 0.08s |  |
| `ex080` | 6. Eigenvalues & ODE Systems | Advection-diffusion eigenvalues on [0, pi] | `pass` | 9.96e-12 | 1.56e-12 | 0.44s | 0.06s |  |
| `ex081` | 6. Eigenvalues & ODE Systems | Fourth-order vibrating clamped beam eigenvalues | `pass` | 2.36e+00 | 1.61e-04 | 0.42s | 0.07s |  |
| `ex082` | 6. Eigenvalues & ODE Systems | Davies complex harmonic oscillator eigenvalues | `pass` | 5.30e-13 | 1.50e-13 | 0.34s | 0.14s |  |
| `ex083` | 6. Eigenvalues & ODE Systems | Generalized eigenvalue problem: -u'' = lam*(1+x^2)*u | `pass` | 3.60e-12 | 6.55e-13 | 0.52s | 0.08s |  |
| `ex084` | 6. Eigenvalues & ODE Systems | Orr-Sommerfeld hydrodynamic stability leading eigenvalue (Re=100) | `pass` | 7.10e-09 | 1.94e-08 | 0.37s | 0.09s |  |
| `ex085` | 6. Eigenvalues & ODE Systems | Quantumstates Schrodinger helper on harmonic potential | `pass` | 3.55e-14 | 1.33e-13 | 0.36s | 0.10s |  |
| `ex086` | 6. Eigenvalues & ODE Systems | Coupled 2-variable linear BVP system | `pass` | 1.29e-14 | 3.00e-14 | 0.19s | 0.15s |  |
| `ex087` | 6. Eigenvalues & ODE Systems | Coupled 2-variable system with coupled BCs | `pass` | 5.00e-16 | 1.51e-15 | 0.19s | 0.11s |  |
| `ex088` | 6. Eigenvalues & ODE Systems | Coupled nonlinear 2-variable BVP system | `pass` | 1.11e-16 | 1.99e-16 | 0.81s | 0.21s |  |
| `ex089` | 6. Eigenvalues & ODE Systems | Coupled 2-variable linear BVP via ultraS | `pass` | 2.22e-16 | 3.64e-16 | 0.44s | 0.16s |  |
| `ex090` | 6. Eigenvalues & ODE Systems | Parameter-dependent nonlinear BVP (unknown scalar parameter) | `pass` | 1.78e-15 | 2.83e-16 | 0.49s | 0.25s |  |
| `ex091` | 7. Singularities, Constraints & Unbounded | Integral constraint BVP: u'' - u = 0, u(0)=1, sum(u)=2 | `pass` | 1.75e-14 | 9.14e-15 | 0.09s | 0.04s |  |
| `ex092` | 7. Singularities, Constraints & Unbounded | Interior point condition: u'' + u = 0, u(0)=1, u(0.5)=2 | `pass` | 8.26e-14 | 3.29e-14 | 0.09s | 0.03s |  |
| `ex093` | 7. Singularities, Constraints & Unbounded | Integral boundary condition + nonlinear ODE | `pass` | 4.44e-16 | 2.32e-16 | 0.34s | 0.07s |  |
| `ex094` | 7. Singularities, Constraints & Unbounded | Volterra integro-differential equation: u' + cumsum(u) = 1 | `pass` | 7.77e-16 | 9.24e-16 | 0.09s | 0.05s |  |
| `ex095` | 7. Singularities, Constraints & Unbounded | Fredholm integral equation of 2nd kind: u + fred(K, u) = f | `pass` | 2.22e-16 | 6.08e-16 | 0.65s | 0.28s |  |
| `ex096` | 7. Singularities, Constraints & Unbounded | Fredholm integro-differential BVP: u'' - u + sum(u) = 1 | `pass` | 1.29e-15 | 1.20e-14 | 0.09s | 0.03s |  |
| `ex097` | 7. Singularities, Constraints & Unbounded | Heat equation semigroup evolution via expm(L, t, u0) | `pass` | 3.00e-14 | 6.05e-14 | 0.11s | 0.08s |  |
| `ex098` | 7. Singularities, Constraints & Unbounded | Singularity (blowup='on'): tan(x) poles on [0, 2] | `pass` | 0.00e+00 | 0.00e+00 | 0.06s | 0.13s |  |
| `ex099` | 7. Singularities, Constraints & Unbounded | Fractional endpoint singularity (singfun): 1/sqrt(1-x^2) | `pass` | 4.44e-16 | 3.85e-16 | 0.03s | 0.07s |  |
| `ex100` | 7. Singularities, Constraints & Unbounded | Unbounded domain [0, inf] integration & calculus (unbndfun) | `pass` | 3.15e-14 | 3.15e-14 | 0.07s | 0.10s |  |
