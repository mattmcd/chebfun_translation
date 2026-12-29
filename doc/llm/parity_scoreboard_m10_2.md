# Chebfun Python-vs-MATLAB Parity Scoreboard (chebfun_m10)

**Overall Pure-Python Test Files Passing:** **123 / 135 (91.1%)**  
**Subtests Passing (across completed files):** **952 / 958**

## Per-Suite Summary

| Suite | Python Pass | Pass Rate | Numerical Mismatch | Missing Builtin | Runtime Error | Compile Error |
|---|---:|---:|---:|---:|---:|---:|
| `diskfun` | 44 / 47 | 93.6% | 2 | 1 | 0 | 0 |
| `diskfunv` | 22 / 24 | 91.7% | 2 | 0 | 0 | 0 |
| `spherefun` | 38 / 41 | 92.7% | 1 | 1 | 1 | 0 |
| `spherefunv` | 19 / 23 | 82.6% | 1 | 2 | 1 | 0 |

## Remaining Failures by Category

### `numerical_mismatch` (6)

- `diskfun/test_contour3`: 0/1 subtests passed (failed indices: `[1]`)
- `diskfun/test_helmholtz`: 9/10 subtests passed (failed indices: `[7]`)
- `diskfunv/test_diff`: 10/11 subtests passed (failed indices: `[5]`)
- `diskfunv/test_plotting`: 0/1 subtests passed (failed indices: `[1]`)
- `spherefun/test_contour3`: 0/1 subtests passed (failed indices: `[1]`)
- `spherefunv/test_plotting`: 0/1 subtests passed (failed indices: `[1]`)

### `missing_builtin` (4)

- `diskfun/test_plotting`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'surf' @ test_plotting.py:20`
- `spherefun/test_plotting`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'surf' @ test_plotting.py:20`
- `spherefunv/test_compose`: `NameError: name 'chebfun3' is not defined @ test_compose.py:23`
- `spherefunv/test_subsref`: `NameError: name 'chebfun3' is not defined @ test_subsref.py:28`

### `runtime_error` (2)

