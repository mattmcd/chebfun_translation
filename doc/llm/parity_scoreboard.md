# Chebfun Python-vs-MATLAB Parity Scoreboard (Milestone 6)

**Overall Pure-Python Test Files Passing:** **58 / 67 (86.6%)**  
**Subtests Passing (across completed files):** **856 / 870**

## Per-Suite Summary

| Suite | Python Pass | Pass Rate | Numerical Mismatch | Missing Builtin | Runtime Error | Compile Error | MATLAB R2026a Pass |
|---|---:|---:|---:|---:|---:|---:|---:|
| `chebtech` | 46 / 55 | 83.6% | 4 | 0 | 5 | 0 | 52 / 55 |
| `chebtech1` | 6 / 6 | 100.0% | 0 | 0 | 0 | 0 | 6 / 6 |
| `chebtech2` | 6 / 6 | 100.0% | 0 | 0 | 0 | 0 | 6 / 6 |

## Remaining Failures by Category

### `numerical_mismatch` (4)

- `chebtech/test_alias`: 11/18 subtests passed (failed indices: `[3, 7, 11, 12, 13, 17, 18]`)
- `chebtech/test_mtimes`: 22/24 subtests passed (failed indices: `[23, 24]`)
- `chebtech/test_quadpts`: 17/18 subtests passed (failed indices: `[1]`)
- `chebtech/test_turbo`: 16/20 subtests passed (failed indices: `[1, 2, 7, 8]`)

### `runtime_error` (5)

- `chebtech/test_cell2mat`: `matlab_runtime_numpy.context.MatlabError: Incompatible operation between objects.\nMake sure functions are of the same type. @ builtins.py:763`
- `chebtech/test_compose`: `TypeError: loop of ufunc does not support argument 0 of type method which has no callable sin method @ builtins.py:458`
- `chebtech/test_happinessCheck`: `ValueError: Expected scalar (size 1), got array with shape (1, 0) @ array.py:76`
- `chebtech/test_qr`: `TypeError: Chebfun.__init__() takes from 1 to 3 positional arguments but 5 were given @ _lazy.py:25`
- `chebtech/test_scaleInvariance`: `ValueError: operands could not be broadcast together with shapes (10204,1) (65537,1) @ array.py:679`

## Full Test Matrix

