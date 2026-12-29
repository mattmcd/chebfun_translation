# Chebfun Python-vs-MATLAB Parity Scoreboard (chebfun_m10)

**Overall Pure-Python Test Files Passing:** **120 / 145 (82.8%)**  
**Subtests Passing (across completed files):** **766 / 771**

## Per-Suite Summary

| Suite | Python Pass | Pass Rate | Numerical Mismatch | Missing Builtin | Runtime Error | Compile Error |
|---|---:|---:|---:|---:|---:|---:|
| `chebfun2` | 61 / 75 | 81.3% | 3 | 3 | 8 | 0 |
| `chebfun2v` | 35 / 40 | 87.5% | 1 | 2 | 2 | 0 |
| `chebop2` | 24 / 30 | 80.0% | 1 | 3 | 2 | 0 |

## Remaining Failures by Category

### `numerical_mismatch` (5)

- `chebfun2/test_contour`: 0/1 subtests passed (failed indices: `[1]`)
- `chebfun2/test_contour3`: 0/1 subtests passed (failed indices: `[1]`)
- `chebfun2/test_surf`: 0/1 subtests passed (failed indices: `[1]`)
- `chebfun2v/test_plotting`: 0/1 subtests passed (failed indices: `[1]`)
- `chebop2/test_squarewaveequation`: 2/3 subtests passed (failed indices: `[1]`)

### `missing_builtin` (8)

- `chebfun2/test_eig`: `NameError: name 'cheb' is not defined @ test_eig.py:21`
- `chebfun2/test_plotting`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'surf' @ test_plotting.py:20`
- `chebfun2/test_subsref`: `NameError: name 'chebfun3v' is not defined @ test_subsref.py:56`
- `chebfun2v/test_compose`: `NameError: name 'chebfun3' is not defined @ test_compose.py:36`
- `chebfun2v/test_subsref`: `NameError: name 'chebfun3' is not defined @ test_subsref.py:41`
- `chebop2/test_advectionDiffusion1`: `NameError: name 'chebdouble' is not defined @ pdeSolve.py:588`
- `chebop2/test_advectionDiffusion2`: `NameError: name 'chebdouble' is not defined @ pdeSolve.py:588`
- `chebop2/test_heatequation`: `NameError: name 'chebdouble' is not defined @ pdeSolve.py:588`

### `runtime_error` (12)

- `chebfun2/test_constructor2`: `numpy._core._exceptions._UFuncNoLoopError: ufunc 'multiply' did not contain a loop with signature matching types (dtype('complex128'), dtype('<U1')) -> None @ array.py:1478`
- `chebfun2/test_gradys_function1`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun2/test_gradys_function2`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun2/test_guide`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun2/test_integralEqns`: `AttributeError: No MATLAB method or function 'fred' found for arguments @ context.py:407`
- `chebfun2/test_optimization`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun2/test_roots`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun2/test_roots_syntax`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun2v/test_roots_slow`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun2v/test_roots_syntax`: `IndexError: Indices out of bounds for dimension size 4 @ array.py:381`
- `chebop2/test_battery`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebop2/test_domain`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`

## Full Test Matrix

