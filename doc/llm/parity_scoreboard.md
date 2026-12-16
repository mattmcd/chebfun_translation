# Chebfun Python-vs-MATLAB Parity Scoreboard (Milestone 7)

**Overall Pure-Python Test Files Passing:** **280 / 375 (74.7%)**  
**Subtests Passing (across completed files):** **3766 / 3830**

## Per-Suite Summary

| Suite | Python Pass | Pass Rate | Numerical Mismatch | Missing Builtin | Runtime Error | Compile Error |
|---|---:|---:|---:|---:|---:|---:|
| `bndfun` | 12 / 14 | 85.7% | 2 | 0 | 0 | 0 |
| `chebfun` | 106 / 166 | 63.9% | 12 | 23 | 25 | 0 |
| `chebtech` | 52 / 55 | 94.5% | 3 | 0 | 0 | 0 |
| `chebtech1` | 6 / 6 | 100.0% | 0 | 0 | 0 | 0 |
| `chebtech2` | 6 / 6 | 100.0% | 0 | 0 | 0 | 0 |
| `classicfun` | 11 / 12 | 91.7% | 1 | 0 | 0 | 0 |
| `misc` | 28 / 52 | 53.8% | 6 | 15 | 3 | 0 |
| `trigtech` | 49 / 53 | 92.5% | 4 | 0 | 0 | 0 |
| `unbndfun` | 10 / 11 | 90.9% | 1 | 0 | 0 | 0 |

## Remaining Failures by Category

### `numerical_mismatch` (29)

- `chebtech/test_mtimes`: 22/24 subtests passed (failed indices: `[23, 24]`)
- `chebtech/test_qr`: 80/88 subtests passed (failed indices: `[81, 82, 83, 84, 85, 86, 87, 88]`)
- `chebtech/test_quadpts`: 17/18 subtests passed (failed indices: `[1]`)
- `trigtech/test_constructor`: 7/9 subtests passed (failed indices: `[4, 8]`)
- `trigtech/test_mtimes`: 13/14 subtests passed (failed indices: `[14]`)
- `trigtech/test_roots`: 6/7 subtests passed (failed indices: `[4]`)
- `trigtech/test_vals2coeffs`: 9/10 subtests passed (failed indices: `[10]`)
- `classicfun/test_mtimes`: 12/13 subtests passed (failed indices: `[12]`)
- `bndfun/test_innerProduct`: 11/12 subtests passed (failed indices: `[6]`)
- `bndfun/test_sum`: 11/12 subtests passed (failed indices: `[3]`)
- `unbndfun/test_diff`: 13/14 subtests passed (failed indices: `[11]`)
- `chebfun/test_abs`: 72/78 subtests passed (failed indices: `[12, 25, 38, 51, 64, 77]`)
- `chebfun/test_besselh`: 10/12 subtests passed (failed indices: `[5, 10]`)
- `chebfun/test_besselyk`: 14/16 subtests passed (failed indices: `[6, 12]`)
- `chebfun/test_changeTech`: 2/4 subtests passed (failed indices: `[1, 3]`)
- `chebfun/test_cumsum`: 26/30 subtests passed (failed indices: `[16, 17, 18, 19]`)
- `chebfun/test_fix`: 6/7 subtests passed (failed indices: `[7]`)
- `chebfun/test_idlt`: 4/7 subtests passed (failed indices: `[4, 5, 7]`)
- `chebfun/test_mldivide`: 8/9 subtests passed (failed indices: `[7]`)
- `chebfun/test_mrdivide`: 9/10 subtests passed (failed indices: `[6]`)
- `chebfun/test_nodots`: 6/7 subtests passed (failed indices: `[7]`)
- `chebfun/test_power`: 40/41 subtests passed (failed indices: `[23]`)
- `chebfun/test_trigcasting`: 13/22 subtests passed (failed indices: `[3, 4, 5, 6, 9, 10, 13, 18, 19]`)
- `misc/test_blowup`: 8/10 subtests passed (failed indices: `[7, 9]`)
- `misc/test_cheb2leg`: 10/12 subtests passed (failed indices: `[9, 11]`)
- `misc/test_leg2cheb`: 10/14 subtests passed (failed indices: `[9, 10, 13, 14]`)
- `misc/test_pswf`: 7/8 subtests passed (failed indices: `[8]`)
- `misc/test_randnfun`: 22/23 subtests passed (failed indices: `[2]`)
- `misc/test_ultrapts`: 39/40 subtests passed (failed indices: `[40]`)

### `missing_builtin` (38)