| Test | Python Status | Python Subtests | Python Time | MATLAB R2026a | MATLAB Subtests |
|---|---|---:|---:|---|---:|
| `chebtech1/test_alias` | `pass` | 11/11 | 0.029s | `pass` | 11/11 |
| `chebtech1/test_chebpts` | `pass` | 11/11 | 0.002s | `pass` | 11/11 |
| `chebtech1/test_coeffs2vals` | `pass` | 14/14 | 0.002s | `pass` | 14/14 |
| `chebtech1/test_constructor` | `pass` | 9/9 | 0.022s | `pass` | 9/9 |
| `chebtech1/test_extrapolate` | `pass` | 3/3 | 0.001s | `pass` | 3/3 |
| `chebtech1/test_vals2coeffs` | `pass` | 14/14 | 0.002s | `pass` | 14/14 |
| `chebtech2/test_alias` | `pass` | 11/11 | 0.003s | `pass` | 11/11 |
| `chebtech2/test_chebpts` | `pass` | 11/11 | 0.001s | `pass` | 11/11 |
| `chebtech2/test_coeffs2vals` | `pass` | 8/8 | 0.001s | `pass` | 8/8 |
| `chebtech2/test_constructor` | `pass` | 18/18 | 0.041s | `pass` | 18/18 |
| `chebtech2/test_extrapolate` | `pass` | 9/9 | 0.002s | `pass` | 9/9 |
| `chebtech2/test_vals2coeffs` | `pass` | 8/8 | 0.001s | `pass` | 8/8 |
| `chebtech/test_abs` | `pass` | 8/8 | 0.059s | `pass` | 8/8 |
| `chebtech/test_alias` | `numerical_mismatch` | 11/18 | 0.976s | `pass` | 18/18 |
| `chebtech/test_angles` | `pass` | 2/2 | 0.001s | `pass` | 2/2 |
| `chebtech/test_any` | `pass` | 8/8 | 0.013s | `pass` | 8/8 |
| `chebtech/test_assignColumns` | `pass` | 3/3 | 10.019s | `pass` | 3/3 |
| `chebtech/test_bary` | `pass` | 4/4 | 0.003s | `pass` | 4/4 |
| `chebtech/test_cell2mat` | `runtime_error` | - | 0.015s | `pass` | 2/2 |
| `chebtech/test_chebTcoeffs2chebUcoeffs` | `pass` | 3/3 | 0.000s | `pass` | 3/3 |
| `chebtech/test_clenshaw` | `pass` | 5/5 | 0.001s | `pass` | 5/5 |
| `chebtech/test_compose` | `runtime_error` | - | 0.050s | `crash` | - |
| `chebtech/test_conj` | `pass` | 4/4 | 0.028s | `pass` | 4/4 |
| `chebtech/test_cumsum` | `pass` | 16/16 | 3.921s | `pass` | 16/16 |
| `chebtech/test_diff` | `pass` | 32/32 | 0.134s | `pass` | 32/32 |
| `chebtech/test_extractBoundaryRoots` | `pass` | 18/18 | 0.194s | `pass` | 18/18 |
| `chebtech/test_feval` | `pass` | 18/18 | 3.095s | `pass` | 18/18 |
| `chebtech/test_fliplr` | `pass` | 4/4 | 0.025s | `pass` | 4/4 |
| `chebtech/test_flipud` | `pass` | 8/8 | 0.061s | `pass` | 8/8 |
| `chebtech/test_happinessCheck` | `runtime_error` | - | 0.022s | `fail` | 17/18 |
| `chebtech/test_imag` | `pass` | 8/8 | 0.047s | `pass` | 8/8 |
| `chebtech/test_innerProduct` | `pass` | 22/22 | 0.130s | `pass` | 22/22 |
| `chebtech/test_isempty` | `pass` | 10/10 | 0.027s | `pass` | 10/10 |
| `chebtech/test_isequal` | `pass` | 10/10 | 0.030s | `pass` | 10/10 |
| `chebtech/test_isfinite` | `pass` | 8/8 | 0.007s | `pass` | 8/8 |
| `chebtech/test_isinf` | `pass` | 8/8 | 0.007s | `pass` | 8/8 |
| `chebtech/test_isnan` | `pass` | 10/10 | 0.007s | `pass` | 10/10 |
| `chebtech/test_isreal` | `pass` | 12/12 | 0.044s | `pass` | 12/12 |
| `chebtech/test_iszero` | `pass` | 10/10 | 0.001s | `pass` | 10/10 |
| `chebtech/test_legcoeffs` | `pass` | 4/4 | 0.004s | `pass` | 4/4 |
| `chebtech/test_length` | `pass` | 6/6 | 0.011s | `pass` | 6/6 |
| `chebtech/test_mat2cell` | `pass` | 4/4 | 0.028s | `pass` | 4/4 |
| `chebtech/test_max` | `pass` | 16/16 | 0.166s | `pass` | 16/16 |
| `chebtech/test_min` | `pass` | 16/16 | 0.136s | `pass` | 16/16 |
| `chebtech/test_minandmax` | `pass` | 16/16 | 0.313s | `pass` | 16/16 |
| `chebtech/test_minus` | `pass` | 42/42 | 13.576s | `pass` | 42/42 |
| `chebtech/test_mldivide` | `pass` | 12/12 | 0.066s | `pass` | 12/12 |
| `chebtech/test_mrdivide` | `pass` | 18/18 | 0.078s | `pass` | 18/18 |
| `chebtech/test_mtimes` | `numerical_mismatch` | 22/24 | 0.050s | `pass` | 24/24 |
| `chebtech/test_plus` | `pass` | 46/46 | 14.390s | `pass` | 46/46 |
| `chebtech/test_poly` | `pass` | 10/10 | 0.020s | `pass` | 10/10 |
| `chebtech/test_prolong` | `pass` | 14/14 | 0.493s | `pass` | 14/14 |
| `chebtech/test_qr` | `runtime_error` | - | 0.503s | `pass` | 88/88 |
| `chebtech/test_quadpts` | `numerical_mismatch` | 17/18 | 0.001s | `pass` | 18/18 |
| `chebtech/test_rdivide` | `pass` | 30/30 | 4.375s | `crash` | - |
| `chebtech/test_real` | `pass` | 8/8 | 0.048s | `pass` | 8/8 |
| `chebtech/test_restrict` | `pass` | 22/22 | 0.399s | `pass` | 22/22 |
| `chebtech/test_roots` | `pass` | 24/24 | 0.905s | `pass` | 24/24 |
| `chebtech/test_sample` | `pass` | 6/6 | 0.010s | `pass` | 6/6 |
| `chebtech/test_scaleInvariance` | `runtime_error` | - | 3.947s | `pass` | 8/8 |
| `chebtech/test_sign` | `pass` | 8/8 | 0.052s | `pass` | 8/8 |
| `chebtech/test_simplify` | `pass` | 28/28 | 10.211s | `pass` | 28/28 |
| `chebtech/test_size` | `pass` | 6/6 | 0.014s | `pass` | 6/6 |
| `chebtech/test_sum` | `pass` | 22/22 | 2.864s | `pass` | 22/22 |
| `chebtech/test_times` | `pass` | 50/50 | 14.015s | `pass` | 50/50 |
| `chebtech/test_trigcoeffs` | `pass` | 24/24 | 0.544s | `pass` | 24/24 |
| `chebtech/test_turbo` | `numerical_mismatch` | 16/20 | 0.061s | `pass` | 20/20 |