| Test | Python Status | Python Subtests | Python Time |
|---|---|---:|---:|
| `chebfun2/test_CLA` | `pass` | 8/8 | 0.675s |
| `chebfun2/test_abs` | `pass` | 4/4 | 1.100s |
| `chebfun2/test_battery` | `pass` | 61/61 | 8.352s |
| `chebfun2/test_biharm` | `pass` | 1/1 | 0.112s |
| `chebfun2/test_cdr` | `pass` | 3/3 | 0.385s |
| `chebfun2/test_chebcoeffs2` | `pass` | 3/3 | 0.079s |
| `chebfun2/test_chebpolyval2` | `pass` | 3/3 | 0.071s |
| `chebfun2/test_chebpts2` | `pass` | 6/6 | 0.002s |
| `chebfun2/test_chol` | `pass` | 9/9 | 0.218s |
| `chebfun2/test_coefficients` | `pass` | 3/3 | 0.078s |
| `chebfun2/test_complex` | `pass` | 2/2 | 0.163s |
| `chebfun2/test_composition_operators` | `pass` | 16/16 | 4.194s |
| `chebfun2/test_conj` | `pass` | 3/3 | 0.487s |
| `chebfun2/test_constructor` | `pass` | 13/13 | 4.179s |
| `chebfun2/test_constructor2` | `runtime_error` | - | 29.766s |
| `chebfun2/test_contour` | `numerical_mismatch` | 0/1 | 0.043s |
| `chebfun2/test_contour3` | `numerical_mismatch` | 0/1 | 0.042s |
| `chebfun2/test_ctorsyntax` | `pass` | 6/6 | 0.271s |
| `chebfun2/test_cumsum` | `pass` | 10/10 | 1.542s |
| `chebfun2/test_diag` | `pass` | 8/8 | 0.471s |
| `chebfun2/test_diff` | `pass` | 20/20 | 1.253s |
| `chebfun2/test_divide` | `pass` | 4/4 | 0.160s |
| `chebfun2/test_eig` | `missing_builtin` | - | 0.001s |
| `chebfun2/test_emptyObjects` | `pass` | 1/1 | 0.002s |
| `chebfun2/test_end` | `pass` | 3/3 | 0.043s |
| `chebfun2/test_equiOption` | `pass` | 4/4 | 5.549s |
| `chebfun2/test_feval` | `pass` | 24/24 | 0.516s |
| `chebfun2/test_fevalm` | `pass` | 4/4 | 0.099s |
| `chebfun2/test_gradys_function1` | `runtime_error` | - | 30.009s |
| `chebfun2/test_gradys_function2` | `runtime_error` | - | 30.003s |
| `chebfun2/test_guide` | `runtime_error` | - | 30.008s |
| `chebfun2/test_imag` | `pass` | 2/2 | 0.185s |
| `chebfun2/test_integral` | `pass` | 4/4 | 0.302s |
| `chebfun2/test_integral2` | `pass` | 3/3 | 0.071s |
| `chebfun2/test_integralEqns` | `runtime_error` | - | 0.441s |
| `chebfun2/test_interpaccuracy` | `pass` | 5/5 | 3.346s |
| `chebfun2/test_isPeriodicTech` | `pass` | 3/3 | 0.093s |
| `chebfun2/test_isequal` | `pass` | 2/2 | 0.097s |
| `chebfun2/test_lu` | `pass` | 6/6 | 0.219s |
| `chebfun2/test_max` | `pass` | 8/8 | 0.442s |
| `chebfun2/test_mean` | `pass` | 4/4 | 0.179s |
| `chebfun2/test_min` | `pass` | 8/8 | 0.408s |
| `chebfun2/test_minandmax2est` | `pass` | 1/1 | 0.021s |
| `chebfun2/test_minus` | `pass` | 3/3 | 0.790s |
| `chebfun2/test_mixed_tech` | `pass` | 23/23 | 8.680s |
| `chebfun2/test_norm` | `pass` | 8/8 | 0.612s |
| `chebfun2/test_ode45` | `pass` | 2/2 | 0.874s |
| `chebfun2/test_optimization` | `runtime_error` | - | 30.007s |
| `chebfun2/test_padua` | `pass` | 3/3 | 0.061s |
| `chebfun2/test_plotting` | `missing_builtin` | - | 0.640s |
| `chebfun2/test_plus` | `pass` | 8/8 | 0.914s |
| `chebfun2/test_poisson` | `pass` | 9/9 | 29.335s |
| `chebfun2/test_poldec` | `pass` | 2/2 | 0.119s |
| `chebfun2/test_qr` | `pass` | 17/17 | 0.367s |
| `chebfun2/test_rank` | `pass` | 6/6 | 13.529s |
| `chebfun2/test_repeatedArithmetic` | `pass` | 4/4 | 5.148s |
| `chebfun2/test_restriction` | `pass` | 4/4 | 0.240s |
| `chebfun2/test_roots` | `runtime_error` | - | 30.008s |
| `chebfun2/test_roots_syntax` | `runtime_error` | - | 30.008s |
| `chebfun2/test_scl` | `pass` | 3/3 | 0.188s |
| `chebfun2/test_squeeze` | `pass` | 3/3 | 0.164s |
| `chebfun2/test_std` | `pass` | 3/3 | 0.468s |
| `chebfun2/test_subsref` | `missing_builtin` | - | 1.181s |
| `chebfun2/test_sum` | `pass` | 7/7 | 0.107s |
| `chebfun2/test_sumdisk` | `pass` | 36/36 | 10.746s |
| `chebfun2/test_surf` | `numerical_mismatch` | 0/1 | 0.100s |
| `chebfun2/test_techs` | `pass` | 3/3 | 0.127s |
| `chebfun2/test_times` | `pass` | 10/10 | 1.947s |
| `chebfun2/test_transpose` | `pass` | 7/7 | 0.916s |
| `chebfun2/test_trig` | `pass` | 14/14 | 1.884s |
| `chebfun2/test_uminus` | `pass` | 3/3 | 0.657s |
| `chebfun2/test_uplus` | `pass` | 3/3 | 0.345s |
| `chebfun2/test_vectoriseFlag` | `pass` | 6/6 | 1.308s |
| `chebfun2/test_vertcat` | `pass` | 4/4 | 0.269s |
| `chebfun2/test_zerofunction` | `pass` | 6/6 | 0.207s |
| `chebfun2v/test_arithmetic` | `pass` | 3/3 | 0.561s |
| `chebfun2v/test_coeffs_vals` | `pass` | 1/1 | 1.176s |
| `chebfun2v/test_compose` | `missing_builtin` | - | 0.915s |
| `chebfun2v/test_conj` | `pass` | 3/3 | 1.273s |
| `chebfun2v/test_constructor` | `pass` | 10/10 | 3.367s |
| `chebfun2v/test_constructor2` | `pass` | 6/6 | 2.770s |
| `chebfun2v/test_cross` | `pass` | 2/2 | 0.602s |
| `chebfun2v/test_curl` | `pass` | 3/3 | 0.250s |
| `chebfun2v/test_divergence` | `pass` | 3/3 | 0.410s |
| `chebfun2v/test_divgrad` | `pass` | 1/1 | 0.126s |
| `chebfun2v/test_dot` | `pass` | 2/2 | 0.776s |
| `chebfun2v/test_empty` | `pass` | 1/1 | 0.001s |
| `chebfun2v/test_imag` | `pass` | 3/3 | 0.956s |
| `chebfun2v/test_integral` | `pass` | 2/2 | 0.220s |
| `chebfun2v/test_isPeriodicTech` | `pass` | 3/3 | 0.103s |
| `chebfun2v/test_isreal` | `pass` | 3/3 | 0.202s |
| `chebfun2v/test_jacobian` | `pass` | 1/1 | 0.127s |
| `chebfun2v/test_laplacian` | `pass` | 3/3 | 0.307s |
| `chebfun2v/test_minandmax2est` | `pass` | 6/6 | 0.143s |
| `chebfun2v/test_plotting` | `numerical_mismatch` | 0/1 | 0.122s |
| `chebfun2v/test_real` | `pass` | 3/3 | 0.839s |
| `chebfun2v/test_roots01` | `pass` | 9/9 | 9.011s |
| `chebfun2v/test_roots02` | `pass` | 6/6 | 11.306s |
| `chebfun2v/test_roots03` | `pass` | 6/6 | 3.660s |
| `chebfun2v/test_roots04` | `pass` | 4/4 | 6.561s |
| `chebfun2v/test_roots05` | `pass` | 2/2 | 16.981s |
| `chebfun2v/test_roots06` | `pass` | 8/8 | 3.016s |
| `chebfun2v/test_roots07` | `pass` | 6/6 | 4.885s |
| `chebfun2v/test_roots08` | `pass` | 4/4 | 21.396s |
| `chebfun2v/test_roots09` | `pass` | 4/4 | 4.356s |
| `chebfun2v/test_roots10` | `pass` | 2/2 | 5.341s |
| `chebfun2v/test_roots_slow` | `runtime_error` | - | 30.009s |
| `chebfun2v/test_roots_syntax` | `runtime_error` | - | 4.844s |
| `chebfun2v/test_size` | `pass` | 8/8 | 0.112s |
| `chebfun2v/test_subsref` | `missing_builtin` | - | 0.800s |
| `chebfun2v/test_syntax` | `pass` | 6/6 | 1.260s |
| `chebfun2v/test_threecomponents` | `pass` | 22/22 | 3.436s |
| `chebfun2v/test_times` | `pass` | 10/10 | 1.008s |
| `chebfun2v/test_twocomponents` | `pass` | 19/19 | 1.292s |
| `chebfun2v/test_vertcat` | `pass` | 14/14 | 0.662s |
| `chebop2/test_BartelsStewart` | `pass` | 4/4 | 0.590s |
| `chebop2/test_adaptivity` | `pass` | 10/10 | 4.874s |
| `chebop2/test_adtest` | `pass` | 9/9 | 1.240s |
| `chebop2/test_advectionDiffusion1` | `missing_builtin` | - | 1.497s |
| `chebop2/test_advectionDiffusion2` | `missing_builtin` | - | 0.769s |
| `chebop2/test_backwardsWaveEquation` | `pass` | 1/1 | 0.957s |
| `chebop2/test_basicArithmetic` | `pass` | 3/3 | 1.653s |
| `chebop2/test_battery` | `runtime_error` | - | 30.006s |
| `chebop2/test_bc` | `pass` | 1/1 | 6.861s |
| `chebop2/test_construction` | `pass` | 4/4 | 2.769s |
| `chebop2/test_domain` | `runtime_error` | - | 30.003s |
| `chebop2/test_eulerTricomi` | `pass` | 9/9 | 5.820s |
| `chebop2/test_generalVariableCoefficients` | `pass` | 6/6 | 8.801s |
| `chebop2/test_heatequation` | `missing_builtin` | - | 4.324s |
| `chebop2/test_helmholtz` | `pass` | 4/4 | 5.625s |
| `chebop2/test_linearKDV` | `pass` | 4/4 | 5.140s |
| `chebop2/test_linearSchrodinger` | `pass` | 1/1 | 0.001s |
| `chebop2/test_neumann` | `pass` | 6/6 | 1.411s |
| `chebop2/test_plus` | `pass` | 3/3 | 0.114s |
| `chebop2/test_rhs` | `pass` | 3/3 | 12.723s |
| `chebop2/test_rhs2` | `pass` | 3/3 | 20.282s |
| `chebop2/test_schrodinger` | `pass` | 3/3 | 1.906s |
| `chebop2/test_separableFormat` | `pass` | 12/12 | 12.074s |
| `chebop2/test_squarewaveequation` | `numerical_mismatch` | 2/3 | 2.975s |
| `chebop2/test_subsref` | `pass` | 9/9 | 1.234s |
| `chebop2/test_transport` | `pass` | 5/5 | 2.261s |
| `chebop2/test_univariate` | `pass` | 4/4 | 0.733s |
| `chebop2/test_waveequation` | `pass` | 5/5 | 5.016s |
| `chebop2/test_weakcornersingularities` | `pass` | 2/2 | 6.704s |
| `chebop2/test_withoutAD` | `pass` | 2/2 | 6.055s |