- `chebfun/test_bvp4c`: `NameError: name 'bvpinit' is not defined @ test_bvp4c.py:22`
- `chebfun/test_bvp5c`: `NameError: name 'bvpinit' is not defined @ test_bvp5c.py:22`
- `chebfun/test_comet`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_comet.py:22`
- `chebfun/test_comet3`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_comet3.py:25`
- `chebfun/test_compose_chebfuns`: `NameError: name 'cheb' is not defined @ test_compose_chebfuns.py:68`
- `chebfun/test_conv`: `NameError: name 'deltafun' is not defined @ dirac.py:93`
- `chebfun/test_deltaOps`: `NameError: name 'deltafun' is not defined @ dirac.py:93`
- `chebfun/test_diag`: `NameError: name 'operatorBlock' is not defined @ diag.py:14`
- `chebfun/test_get`: `NameError: name 'deltafun' is not defined @ dirac.py:93`
- `chebfun/test_gmres`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'gmres' @ test_gmres.py:26`
- `chebfun/test_horzcat`: `NameError: name 'chebmatrix' is not defined @ vertcat.py:26`
- `chebfun/test_ivp`: `NameError: name 'vdp1' is not defined @ test_ivp.py:17`
- `chebfun/test_join`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'join' @ test_join.py:27`
- `chebfun/test_kronOp`: `NameError: name 'operatorBlock' is not defined @ kron.py:40`
- `chebfun/test_mtimes`: `NameError: name 'chebfun2' is not defined @ mtimes.py:36`
- `chebfun/test_plot`: `NameError: name 'deltafun' is not defined @ dirac.py:93`
- `chebfun/test_plot_xylim`: `NameError: name 'figure' is not defined @ test_plot_xylim.py:20`
- `chebfun/test_plotcoeffs`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_plotcoeffs.py:25`
- `chebfun/test_removeDeltas`: `NameError: name 'deltafun' is not defined @ dirac.py:93`
- `chebfun/test_subsref`: `NameError: name 'chebfun2' is not defined @ test_subsref.py:94`
- `chebfun/test_ultracoeffs`: `NameError: name 'ultracoeffs' is not defined @ test_ultracoeffs.py:25`
- `chebfun/test_vertcat`: `NameError: name 'chebmatrix' is not defined @ vertcat.py:35`
- `chebfun/test_waterfall`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_waterfall.py:20`
- `misc/test_chebpoly`: `NameError: name 'ultraS' is not defined @ chebpoly.py:40`
- `misc/test_chebpolyvalm`: `NameError: name 'polyvalm' is not defined @ test_chebpolyvalm.py:26`
- `misc/test_chebvar`: `NameError: name 'x' is not defined @ test_chebvar.py:21`
- `misc/test_conformal`: `NameError: name 'conformal' is not defined @ test_conformal.py:27`
- `misc/test_conformal2`: `NameError: name 'conformal2' is not defined @ test_conformal2.py:27`
- `misc/test_fov`: `NameError: name 'fov' is not defined @ test_fov.py:20`
- `misc/test_gpr`: `NameError: name 'gpr' is not defined @ test_gpr.py:20`
- `misc/test_inufft`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'pcg' @ inufft.py:73`
- `misc/test_legpoly`: `NameError: name 'legendre' is not defined @ test_legpoly.py:22`
- `misc/test_pswfpts`: `NameError: name 'ultraS' is not defined @ pswfpts.py:85`
- `misc/test_randnfun2`: `NameError: name 'randnfun2' is not defined @ test_randnfun2.py:20`
- `misc/test_randnfundisk`: `NameError: name 'randnfundisk' is not defined @ test_randnfundisk.py:20`
- `misc/test_randnfunsphere`: `NameError: name 'randnfunsphere' is not defined @ test_randnfunsphere.py:20`
- `misc/test_scribble`: `NameError: name 'scribble' is not defined @ test_scribble.py:24`
- `misc/test_ultra2ultra`: `NameError: name 'ultracoeffs' is not defined @ test_ultra2ultra.py:25`

### `runtime_error` (28)

- `chebfun/test_atan2`: `matlab_runtime_numpy.context.MatlabError: Inputs ust be real. @ builtins.py:999`
- `chebfun/test_cf`: `ValueError: operands could not be broadcast together with shapes (0,0) (1,17) @ array.py:1056`
- `chebfun/test_chebcoeffs`: `AttributeError: No MATLAB method or function 'chebpoly' found for arguments @ context.py:300`
- `chebfun/test_chebpoly`: `matlab_runtime_numpy.context.MatlabError: The first argument must be a vector of nonnegative integers. @ builtins.py:999`
- `chebfun/test_compose_unary`: `_TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:28`
- `chebfun/test_constructor_inputs`: `AttributeError: No MATLAB method or function 'chebpoly' found for arguments @ context.py:300`
- `chebfun/test_ellipj`: `AttributeError: No MATLAB method or function 'ellipj' found for arguments @ context.py:300`
- `chebfun/test_ellipke`: `matlab_runtime_numpy.context.MatlabError: No MATLAB method or function 'ellipke' found for arguments @ stdlib.py:1622`
- `chebfun/test_interp1`: `AttributeError: No MATLAB method or function 'interp1' found for arguments @ context.py:300`
- `chebfun/test_kron`: `AttributeError: chebfunpref has no preference 'cheb2Prefs' @ prefs.py:133`
- `chebfun/test_max`: `_TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:28`
- `chebfun/test_minandmax`: `matlab_runtime_numpy.context.MatlabError: Function returned NaN value. @ builtins.py:999`
- `chebfun/test_nextpow2`: `_TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:28`
- `chebfun/test_norm`: `matlab_runtime_numpy.context.MatlabError: CHEBFUN QR does not support unbounded domains. @ builtins.py:999`
- `chebfun/test_pchip`: `AttributeError: No MATLAB method or function 'pchip' found for arguments @ context.py:300`
- `chebfun/test_polyfitL1`: `_TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:28`
- `chebfun/test_range`: `_TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:28`
- `chebfun/test_rdivide`: `_TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:28`
- `chebfun/test_residue`: `AttributeError: No MATLAB method or function 'residue' found for arguments @ context.py:300`
- `chebfun/test_roots`: `_TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:28`
- `chebfun/test_sign`: `_TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:28`
- `chebfun/test_spline`: `AttributeError: No MATLAB method or function 'spline' found for arguments @ context.py:300`
- `chebfun/test_times`: `_TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:28`
- `chebfun/test_truncate`: `AttributeError: No MATLAB method or function 'chebpoly' found for arguments @ context.py:300`
- `chebfun/test_vectorCheck`: `matlab_runtime_numpy.context.MatlabError: module 'matlab_runtime_numpy' has no attribute 'quadgk' @ stdlib.py:1622`
- `misc/test_pde15s`: `matlab_runtime_numpy.context.MatlabError: name 'pdeset' is not defined @ stdlib.py:1622`
- `misc/test_quantumstates`: `AttributeError: No MATLAB method or function 'quantumstates' found for arguments @ context.py:300`
- `misc/test_ratinterp`: `AttributeError: No MATLAB method or function 'residue' found for arguments @ context.py:300`

## Full Test Matrix

| Test | Python Status | Python Subtests | Python Time |
|---|---|---:|---:|
| `chebtech1/test_alias` | `pass` | 11/11 | 0.006s |
| `chebtech1/test_chebpts` | `pass` | 11/11 | 0.003s |
| `chebtech1/test_coeffs2vals` | `pass` | 14/14 | 0.004s |
| `chebtech1/test_constructor` | `pass` | 9/9 | 0.032s |
| `chebtech1/test_extrapolate` | `pass` | 3/3 | 0.003s |
| `chebtech1/test_vals2coeffs` | `pass` | 14/14 | 0.003s |
| `chebtech2/test_alias` | `pass` | 11/11 | 0.004s |
| `chebtech2/test_chebpts` | `pass` | 11/11 | 0.002s |
| `chebtech2/test_coeffs2vals` | `pass` | 8/8 | 0.002s |
| `chebtech2/test_constructor` | `pass` | 18/18 | 0.059s |
| `chebtech2/test_extrapolate` | `pass` | 9/9 | 0.004s |
| `chebtech2/test_vals2coeffs` | `pass` | 8/8 | 0.002s |
| `chebtech/test_abs` | `pass` | 8/8 | 0.083s |
| `chebtech/test_alias` | `pass` | 18/18 | 1.673s |
| `chebtech/test_angles` | `pass` | 2/2 | 0.002s |
| `chebtech/test_any` | `pass` | 8/8 | 0.018s |
| `chebtech/test_assignColumns` | `pass` | 3/3 | 13.889s |
| `chebtech/test_bary` | `pass` | 4/4 | 0.005s |
| `chebtech/test_cell2mat` | `pass` | 2/2 | 0.037s |
| `chebtech/test_chebTcoeffs2chebUcoeffs` | `pass` | 3/3 | 0.001s |
| `chebtech/test_clenshaw` | `pass` | 5/5 | 0.003s |
| `chebtech/test_compose` | `pass` | 44/44 | 0.617s |
| `chebtech/test_conj` | `pass` | 4/4 | 0.040s |
| `chebtech/test_cumsum` | `pass` | 16/16 | 5.512s |
| `chebtech/test_diff` | `pass` | 32/32 | 0.187s |
| `chebtech/test_extractBoundaryRoots` | `pass` | 18/18 | 0.269s |
| `chebtech/test_feval` | `pass` | 18/18 | 4.145s |
| `chebtech/test_fliplr` | `pass` | 4/4 | 0.033s |
| `chebtech/test_flipud` | `pass` | 8/8 | 0.082s |
| `chebtech/test_happinessCheck` | `pass` | 18/18 | 0.062s |
| `chebtech/test_imag` | `pass` | 8/8 | 0.064s |
| `chebtech/test_innerProduct` | `pass` | 22/22 | 0.175s |
| `chebtech/test_isempty` | `pass` | 10/10 | 0.037s |
| `chebtech/test_isequal` | `pass` | 10/10 | 0.040s |
| `chebtech/test_isfinite` | `pass` | 8/8 | 0.010s |
| `chebtech/test_isinf` | `pass` | 8/8 | 0.010s |
| `chebtech/test_isnan` | `pass` | 10/10 | 0.011s |
| `chebtech/test_isreal` | `pass` | 12/12 | 0.060s |
| `chebtech/test_iszero` | `pass` | 10/10 | 0.003s |
| `chebtech/test_legcoeffs` | `pass` | 4/4 | 0.007s |
| `chebtech/test_length` | `pass` | 6/6 | 0.024s |
| `chebtech/test_mat2cell` | `pass` | 4/4 | 0.038s |
| `chebtech/test_max` | `pass` | 16/16 | 0.225s |
| `chebtech/test_min` | `pass` | 16/16 | 0.182s |
| `chebtech/test_minandmax` | `pass` | 16/16 | 0.406s |
| `chebtech/test_minus` | `pass` | 42/42 | 18.433s |
| `chebtech/test_mldivide` | `pass` | 12/12 | 0.084s |
| `chebtech/test_mrdivide` | `pass` | 18/18 | 0.101s |
| `chebtech/test_mtimes` | `numerical_mismatch` | 22/24 | 0.064s |
| `chebtech/test_plus` | `pass` | 46/46 | 18.321s |
| `chebtech/test_poly` | `pass` | 10/10 | 0.025s |
| `chebtech/test_prolong` | `pass` | 14/14 | 0.647s |
| `chebtech/test_qr` | `numerical_mismatch` | 80/88 | 5.437s |
| `chebtech/test_quadpts` | `numerical_mismatch` | 17/18 | 0.003s |
| `chebtech/test_rdivide` | `pass` | 30/30 | 5.843s |
| `chebtech/test_real` | `pass` | 8/8 | 0.067s |
| `chebtech/test_restrict` | `pass` | 22/22 | 0.570s |
| `chebtech/test_roots` | `pass` | 24/24 | 1.225s |
| `chebtech/test_sample` | `pass` | 6/6 | 0.014s |
| `chebtech/test_scaleInvariance` | `pass` | 8/8 | 1.853s |
| `chebtech/test_sign` | `pass` | 8/8 | 0.073s |
| `chebtech/test_simplify` | `pass` | 28/28 | 16.961s |
| `chebtech/test_size` | `pass` | 6/6 | 0.027s |
| `chebtech/test_sum` | `pass` | 22/22 | 4.078s |
| `chebtech/test_times` | `pass` | 50/50 | 19.902s |
| `chebtech/test_trigcoeffs` | `pass` | 24/24 | 0.792s |
| `chebtech/test_turbo` | `pass` | 20/20 | 0.091s |
| `trigtech/test_abs` | `pass` | 4/4 | 0.025s |
| `trigtech/test_alias` | `pass` | 26/26 | 0.280s |
| `trigtech/test_any` | `pass` | 4/4 | 0.010s |
| `trigtech/test_assignColumns` | `pass` | 4/4 | 7.171s |
| `trigtech/test_cell2mat` | `pass` | 1/1 | 0.012s |
| `trigtech/test_circconv` | `pass` | 4/4 | 0.160s |
| `trigtech/test_coeffs2vals` | `pass` | 15/15 | 0.004s |
| `trigtech/test_compose` | `pass` | 11/11 | 0.354s |
| `trigtech/test_conj` | `pass` | 3/3 | 0.032s |
| `trigtech/test_constructor` | `numerical_mismatch` | 7/9 | 7.235s |
| `trigtech/test_cumsum` | `pass` | 9/9 | 0.422s |
| `trigtech/test_diff` | `pass` | 17/17 | 0.655s |
| `trigtech/test_diffmat` | `pass` | 10/10 | 0.581s |
| `trigtech/test_feval` | `pass` | 14/14 | 0.100s |
| `trigtech/test_fliplr` | `pass` | 2/2 | 0.010s |
| `trigtech/test_flipud` | `pass` | 3/3 | 0.038s |
| `trigtech/test_happinessCheck` | `pass` | 6/6 | 0.015s |
| `trigtech/test_imag` | `pass` | 4/4 | 0.032s |
| `trigtech/test_innerProduct` | `pass` | 11/11 | 0.115s |
| `trigtech/test_isempty` | `pass` | 5/5 | 0.255s |
| `trigtech/test_isequal` | `pass` | 5/5 | 0.298s |
| `trigtech/test_isfinite` | `pass` | 4/4 | 14.746s |
| `trigtech/test_isinf` | `pass` | 4/4 | 0.010s |
| `trigtech/test_isnan` | `pass` | 5/5 | 0.008s |
| `trigtech/test_isreal` | `pass` | 6/6 | 0.137s |
| `trigtech/test_iszero` | `pass` | 5/5 | 0.002s |
| `trigtech/test_length` | `pass` | 3/3 | 14.980s |
| `trigtech/test_mat2cell` | `pass` | 2/2 | 0.032s |
| `trigtech/test_max` | `pass` | 7/7 | 0.962s |
| `trigtech/test_min` | `pass` | 7/7 | 0.953s |
| `trigtech/test_minandmax` | `pass` | 7/7 | 1.162s |
| `trigtech/test_minus` | `pass` | 21/21 | 7.674s |
| `trigtech/test_mldivide` | `pass` | 6/6 | 0.032s |
| `trigtech/test_mrdivide` | `pass` | 9/9 | 7.538s |
| `trigtech/test_mtimes` | `numerical_mismatch` | 13/14 | 0.097s |
| `trigtech/test_plus` | `pass` | 23/23 | 22.014s |
| `trigtech/test_poly` | `pass` | 5/5 | 0.016s |
| `trigtech/test_prolong` | `pass` | 11/11 | 0.025s |
| `trigtech/test_qr` | `pass` | 20/20 | 0.080s |
| `trigtech/test_quadpts` | `pass` | 8/8 | 0.002s |
| `trigtech/test_rdivide` | `pass` | 13/13 | 15.079s |
| `trigtech/test_real` | `pass` | 4/4 | 0.246s |
| `trigtech/test_restrict` | `pass` | 9/9 | 0.183s |
| `trigtech/test_roots` | `numerical_mismatch` | 6/7 | 0.724s |
| `trigtech/test_sample` | `pass` | 3/3 | 0.012s |
| `trigtech/test_scaleInvariance` | `pass` | 2/2 | 0.011s |
| `trigtech/test_sign` | `pass` | 4/4 | 0.019s |
| `trigtech/test_simplify` | `pass` | 13/13 | 7.235s |
| `trigtech/test_size` | `pass` | 3/3 | 0.025s |
| `trigtech/test_sum` | `pass` | 11/11 | 3.491s |
| `trigtech/test_times` | `pass` | 23/23 | 11.977s |
| `trigtech/test_trigcoeffs` | `pass` | 15/15 | 0.027s |
| `trigtech/test_vals2coeffs` | `numerical_mismatch` | 9/10 | 0.003s |
| `classicfun/test_isempty` | `pass` | 7/7 | 0.099s |
| `classicfun/test_isequal` | `pass` | 10/10 | 0.120s |
| `classicfun/test_mat2cell` | `pass` | 7/7 | 0.064s |
| `classicfun/test_max` | `pass` | 8/8 | 0.148s |
| `classicfun/test_min` | `pass` | 8/8 | 0.157s |
| `classicfun/test_minandmax` | `pass` | 10/10 | 0.626s |
| `classicfun/test_minus` | `pass` | 22/22 | 15.131s |
| `classicfun/test_mtimes` | `numerical_mismatch` | 12/13 | 0.069s |
| `classicfun/test_plus` | `pass` | 23/23 | 14.842s |
| `classicfun/test_rdivide` | `pass` | 15/15 | 11.589s |
| `classicfun/test_roots` | `pass` | 11/11 | 0.448s |
| `classicfun/test_times` | `pass` | 26/26 | 18.401s |
| `bndfun/test_changeMap` | `pass` | 4/4 | 0.024s |
| `bndfun/test_compose` | `pass` | 9/9 | 0.244s |
| `bndfun/test_constructor` | `pass` | 6/6 | 0.042s |
| `bndfun/test_createMap` | `pass` | 2/2 | 0.001s |
| `bndfun/test_cumsum` | `pass` | 9/9 | 11.214s |
| `bndfun/test_diff` | `pass` | 16/16 | 0.210s |
| `bndfun/test_feval` | `pass` | 10/10 | 7.675s |
| `bndfun/test_innerProduct` | `numerical_mismatch` | 11/12 | 0.235s |
| `bndfun/test_mldivide` | `pass` | 6/6 | 0.061s |
| `bndfun/test_mrdivide` | `pass` | 9/9 | 0.090s |
| `bndfun/test_poly` | `pass` | 5/5 | 0.017s |
| `bndfun/test_qr` | `pass` | 19/19 | 0.161s |
| `bndfun/test_restrict` | `pass` | 15/15 | 0.930s |
| `bndfun/test_sum` | `numerical_mismatch` | 11/12 | 7.395s |
| `unbndfun/test_changeMap` | `pass` | 4/4 | 0.054s |
| `unbndfun/test_compose` | `pass` | 3/3 | 0.065s |
| `unbndfun/test_constructor` | `pass` | 16/16 | 0.229s |
| `unbndfun/test_createMap` | `pass` | 3/3 | 0.002s |
| `unbndfun/test_cumsum` | `pass` | 7/7 | 0.155s |
| `unbndfun/test_diff` | `numerical_mismatch` | 13/14 | 0.337s |
| `unbndfun/test_innerProduct` | `pass` | 3/3 | 0.129s |
| `unbndfun/test_mldivide` | `pass` | 1/1 | 0.044s |
| `unbndfun/test_mrdivide` | `pass` | 2/2 | 0.034s |
| `unbndfun/test_restrict` | `pass` | 7/7 | 0.387s |
| `unbndfun/test_sum` | `pass` | 19/19 | 0.468s |
| `chebfun/test_aaa` | `pass` | 42/42 | 8.921s |
| `chebfun/test_aaatrig` | `pass` | 46/46 | 2.609s |
| `chebfun/test_abs` | `numerical_mismatch` | 72/78 | 1.811s |
| `chebfun/test_addBreaks` | `pass` | 2/2 | 0.064s |
| `chebfun/test_addBreaksAtRoots` | `pass` | 6/6 | 1.968s |
| `chebfun/test_airy` | `pass` | 8/8 | 0.093s |
| `chebfun/test_all` | `pass` | 6/6 | 0.155s |
| `chebfun/test_and` | `pass` | 12/12 | 1.651s |
| `chebfun/test_any` | `pass` | 16/16 | 0.769s |
| `chebfun/test_arclength` | `pass` | 6/6 | 13.555s |
| `chebfun/test_assignColumns` | `pass` | 30/30 | 0.334s |
| `chebfun/test_atan2` | `runtime_error` | - | 0.049s |
| `chebfun/test_besselh` | `numerical_mismatch` | 10/12 | 7.611s |
| `chebfun/test_besselj` | `pass` | 9/9 | 0.605s |
| `chebfun/test_besselyk` | `numerical_mismatch` | 14/16 | 15.008s |
| `chebfun/test_bvp4c` | `missing_builtin` | - | 0.004s |
| `chebfun/test_bvp5c` | `missing_builtin` | - | 0.003s |
| `chebfun/test_cell2quasi` | `pass` | 1/1 | 0.006s |
| `chebfun/test_cf` | `runtime_error` | - | 0.181s |
| `chebfun/test_changeTech` | `numerical_mismatch` | 2/4 | 0.044s |
| `chebfun/test_chebcoeffs` | `runtime_error` | - | 7.014s |
| `chebfun/test_chebfun_lu` | `pass` | 8/8 | 0.139s |
| `chebfun/test_chebpade` | `pass` | 6/6 | 0.203s |
| `chebfun/test_chebpoly` | `runtime_error` | - | 0.049s |
| `chebfun/test_circconv` | `pass` | 4/4 | 0.075s |
| `chebfun/test_comet` | `missing_builtin` | - | 0.022s |
| `chebfun/test_comet3` | `missing_builtin` | - | 0.050s |
| `chebfun/test_complex` | `pass` | 12/12 | 0.138s |
| `chebfun/test_compose_binary` | `pass` | 11/11 | 21.959s |
| `chebfun/test_compose_chebfuns` | `missing_builtin` | - | 7.781s |
| `chebfun/test_compose_unary` | `runtime_error` | - | 25.007s |
| `chebfun/test_constructor_basic` | `pass` | 24/24 | 3.682s |
| `chebfun/test_constructor_basic_periodic` | `pass` | 18/18 | 5.609s |
| `chebfun/test_constructor_equi` | `pass` | 11/11 | 0.173s |
| `chebfun/test_constructor_inputs` | `runtime_error` | - | 14.694s |
| `chebfun/test_constructor_inputs_periodic` | `pass` | 8/8 | 0.092s |
| `chebfun/test_constructor_singfun` | `pass` | 17/17 | 1.209s |
| `chebfun/test_constructor_splitting` | `pass` | 10/10 | 2.696s |
| `chebfun/test_constructor_turbo` | `pass` | 7/7 | 0.277s |
| `chebfun/test_constructor_unbndfun` | `pass` | 15/15 | 0.252s |
| `chebfun/test_conv` | `missing_builtin` | - | 1.156s |
| `chebfun/test_cov` | `pass` | 10/10 | 0.514s |
| `chebfun/test_cummax` | `pass` | 5/5 | 0.164s |
| `chebfun/test_cummin` | `pass` | 5/5 | 0.152s |
| `chebfun/test_cumsum` | `numerical_mismatch` | 26/30 | 16.020s |
| `chebfun/test_dct` | `pass` | 32/32 | 0.020s |
| `chebfun/test_defineInterval` | `pass` | 17/17 | 0.452s |
| `chebfun/test_definePoint` | `pass` | 13/13 | 0.239s |
| `chebfun/test_deltaOps` | `missing_builtin` | - | 0.017s |
| `chebfun/test_deriv` | `pass` | 8/8 | 0.088s |
| `chebfun/test_diag` | `missing_builtin` | - | 0.023s |
| `chebfun/test_diff` | `pass` | 11/11 | 1.423s |
| `chebfun/test_dlt` | `pass` | 5/5 | 1.446s |
| `chebfun/test_doubleLength` | `pass` | 7/7 | 0.080s |
| `chebfun/test_dst` | `pass` | 32/32 | 0.016s |
| `chebfun/test_ellipj` | `runtime_error` | - | 0.024s |
| `chebfun/test_ellipke` | `runtime_error` | - | 0.007s |
| `chebfun/test_end` | `pass` | 12/12 | 0.899s |
| `chebfun/test_eq` | `pass` | 8/8 | 0.182s |
| `chebfun/test_erfX` | `pass` | 10/10 | 0.376s |
| `chebfun/test_exp` | `pass` | 2/2 | 0.062s |
| `chebfun/test_extractColumns` | `pass` | 4/4 | 0.049s |
| `chebfun/test_feval` | `pass` | 35/35 | 5.182s |
| `chebfun/test_find` | `pass` | 9/9 | 0.114s |
| `chebfun/test_fix` | `numerical_mismatch` | 6/7 | 0.367s |
| `chebfun/test_fliplr` | `pass` | 11/11 | 0.705s |
| `chebfun/test_flipud` | `pass` | 11/11 | 0.686s |
| `chebfun/test_floor` | `pass` | 7/7 | 0.311s |
| `chebfun/test_fracCalc` | `pass` | 7/7 | 0.283s |
| `chebfun/test_fred` | `pass` | 3/3 | 3.244s |
| `chebfun/test_get` | `missing_builtin` | - | 0.118s |
| `chebfun/test_getValuesAtBreakpoints` | `pass` | 6/6 | 0.241s |
| `chebfun/test_gmres` | `missing_builtin` | - | 0.013s |
| `chebfun/test_horzcat` | `missing_builtin` | - | 0.083s |
| `chebfun/test_hypot` | `pass` | 2/2 | 0.070s |
| `chebfun/test_idlt` | `numerical_mismatch` | 4/7 | 1.781s |
| `chebfun/test_imag` | `pass` | 6/6 | 0.200s |
| `chebfun/test_innerProduct` | `pass` | 9/9 | 3.451s |
| `chebfun/test_interp1` | `runtime_error` | - | 0.005s |
| `chebfun/test_inv` | `pass` | 48/48 | 7.326s |
| `chebfun/test_isempty` | `pass` | 13/13 | 0.101s |
| `chebfun/test_isequal` | `pass` | 10/10 | 0.983s |
| `chebfun/test_isfinite` | `pass` | 6/6 | 0.855s |
| `chebfun/test_isinf` | `pass` | 6/6 | 0.779s |
| `chebfun/test_isnan` | `pass` | 8/8 | 0.803s |
| `chebfun/test_iszero` | `pass` | 14/14 | 0.799s |
| `chebfun/test_ivp` | `missing_builtin` | - | 0.002s |
| `chebfun/test_jaccoeffs` | `pass` | 3/3 | 0.040s |
| `chebfun/test_join` | `missing_builtin` | - | 0.022s |
| `chebfun/test_kron` | `runtime_error` | - | 0.002s |
| `chebfun/test_kronOp` | `missing_builtin` | - | 0.020s |
| `chebfun/test_le` | `pass` | 10/10 | 0.318s |
| `chebfun/test_legcoeffs` | `pass` | 6/6 | 0.088s |
| `chebfun/test_log` | `pass` | 5/5 | 0.158s |
| `chebfun/test_logical` | `pass` | 9/9 | 0.743s |
| `chebfun/test_lt` | `pass` | 10/10 | 0.250s |
| `chebfun/test_mat2cell` | `pass` | 36/36 | 0.236s |
| `chebfun/test_max` | `runtime_error` | - | 25.007s |
| `chebfun/test_mean` | `pass` | 18/18 | 2.200s |
| `chebfun/test_merge` | `pass` | 14/14 | 17.846s |
| `chebfun/test_min` | `pass` | 21/21 | 22.984s |
| `chebfun/test_minandmax` | `runtime_error` | - | 5.025s |
| `chebfun/test_minus` | `pass` | 17/17 | 0.293s |
| `chebfun/test_mldivide` | `numerical_mismatch` | 8/9 | 0.766s |
| `chebfun/test_mrdivide` | `numerical_mismatch` | 9/10 | 0.555s |
| `chebfun/test_mtimes` | `missing_builtin` | - | 0.528s |
| `chebfun/test_ne` | `pass` | 10/10 | 0.216s |
| `chebfun/test_nextpow2` | `runtime_error` | - | 25.009s |
| `chebfun/test_nodots` | `numerical_mismatch` | 6/7 | 0.135s |
| `chebfun/test_norm` | `runtime_error` | - | 3.258s |
| `chebfun/test_not` | `pass` | 9/9 | 0.782s |
| `chebfun/test_null` | `pass` | 5/5 | 0.048s |
| `chebfun/test_or` | `pass` | 12/12 | 1.662s |
| `chebfun/test_orth` | `pass` | 5/5 | 0.066s |
| `chebfun/test_overlap` | `pass` | 7/7 | 2.799s |
| `chebfun/test_pchip` | `runtime_error` | - | 0.004s |
| `chebfun/test_permute` | `pass` | 4/4 | 0.012s |
| `chebfun/test_pinv` | `pass` | 5/5 | 0.126s |
| `chebfun/test_plot` | `missing_builtin` | - | 0.223s |
| `chebfun/test_plot_xylim` | `missing_builtin` | - | 0.002s |
| `chebfun/test_plotcoeffs` | `missing_builtin` | - | 0.043s |
| `chebfun/test_plus` | `pass` | 34/34 | 4.692s |
| `chebfun/test_points` | `pass` | 2/2 | 0.007s |
| `chebfun/test_polyfit` | `pass` | 14/14 | 0.699s |
| `chebfun/test_polyfitL1` | `runtime_error` | - | 25.007s |
| `chebfun/test_polyval` | `pass` | 4/4 | 0.086s |
| `chebfun/test_power` | `numerical_mismatch` | 40/41 | 9.821s |
| `chebfun/test_prod` | `pass` | 18/18 | 0.272s |
| `chebfun/test_qr` | `pass` | 15/15 | 0.245s |
| `chebfun/test_range` | `runtime_error` | - | 25.007s |
| `chebfun/test_rdivide` | `runtime_error` | - | 25.008s |
| `chebfun/test_real` | `pass` | 6/6 | 0.188s |
| `chebfun/test_realpow` | `pass` | 8/8 | 0.072s |
| `chebfun/test_realsqrt` | `pass` | 8/8 | 0.184s |
| `chebfun/test_removeDeltas` | `missing_builtin` | - | 0.011s |
| `chebfun/test_repmat` | `pass` | 2/2 | 0.018s |
| `chebfun/test_residue` | `runtime_error` | - | 0.010s |
| `chebfun/test_restrict` | `pass` | 29/29 | 1.164s |
| `chebfun/test_roots` | `runtime_error` | - | 25.011s |
| `chebfun/test_round` | `pass` | 6/6 | 0.471s |
| `chebfun/test_sign` | `runtime_error` | - | 25.004s |
| `chebfun/test_simplify` | `pass` | 3/3 | 0.120s |
| `chebfun/test_spline` | `runtime_error` | - | 0.003s |
| `chebfun/test_splitting_abs` | `pass` | 14/14 | 2.809s |
| `chebfun/test_sqrt` | `pass` | 11/11 | 16.193s |
| `chebfun/test_subspace` | `pass` | 6/6 | 0.412s |
| `chebfun/test_subsref` | `missing_builtin` | - | 0.243s |
| `chebfun/test_sum` | `pass` | 36/36 | 2.185s |
| `chebfun/test_svd` | `pass` | 7/7 | 0.087s |
| `chebfun/test_tan` | `pass` | 1/1 | 0.033s |
| `chebfun/test_times` | `runtime_error` | - | 25.011s |
| `chebfun/test_trig` | `pass` | 37/37 | 0.951s |
| `chebfun/test_trigcasting` | `numerical_mismatch` | 13/22 | 1.026s |
| `chebfun/test_trigcoeffs` | `pass` | 5/5 | 0.039s |
| `chebfun/test_trigpade` | `pass` | 30/30 | 1.298s |
| `chebfun/test_trigratinterp` | `pass` | 23/23 | 0.229s |
| `chebfun/test_trigremez` | `pass` | 13/13 | 1.521s |
| `chebfun/test_truncate` | `runtime_error` | - | 0.036s |
| `chebfun/test_tweakDomain` | `pass` | 6/6 | 0.043s |
| `chebfun/test_ultracoeffs` | `missing_builtin` | - | 0.007s |
| `chebfun/test_unwrap` | `pass` | 5/5 | 0.078s |
| `chebfun/test_var` | `pass` | 3/3 | 0.118s |
| `chebfun/test_vectorCheck` | `runtime_error` | - | 0.053s |
| `chebfun/test_vertcat` | `missing_builtin` | - | 0.006s |
| `chebfun/test_volt` | `pass` | 3/3 | 1.564s |
| `chebfun/test_waterfall` | `missing_builtin` | - | 0.004s |
| `misc/test_bary` | `pass` | 14/14 | 0.021s |
| `misc/test_besselroots` | `pass` | 6/6 | 0.005s |
| `misc/test_blowup` | `numerical_mismatch` | 8/10 | 7.774s |
| `misc/test_cheb2jac` | `pass` | 4/4 | 0.128s |
| `misc/test_cheb2leg` | `numerical_mismatch` | 10/12 | 0.480s |
| `misc/test_chebpoly` | `missing_builtin` | - | 0.006s |
| `misc/test_chebpolyval` | `pass` | 2/2 | 19.743s |
| `misc/test_chebpolyvalm` | `missing_builtin` | - | 0.003s |
| `misc/test_chebvar` | `missing_builtin` | - | 0.001s |
| `misc/test_coeffs2vals` | `pass` | 20/20 | 0.061s |
| `misc/test_conformal` | `missing_builtin` | - | 0.010s |
| `misc/test_conformal2` | `missing_builtin` | - | 0.130s |
| `misc/test_cumsummat` | `pass` | 6/6 | 0.005s |
| `misc/test_diffmat` | `pass` | 62/62 | 0.410s |
| `misc/test_fov` | `missing_builtin` | - | 0.002s |
| `misc/test_gpr` | `missing_builtin` | - | 0.002s |
| `misc/test_hermpoly` | `pass` | 14/14 | 0.811s |
| `misc/test_hermpts` | `pass` | 15/15 | 0.031s |
| `misc/test_inufft` | `missing_builtin` | - | 0.005s |
| `misc/test_isSubset` | `pass` | 8/8 | 0.002s |
| `misc/test_jac2cheb` | `pass` | 4/4 | 0.060s |
| `misc/test_jac2jac` | `pass` | 4/4 | 4.785s |
| `misc/test_jacpoly` | `pass` | 3/3 | 0.017s |
| `misc/test_jacpts` | `pass` | 31/31 | 1.774s |
| `misc/test_lagpoly` | `pass` | 9/9 | 1.022s |
| `misc/test_lagpts` | `pass` | 14/14 | 23.375s |
| `misc/test_lebesgue` | `pass` | 11/11 | 0.561s |
| `misc/test_leg2cheb` | `numerical_mismatch` | 10/14 | 1.164s |
| `misc/test_legpoly` | `missing_builtin` | - | 0.061s |
| `misc/test_legpts` | `pass` | 30/30 | 0.028s |
| `misc/test_lobpts` | `pass` | 9/9 | 0.403s |
| `misc/test_minimax` | `pass` | 20/20 | 21.113s |
| `misc/test_nufft` | `pass` | 18/18 | 4.729s |
| `misc/test_nufft2` | `pass` | 1/1 | 0.842s |
| `misc/test_padeapprox` | `pass` | 3/3 | 0.004s |
| `misc/test_pde15s` | `runtime_error` | - | 0.012s |
| `misc/test_pswf` | `numerical_mismatch` | 7/8 | 0.129s |
| `misc/test_pswfpts` | `missing_builtin` | - | 0.099s |
| `misc/test_quantumstates` | `runtime_error` | - | 0.008s |
| `misc/test_radaupts` | `pass` | 9/9 | 0.459s |
| `misc/test_randnfun` | `numerical_mismatch` | 22/23 | 18.754s |
| `misc/test_randnfun2` | `missing_builtin` | - | 0.003s |
| `misc/test_randnfundisk` | `missing_builtin` | - | 0.001s |
| `misc/test_randnfunsphere` | `missing_builtin` | - | 0.001s |
| `misc/test_ratinterp` | `runtime_error` | - | 0.044s |
| `misc/test_scribble` | `missing_builtin` | - | 0.001s |
| `misc/test_smoothie` | `pass` | 7/7 | 13.178s |
| `misc/test_splitting` | `pass` | 6/6 | 0.113s |
| `misc/test_trigBary` | `pass` | 9/9 | 0.190s |
| `misc/test_ultra2ultra` | `missing_builtin` | - | 0.007s |
| `misc/test_ultrapoly` | `pass` | 5/5 | 0.038s |
| `misc/test_ultrapts` | `numerical_mismatch` | 39/40 | 0.452s |