- `spherefun/test_rotate`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `spherefunv/test_helmholtzdecomp`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`

## Full Test Matrix

| Test | Python Status | Python Subtests | Python Time |
|---|---|---:|---:|
| `diskfun/test_BMCsvd` | `pass` | 3/3 | 0.869s |
| `diskfun/test_Poisson` | `pass` | 4/4 | 2.077s |
| `diskfun/test_abs` | `pass` | 1/1 | 0.120s |
| `diskfun/test_biharm` | `pass` | 6/6 | 2.315s |
| `diskfun/test_cdr` | `pass` | 1/1 | 0.811s |
| `diskfun/test_coeffs2` | `pass` | 5/5 | 0.164s |
| `diskfun/test_coeffs2diskfun` | `pass` | 6/6 | 1.019s |
| `diskfun/test_coeffs2vals_vals2coeffs` | `pass` | 1/1 | 7.181s |
| `diskfun/test_composition_operators` | `pass` | 11/11 | 10.318s |
| `diskfun/test_constructor` | `pass` | 34/34 | 18.037s |
| `diskfun/test_contour3` | `numerical_mismatch` | 0/1 | 0.928s |
| `diskfun/test_curl` | `pass` | 5/5 | 2.252s |
| `diskfun/test_diag` | `pass` | 12/12 | 0.698s |
| `diskfun/test_diff` | `pass` | 8/8 | 1.255s |
| `diskfun/test_emptyObjects` | `pass` | 1/1 | 0.004s |
| `diskfun/test_feval` | `pass` | 12/12 | 0.294s |
| `diskfun/test_fevalm` | `pass` | 3/3 | 0.084s |
| `diskfun/test_flipshiftrotate` | `pass` | 13/13 | 7.239s |
| `diskfun/test_get` | `pass` | 6/6 | 0.276s |
| `diskfun/test_grad` | `pass` | 6/6 | 3.088s |
| `diskfun/test_harmonic` | `pass` | 10/10 | 1.732s |
| `diskfun/test_helmholtz` | `numerical_mismatch` | 9/10 | 16.715s |
| `diskfun/test_inherited` | `pass` | 23/23 | 7.456s |
| `diskfun/test_integral` | `pass` | 6/6 | 1.224s |
| `diskfun/test_integral2` | `pass` | 4/4 | 0.571s |
| `diskfun/test_isempty` | `pass` | 2/2 | 0.099s |
| `diskfun/test_iszero` | `pass` | 2/2 | 0.135s |
| `diskfun/test_laplacian` | `pass` | 12/12 | 5.117s |
| `diskfun/test_mean` | `pass` | 6/6 | 0.180s |
| `diskfun/test_median` | `pass` | 2/2 | 0.132s |
| `diskfun/test_minandmax2est` | `pass` | 1/1 | 0.030s |
| `diskfun/test_norm` | `pass` | 3/3 | 0.219s |
| `diskfun/test_optimization` | `pass` | 5/5 | 5.714s |
| `diskfun/test_partitionCombine` | `pass` | 12/12 | 2.066s |
| `diskfun/test_plotting` | `missing_builtin` | - | 0.066s |
| `diskfun/test_plus` | `pass` | 8/8 | 2.429s |
| `diskfun/test_power` | `pass` | 2/2 | 0.623s |
| `diskfun/test_projection` | `pass` | 5/5 | 0.944s |
| `diskfun/test_rank` | `pass` | 4/4 | 15.113s |
| `diskfun/test_roots` | `pass` | 6/6 | 1.057s |
| `diskfun/test_sample` | `pass` | 14/14 | 0.381s |
| `diskfun/test_subsref` | `pass` | 10/10 | 0.735s |
| `diskfun/test_sum` | `pass` | 4/4 | 0.047s |
| `diskfun/test_sum2` | `pass` | 2/2 | 0.557s |
| `diskfun/test_svd` | `pass` | 3/3 | 0.180s |
| `diskfun/test_times` | `pass` | 3/3 | 1.195s |
| `diskfun/test_vertcat` | `pass` | 2/2 | 0.183s |
| `diskfunv/test_arithmetic` | `pass` | 3/3 | 3.428s |
| `diskfunv/test_coeffs_vals` | `pass` | 1/1 | 2.513s |
| `diskfunv/test_compose` | `pass` | 2/2 | 0.611s |
| `diskfunv/test_conj_imag_real` | `pass` | 3/3 | 2.163s |
| `diskfunv/test_constructor` | `pass` | 8/8 | 2.207s |
| `diskfunv/test_cross` | `pass` | 3/3 | 2.299s |
| `diskfunv/test_curl` | `pass` | 5/5 | 1.915s |
| `diskfunv/test_diff` | `numerical_mismatch` | 10/11 | 9.379s |
| `diskfunv/test_div` | `pass` | 5/5 | 1.286s |
| `diskfunv/test_dot` | `pass` | 4/4 | 1.373s |
| `diskfunv/test_empty` | `pass` | 1/1 | 0.002s |
| `diskfunv/test_feval` | `pass` | 5/5 | 0.427s |
| `diskfunv/test_get` | `pass` | 5/5 | 0.465s |
| `diskfunv/test_jacobian` | `pass` | 3/3 | 3.143s |
| `diskfunv/test_minandmax2est` | `pass` | 1/1 | 0.061s |
| `diskfunv/test_plotting` | `numerical_mismatch` | 0/1 | 0.223s |
| `diskfunv/test_size` | `pass` | 8/8 | 0.559s |
| `diskfunv/test_subsref` | `pass` | 1/1 | 0.244s |
| `diskfunv/test_syntax` | `pass` | 4/4 | 0.876s |
| `diskfunv/test_times_divide` | `pass` | 10/10 | 4.384s |
| `diskfunv/test_transpose` | `pass` | 7/7 | 3.619s |
| `diskfunv/test_vectorRelations` | `pass` | 4/4 | 5.016s |
| `diskfunv/test_vertcat` | `pass` | 5/5 | 0.440s |
| `diskfunv/test_vscale` | `pass` | 1/1 | 0.124s |
| `spherefun/test_BMCsvd` | `pass` | 2/2 | 0.748s |
| `spherefun/test_HelmholtzSolver` | `pass` | 1/1 | 5.636s |
| `spherefun/test_Poisson` | `pass` | 6/6 | 1.974s |
| `spherefun/test_abs` | `pass` | 1/1 | 0.648s |
| `spherefun/test_biharm` | `pass` | 32/32 | 6.869s |
| `spherefun/test_cdr` | `pass` | 2/2 | 1.727s |
| `spherefun/test_coeffs2` | `pass` | 5/5 | 0.148s |
| `spherefun/test_coeffs2vals_vals2coeffs` | `pass` | 1/1 | 0.786s |
| `spherefun/test_composition_operators` | `pass` | 11/11 | 17.739s |
| `spherefun/test_constructor` | `pass` | 30/30 | 6.681s |
| `spherefun/test_contour3` | `numerical_mismatch` | 0/1 | 0.014s |
| `spherefun/test_curl` | `pass` | 6/6 | 5.052s |
| `spherefun/test_diff` | `pass` | 10/10 | 0.519s |
| `spherefun/test_emptyObjects` | `pass` | 1/1 | 0.002s |
| `spherefun/test_feval` | `pass` | 9/9 | 0.153s |
| `spherefun/test_fevalm` | `pass` | 3/3 | 0.080s |
| `spherefun/test_gaussfilt` | `pass` | 5/5 | 1.150s |
| `spherefun/test_get` | `pass` | 6/6 | 0.213s |
| `spherefun/test_grad` | `pass` | 7/7 | 3.333s |
| `spherefun/test_inherited` | `pass` | 28/28 | 6.373s |
| `spherefun/test_isempty` | `pass` | 2/2 | 0.073s |
| `spherefun/test_iszero` | `pass` | 2/2 | 0.102s |
| `spherefun/test_laplacian` | `pass` | 159/159 | 20.701s |
| `spherefun/test_minandmax2est` | `pass` | 1/1 | 0.024s |
| `spherefun/test_norm` | `pass` | 3/3 | 0.732s |
| `spherefun/test_optimization` | `pass` | 10/10 | 10.263s |
| `spherefun/test_partitionCombine` | `pass` | 12/12 | 1.625s |
| `spherefun/test_plotting` | `missing_builtin` | - | 0.112s |
| `spherefun/test_plus` | `pass` | 8/8 | 1.385s |
| `spherefun/test_power` | `pass` | 2/2 | 0.470s |
| `spherefun/test_projection` | `pass` | 7/7 | 0.520s |
| `spherefun/test_rank` | `pass` | 4/4 | 27.843s |
| `spherefun/test_roots` | `pass` | 10/10 | 2.909s |
| `spherefun/test_rotate` | `runtime_error` | - | 30.005s |
| `spherefun/test_sample` | `pass` | 14/14 | 0.386s |
| `spherefun/test_sphharm` | `pass` | 45/45 | 13.330s |
| `spherefun/test_subsref` | `pass` | 12/12 | 5.815s |
| `spherefun/test_sum2` | `pass` | 2/2 | 2.368s |
| `spherefun/test_svd` | `pass` | 3/3 | 0.301s |
| `spherefun/test_times` | `pass` | 3/3 | 1.799s |
| `spherefun/test_vertcat` | `pass` | 2/2 | 0.174s |
| `spherefunv/test_arithmetic` | `pass` | 3/3 | 4.261s |
| `spherefunv/test_coeffs_vals` | `pass` | 1/1 | 4.761s |
| `spherefunv/test_compose` | `missing_builtin` | - | 0.098s |
| `spherefunv/test_conj_imag_real` | `pass` | 3/3 | 1.870s |
| `spherefunv/test_constructor` | `pass` | 6/6 | 2.098s |
| `spherefunv/test_cross` | `pass` | 3/3 | 8.427s |
| `spherefunv/test_curl` | `pass` | 5/5 | 2.556s |
| `spherefunv/test_div` | `pass` | 8/8 | 7.122s |
| `spherefunv/test_dot` | `pass` | 4/4 | 3.872s |
| `spherefunv/test_empty` | `pass` | 1/1 | 0.002s |
| `spherefunv/test_feval` | `pass` | 5/5 | 1.157s |
| `spherefunv/test_helmholtzdecomp` | `runtime_error` | - | 30.011s |
| `spherefunv/test_minandmax2est` | `pass` | 1/1 | 0.109s |
| `spherefunv/test_plotting` | `numerical_mismatch` | 0/1 | 0.220s |
| `spherefunv/test_size` | `pass` | 4/4 | 0.197s |
| `spherefunv/test_subsref` | `missing_builtin` | - | 0.218s |
| `spherefunv/test_syntax` | `pass` | 4/4 | 2.577s |
| `spherefunv/test_tangentnormal` | `pass` | 5/5 | 2.592s |
| `spherefunv/test_times_divide` | `pass` | 10/10 | 5.441s |
| `spherefunv/test_transpose` | `pass` | 7/7 | 2.342s |
| `spherefunv/test_vectorRelations` | `pass` | 3/3 | 10.047s |
| `spherefunv/test_vertcat` | `pass` | 7/7 | 0.689s |
| `spherefunv/test_vort` | `pass` | 8/8 | 8.548s |
