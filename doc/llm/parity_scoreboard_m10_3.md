# Chebfun Python-vs-MATLAB Parity Scoreboard (chebfun_m10)

**Overall Pure-Python Test Files Passing:** **184 / 192 (95.8%)**  
**Subtests Passing (across completed files):** **892 / 893**

## Per-Suite Summary

| Suite | Python Pass | Pass Rate | Numerical Mismatch | Missing Builtin | Runtime Error | Compile Error |
|---|---:|---:|---:|---:|---:|---:|
| `ballfun` | 48 / 49 | 98.0% | 0 | 0 | 1 | 0 |
| `ballfunv` | 25 / 25 | 100.0% | 0 | 0 | 0 | 0 |
| `chebfun3` | 77 / 82 | 93.9% | 0 | 1 | 4 | 0 |
| `chebfun3t` | 6 / 7 | 85.7% | 0 | 0 | 1 | 0 |
| `chebfun3v` | 28 / 29 | 96.6% | 1 | 0 | 0 | 0 |

## Remaining Failures by Category

### `numerical_mismatch` (1)

- `chebfun3v/test_quiver3`: 0/1 subtests passed (failed indices: `[1]`)

### `missing_builtin` (1)

- `chebfun3/test_plotting`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'close'. Did you mean: 'cosd'? @ test_plotting.py:50`

### `runtime_error` (6)

- `ballfun/test_diskfun`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun3/test_battery`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun3/test_compose`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun3/test_repeatedArithmetic`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun3/test_techs`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun3t/test_constructor`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`

## Full Test Matrix

| Test | Python Status | Python Subtests | Python Time |
|---|---|---:|---:|
| `ballfun/test_abs` | `pass` | 1/1 | 0.565s |
| `ballfun/test_ballfun` | `pass` | 1/1 | 10.736s |
| `ballfun/test_coeffs2vals` | `pass` | 1/1 | 0.100s |
| `ballfun/test_coeffs3` | `pass` | 1/1 | 0.923s |
| `ballfun/test_conj` | `pass` | 1/1 | 0.182s |
| `ballfun/test_constructor` | `pass` | 1/1 | 0.015s |
| `ballfun/test_cos` | `pass` | 1/1 | 0.281s |
| `ballfun/test_cosh` | `pass` | 1/1 | 0.240s |
| `ballfun/test_diff` | `pass` | 1/1 | 0.651s |
| `ballfun/test_diskfun` | `runtime_error` | - | 60.006s |
| `ballfun/test_exp` | `pass` | 1/1 | 0.322s |
| `ballfun/test_feval` | `pass` | 1/1 | 0.601s |
| `ballfun/test_gradient` | `pass` | 1/1 | 0.225s |
| `ballfun/test_helmholtz` | `pass` | 1/1 | 32.746s |
| `ballfun/test_imag` | `pass` | 1/1 | 0.249s |
| `ballfun/test_isempty` | `pass` | 1/1 | 0.002s |
| `ballfun/test_isequal` | `pass` | 1/1 | 0.034s |
| `ballfun/test_iszero` | `pass` | 3/3 | 0.046s |
| `ballfun/test_laplacian` | `pass` | 1/1 | 0.120s |
| `ballfun/test_log` | `pass` | 1/1 | 0.469s |
| `ballfun/test_mean` | `pass` | 3/3 | 0.348s |
| `ballfun/test_mean2` | `pass` | 3/3 | 0.103s |
| `ballfun/test_mean3` | `pass` | 1/1 | 0.020s |
| `ballfun/test_minus` | `pass` | 1/1 | 0.110s |
| `ballfun/test_mrdivide` | `pass` | 1/1 | 0.192s |
| `ballfun/test_mtimes` | `pass` | 1/1 | 0.099s |
| `ballfun/test_norm` | `pass` | 1/1 | 0.025s |
| `ballfun/test_plus` | `pass` | 1/1 | 0.720s |
| `ballfun/test_poisson` | `pass` | 1/1 | 0.576s |
| `ballfun/test_power` | `pass` | 1/1 | 0.329s |
| `ballfun/test_real` | `pass` | 1/1 | 0.452s |
| `ballfun/test_rotate` | `pass` | 1/1 | 0.354s |
| `ballfun/test_sample` | `pass` | 1/1 | 0.094s |
| `ballfun/test_sin` | `pass` | 1/1 | 0.374s |
| `ballfun/test_sinh` | `pass` | 1/1 | 0.300s |
| `ballfun/test_size` | `pass` | 1/1 | 0.044s |
| `ballfun/test_solharm` | `pass` | 1/1 | 33.254s |
| `ballfun/test_spherefun` | `pass` | 1/1 | 1.203s |
| `ballfun/test_sqrt` | `pass` | 1/1 | 0.399s |
| `ballfun/test_sum` | `pass` | 1/1 | 0.550s |
| `ballfun/test_sum2` | `pass` | 1/1 | 0.121s |
| `ballfun/test_sum3` | `pass` | 1/1 | 0.048s |
| `ballfun/test_tan` | `pass` | 1/1 | 0.747s |
| `ballfun/test_tanh` | `pass` | 1/1 | 0.627s |
| `ballfun/test_times` | `pass` | 2/2 | 0.088s |
| `ballfun/test_uminus` | `pass` | 1/1 | 0.067s |
| `ballfun/test_uplus` | `pass` | 1/1 | 0.101s |
| `ballfun/test_vals2coeffs` | `pass` | 1/1 | 0.398s |
| `ballfun/test_vscale` | `pass` | 1/1 | 0.239s |
| `ballfunv/test_HelmholtzDecomposition` | `pass` | 1/1 | 27.286s |
| `ballfunv/test_PTdecomposition` | `pass` | 1/1 | 3.200s |
| `ballfunv/test_conj` | `pass` | 1/1 | 1.453s |
| `ballfunv/test_constructor` | `pass` | 1/1 | 0.355s |
| `ballfunv/test_cross` | `pass` | 1/1 | 0.515s |
| `ballfunv/test_curl` | `pass` | 1/1 | 0.287s |
| `ballfunv/test_divergence` | `pass` | 1/1 | 0.711s |
| `ballfunv/test_dot` | `pass` | 1/1 | 0.543s |
| `ballfunv/test_feval` | `pass` | 1/1 | 0.059s |
| `ballfunv/test_imag` | `pass` | 1/1 | 1.382s |
| `ballfunv/test_isempty` | `pass` | 1/1 | 0.034s |
| `ballfunv/test_isequal` | `pass` | 1/1 | 0.073s |
| `ballfunv/test_iszero` | `pass` | 1/1 | 0.028s |
| `ballfunv/test_laplacian` | `pass` | 1/1 | 2.309s |
| `ballfunv/test_minus` | `pass` | 1/1 | 0.703s |
| `ballfunv/test_mrdivide` | `pass` | 1/1 | 0.865s |
| `ballfunv/test_mtimes` | `pass` | 4/4 | 1.032s |
| `ballfunv/test_norm` | `pass` | 1/1 | 0.065s |
| `ballfunv/test_plus` | `pass` | 1/1 | 1.341s |
| `ballfunv/test_power` | `pass` | 1/1 | 5.375s |
| `ballfunv/test_real` | `pass` | 1/1 | 1.064s |
| `ballfunv/test_size` | `pass` | 1/1 | 0.040s |
| `ballfunv/test_times` | `pass` | 1/1 | 1.771s |
| `ballfunv/test_uminus` | `pass` | 1/1 | 0.272s |
| `ballfunv/test_uplus` | `pass` | 1/1 | 0.213s |
| `chebfun3/test_abs` | `pass` | 5/5 | 1.774s |
| `chebfun3/test_battery` | `runtime_error` | - | 60.012s |
| `chebfun3/test_biharm` | `pass` | 1/1 | 1.213s |
| `chebfun3/test_chebcoeffs3` | `pass` | 5/5 | 1.202s |
| `chebfun3/test_chebfun3f` | `pass` | 40/40 | 12.690s |
| `chebfun3/test_chebpolyval3` | `pass` | 2/2 | 0.866s |
| `chebfun3/test_chebpts3` | `pass` | 12/12 | 0.005s |
| `chebfun3/test_coefficients` | `pass` | 3/3 | 0.162s |
| `chebfun3/test_complex` | `pass` | 1/1 | 1.130s |
| `chebfun3/test_compose` | `runtime_error` | - | 60.014s |
| `chebfun3/test_conj` | `pass` | 3/3 | 1.862s |
| `chebfun3/test_constructor` | `pass` | 17/17 | 9.052s |
| `chebfun3/test_constructor2` | `pass` | 19/19 | 1.389s |
| `chebfun3/test_construnctorsyntax` | `pass` | 14/14 | 2.002s |
| `chebfun3/test_cumsum` | `pass` | 27/27 | 9.020s |
| `chebfun3/test_cumsum3` | `pass` | 1/1 | 0.713s |
| `chebfun3/test_diff` | `pass` | 28/28 | 6.939s |
| `chebfun3/test_diffx` | `pass` | 12/12 | 1.606s |
| `chebfun3/test_diffy` | `pass` | 16/16 | 4.042s |
| `chebfun3/test_diffz` | `pass` | 16/16 | 4.223s |
| `chebfun3/test_divide` | `pass` | 4/4 | 0.515s |
| `chebfun3/test_domainChck` | `pass` | 2/2 | 0.577s |
| `chebfun3/test_domainvolume` | `pass` | 3/3 | 0.168s |
| `chebfun3/test_emptyObjects` | `pass` | 1/1 | 0.002s |
| `chebfun3/test_equiFlag` | `pass` | 4/4 | 7.888s |
| `chebfun3/test_feval` | `pass` | 49/49 | 3.903s |
| `chebfun3/test_fevalt` | `pass` | 3/3 | 0.382s |
| `chebfun3/test_fold_unfold` | `pass` | 6/6 | 0.002s |
| `chebfun3/test_get` | `pass` | 5/5 | 0.112s |
| `chebfun3/test_gradient` | `pass` | 4/4 | 1.570s |
| `chebfun3/test_guide` | `pass` | 19/19 | 5.923s |
| `chebfun3/test_hosvd` | `pass` | 9/9 | 0.115s |
| `chebfun3/test_imag` | `pass` | 2/2 | 0.709s |
| `chebfun3/test_integral` | `pass` | 3/3 | 0.273s |
| `chebfun3/test_integral2` | `pass` | 1/1 | 2.049s |
| `chebfun3/test_integral3` | `pass` | 2/2 | 0.041s |
| `chebfun3/test_isPeriodicTech` | `pass` | 4/4 | 0.155s |
| `chebfun3/test_isequal` | `pass` | 2/2 | 0.171s |
| `chebfun3/test_isreal` | `pass` | 3/3 | 0.175s |
| `chebfun3/test_iszero` | `pass` | 4/4 | 0.105s |
| `chebfun3/test_laplacian` | `pass` | 2/2 | 1.650s |
| `chebfun3/test_max` | `pass` | 5/5 | 0.381s |
| `chebfun3/test_max2` | `pass` | 8/8 | 0.336s |
| `chebfun3/test_max3` | `pass` | 2/2 | 2.144s |
| `chebfun3/test_mean` | `pass` | 1/1 | 0.093s |
| `chebfun3/test_mean2` | `pass` | 1/1 | 0.053s |
| `chebfun3/test_mean3` | `pass` | 2/2 | 0.148s |
| `chebfun3/test_min` | `pass` | 5/5 | 0.341s |
| `chebfun3/test_min2` | `pass` | 6/6 | 0.213s |
| `chebfun3/test_min3` | `pass` | 1/1 | 0.914s |
| `chebfun3/test_minandmax3est` | `pass` | 2/2 | 0.033s |
| `chebfun3/test_minus` | `pass` | 3/3 | 8.976s |
| `chebfun3/test_mtimes` | `pass` | 4/4 | 0.496s |
| `chebfun3/test_ndf` | `pass` | 6/6 | 0.221s |
| `chebfun3/test_norm` | `pass` | 6/6 | 1.930s |
| `chebfun3/test_optimization` | `pass` | 10/10 | 11.351s |
| `chebfun3/test_permute` | `pass` | 10/10 | 1.130s |
| `chebfun3/test_plotting` | `missing_builtin` | - | 1.654s |
| `chebfun3/test_plus` | `pass` | 10/10 | 11.403s |
| `chebfun3/test_rank` | `pass` | 6/6 | 5.846s |
| `chebfun3/test_repeatedArithmetic` | `runtime_error` | - | 60.012s |
| `chebfun3/test_restrict` | `pass` | 10/10 | 0.484s |
| `chebfun3/test_root` | `pass` | 6/6 | 1.527s |
| `chebfun3/test_scl` | `pass` | 3/3 | 0.420s |
| `chebfun3/test_sin` | `pass` | 9/9 | 2.549s |
| `chebfun3/test_squeeze` | `pass` | 7/7 | 1.333s |
| `chebfun3/test_std` | `pass` | 4/4 | 1.470s |
| `chebfun3/test_std2` | `pass` | 4/4 | 1.024s |
| `chebfun3/test_std3` | `pass` | 1/1 | 0.201s |
| `chebfun3/test_subsref` | `pass` | 18/18 | 3.708s |
| `chebfun3/test_sum` | `pass` | 13/13 | 1.248s |
| `chebfun3/test_sum2` | `pass` | 10/10 | 0.184s |
| `chebfun3/test_sum3` | `pass` | 6/6 | 0.430s |
| `chebfun3/test_techs` | `runtime_error` | - | 60.016s |
| `chebfun3/test_times` | `pass` | 9/9 | 6.321s |
| `chebfun3/test_trigs` | `pass` | 7/7 | 3.722s |
| `chebfun3/test_tucker` | `pass` | 3/3 | 1.667s |
| `chebfun3/test_uminus` | `pass` | 3/3 | 6.968s |
| `chebfun3/test_uplus` | `pass` | 3/3 | 3.450s |
| `chebfun3/test_vectoriseFlag` | `pass` | 4/4 | 2.957s |
| `chebfun3/test_vertcat` | `pass` | 4/4 | 1.230s |
| `chebfun3/test_zerofunction` | `pass` | 4/4 | 0.274s |
| `chebfun3t/test_battery` | `pass` | 40/40 | 7.169s |
| `chebfun3t/test_compose` | `pass` | 9/9 | 23.820s |
| `chebfun3t/test_constructor` | `runtime_error` | - | 60.019s |
| `chebfun3t/test_feval` | `pass` | 17/17 | 3.141s |
| `chebfun3t/test_get` | `pass` | 3/3 | 0.061s |
| `chebfun3t/test_ndf` | `pass` | 6/6 | 0.179s |
| `chebfun3t/test_sum3` | `pass` | 6/6 | 0.535s |
| `chebfun3v/test_arithmetic` | `pass` | 3/3 | 4.826s |
| `chebfun3v/test_compose` | `pass` | 10/10 | 8.942s |
| `chebfun3v/test_conj` | `pass` | 3/3 | 5.697s |
| `chebfun3v/test_constructor` | `pass` | 20/20 | 13.501s |
| `chebfun3v/test_constructor2` | `pass` | 4/4 | 10.425s |
| `chebfun3v/test_cross` | `pass` | 2/2 | 6.203s |
| `chebfun3v/test_curl` | `pass` | 2/2 | 0.806s |
| `chebfun3v/test_divergence` | `pass` | 3/3 | 3.866s |
| `chebfun3v/test_divgrad` | `pass` | 1/1 | 1.344s |
| `chebfun3v/test_dot` | `pass` | 2/2 | 5.763s |
| `chebfun3v/test_empty` | `pass` | 1/1 | 0.008s |
| `chebfun3v/test_imag` | `pass` | 3/3 | 6.681s |
| `chebfun3v/test_integral` | `pass` | 2/2 | 0.813s |
| `chebfun3v/test_integral2` | `pass` | 1/1 | 0.556s |
| `chebfun3v/test_isPeriodicTech` | `pass` | 4/4 | 0.234s |
| `chebfun3v/test_isreal` | `pass` | 3/3 | 0.695s |
| `chebfun3v/test_jacobian` | `pass` | 1/1 | 1.502s |
| `chebfun3v/test_laplacian` | `pass` | 6/6 | 1.848s |
| `chebfun3v/test_minandmax3est` | `pass` | 5/5 | 0.267s |
| `chebfun3v/test_quiver3` | `numerical_mismatch` | 0/1 | 0.154s |
| `chebfun3v/test_real` | `pass` | 3/3 | 3.119s |
| `chebfun3v/test_root` | `pass` | 2/2 | 1.163s |
| `chebfun3v/test_size` | `pass` | 2/2 | 0.261s |
| `chebfun3v/test_subsref` | `pass` | 10/10 | 7.398s |
| `chebfun3v/test_syntax` | `pass` | 6/6 | 5.040s |
| `chebfun3v/test_threecomponents` | `pass` | 20/20 | 12.364s |
| `chebfun3v/test_times` | `pass` | 10/10 | 4.519s |
| `chebfun3v/test_twocomponents` | `pass` | 15/15 | 2.829s |
| `chebfun3v/test_vertcat` | `pass` | 14/14 | 3.279s |
