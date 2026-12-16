# Chebfun Python-vs-MATLAB Parity Scoreboard (Milestone 7)

**Overall Pure-Python Test Files Passing:** **212 / 375 (56.5%)**  
**Subtests Passing (across completed files):** **2747 / 2797**

## Per-Suite Summary

| Suite | Python Pass | Pass Rate | Numerical Mismatch | Missing Builtin | Runtime Error | Compile Error |
|---|---:|---:|---:|---:|---:|---:|
| `bndfun` | 12 / 14 | 85.7% | 2 | 0 | 0 | 0 |
| `chebfun` | 53 / 166 | 31.9% | 10 | 15 | 88 | 0 |
| `chebtech` | 52 / 55 | 94.5% | 3 | 0 | 0 | 0 |
| `chebtech1` | 6 / 6 | 100.0% | 0 | 0 | 0 | 0 |
| `chebtech2` | 6 / 6 | 100.0% | 0 | 0 | 0 | 0 |
| `classicfun` | 11 / 12 | 91.7% | 1 | 0 | 0 | 0 |
| `misc` | 16 / 52 | 30.8% | 2 | 14 | 20 | 0 |
| `trigtech` | 48 / 53 | 90.6% | 4 | 0 | 1 | 0 |
| `unbndfun` | 8 / 11 | 72.7% | 1 | 0 | 2 | 0 |

## Remaining Failures by Category

### `numerical_mismatch` (23)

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
- `chebfun/test_le`: 9/10 subtests passed (failed indices: `[10]`)
- `chebfun/test_lt`: 9/10 subtests passed (failed indices: `[10]`)
- `chebfun/test_nodots`: 4/7 subtests passed (failed indices: `[2, 5, 7]`)
- `chebfun/test_not`: 5/9 subtests passed (failed indices: `[1, 5, 6, 9]`)
- `chebfun/test_realpow`: 7/8 subtests passed (failed indices: `[6]`)
- `chebfun/test_simplify`: 1/3 subtests passed (failed indices: `[1, 2]`)
- `misc/test_cheb2leg`: 10/12 subtests passed (failed indices: `[9, 11]`)
- `misc/test_leg2cheb`: 10/14 subtests passed (failed indices: `[9, 10, 13, 14]`)

### `missing_builtin` (29)

- `chebfun/test_bvp4c`: `NameError: name 'bvpinit' is not defined @ test_bvp4c.py:22`
- `chebfun/test_bvp5c`: `NameError: name 'bvpinit' is not defined @ test_bvp5c.py:22`
- `chebfun/test_comet`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_comet.py:22`
- `chebfun/test_comet3`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_comet3.py:25`
- `chebfun/test_deltaOps`: `NameError: name 'deltafun' is not defined @ dirac.py:93`
- `chebfun/test_gmres`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'gmres' @ test_gmres.py:26`
- `chebfun/test_ivp`: `NameError: name 'vdp1' is not defined @ test_ivp.py:17`
- `chebfun/test_join`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'join' @ test_join.py:27`
- `chebfun/test_plot`: `NameError: name 'deltafun' is not defined @ dirac.py:93`
- `chebfun/test_plot_xylim`: `NameError: name 'figure' is not defined @ test_plot_xylim.py:20`
- `chebfun/test_plotcoeffs`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_plotcoeffs.py:25`
- `chebfun/test_removeDeltas`: `NameError: name 'deltafun' is not defined @ dirac.py:93`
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
- `misc/test_randnfun2`: `NameError: name 'randnfun2' is not defined @ test_randnfun2.py:20`
- `misc/test_randnfundisk`: `NameError: name 'randnfundisk' is not defined @ test_randnfundisk.py:20`
- `misc/test_randnfunsphere`: `NameError: name 'randnfunsphere' is not defined @ test_randnfunsphere.py:20`
- `misc/test_scribble`: `NameError: name 'scribble' is not defined @ test_scribble.py:24`
- `misc/test_ultra2ultra`: `NameError: name 'ultracoeffs' is not defined @ test_ultra2ultra.py:25`

### `runtime_error` (111)

- `trigtech/test_feval`: `ValueError: operands could not be broadcast together with shapes (1,2,0) (1,2) @ array.py:904`
- `unbndfun/test_compose`: `AttributeError: 'chebtech2' object has no attribute 'onefun' @ context.py:310`
- `unbndfun/test_sum`: `matlab_runtime_numpy.context.MatlabError: Cannot assign empty values to points. @ builtins.py:912`
- `chebfun/test_any`: `numpy.exceptions.AxisError: axis 2 is out of bounds for array of dimension 2 @ fromnumeric.py:99`
- `chebfun/test_arclength`: `TypeError: 'chebfun' object is not subscriptable @ array.py:770`
- `chebfun/test_assignColumns`: `matlab_runtime_numpy.context.MatlabError: Cannot assign empty values to points. @ builtins.py:912`
- `chebfun/test_atan2`: `matlab_runtime_numpy.context.MatlabError: Inputs ust be real. @ builtins.py:912`
- `chebfun/test_besselj`: `matlab_runtime_numpy.context.MatlabError: Conversion to numeric from chebfun is not possible. @ builtins.py:912`
- `chebfun/test_cell2quasi`: `matlab_runtime_numpy.context.MatlabError: Conversion to numeric from chebfun is not possible. @ builtins.py:912`
- `chebfun/test_cf`: `ValueError: shape mismatch: value array of shape (0,) could not be broadcast to indexing result of shape (1,) @ array.py:692`
- `chebfun/test_chebcoeffs`: `AttributeError: No MATLAB method or function 'chebpoly' found for arguments @ context.py:248`
- `chebfun/test_chebfun_lu`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_chebpade`: `TypeError: unsupported operand type(s) for *: 'float' and 'LazySymbol' @ array.py:976`
- `chebfun/test_chebpoly`: `matlab_runtime_numpy.context.MatlabError: The first argument must be a vector of nonnegative integers. @ builtins.py:912`
- `chebfun/test_compose_binary`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_compose_chebfuns`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_compose_unary`: `_TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:28`
- `chebfun/test_constructor_equi`: `TypeError: '<=' not supported between instances of 'slice' and 'float' @ array.py:1148`
- `chebfun/test_constructor_inputs`: `AttributeError: No MATLAB method or function 'chebpoly' found for arguments @ context.py:248`
- `chebfun/test_conv`: `ValueError: cannot reshape array of size 0 into shape (2,1,1) @ array.py:747`
- `chebfun/test_cov`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_cumsum`: `matlab_runtime_numpy.context.MatlabError: Cannot evaluate chebfun for non-numeric type. @ builtins.py:912`
- `chebfun/test_defineInterval`: `ValueError: cannot reshape array of size 0 into shape (1,1,1) @ array.py:747`
- `chebfun/test_diag`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_dlt`: `ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)->(n?,m?) (size 10 is different from 0) @ array.py:977`
- `chebfun/test_ellipj`: `AttributeError: No MATLAB method or function 'ellipj' found for arguments @ context.py:248`
- `chebfun/test_ellipke`: `matlab_runtime_numpy.context.MatlabError: No MATLAB method or function 'ellipke' found for arguments @ stdlib.py:1445`
- `chebfun/test_end`: `OverflowError: cannot convert float infinity to integer @ array.py:280`
- `chebfun/test_erfX`: `AttributeError: No MATLAB method or function 'compose' found for arguments @ context.py:248`
- `chebfun/test_extractColumns`: `matlab_runtime_numpy.context.MatlabError: Cannot evaluate chebfun for non-numeric type. @ builtins.py:912`
- `chebfun/test_find`: `IndexError: Linear index 1 exceeds array size 0 @ array.py:443`
- `chebfun/test_fix`: `TypeError: ufunc 'trunc' not supported for the input types, and the inputs could not be safely coerced to any supported types according to the casting rule ''safe'' @ builtins.py:704`
- `chebfun/test_floor`: `TypeError: ufunc 'floor' not supported for the input types, and the inputs could not be safely coerced to any supported types according to the casting rule ''safe'' @ builtins.py:681`
- `chebfun/test_fracCalc`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_fred`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_get`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_horzcat`: `AttributeError: 'numpy.ndarray' object has no attribute 'domain' @ context.py:320`
- `chebfun/test_idlt`: `ValueError: Expected square matrix, got a1.shape=(10, 10, 0) @ _basic.py:214`
- `chebfun/test_innerProduct`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_interp1`: `AttributeError: No MATLAB method or function 'interp1' found for arguments @ context.py:248`
- `chebfun/test_inv`: `TypeError: inv() takes 1 positional argument but 4 were given @ test_inv.py:25`
- `chebfun/test_jaccoeffs`: `RecursionError: maximum recursion depth exceeded @ array.py:127`
- `chebfun/test_kron`: `AttributeError: chebfunpref has no preference 'cheb2Prefs' @ prefs.py:133`
- `chebfun/test_kronOp`: `TypeError: kron() takes 2 positional arguments but 3 were given @ test_kronOp.py:37`
- `chebfun/test_legcoeffs`: `ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)->(n?,m?) (size 2 is different from 11) @ array.py:977`
- `chebfun/test_log`: `AttributeError: No MATLAB method or function 'reallog' found for arguments @ context.py:248`
- `chebfun/test_logical`: `AttributeError: 'numpy.ndarray' object has no attribute 'pointValues' @ context.py:320`
- `chebfun/test_mat2cell`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_max`: `ValueError: Improper number of dimensions to norm. @ _linalg.py:2871`
- `chebfun/test_mean`: `matlab_runtime_numpy.context.MatlabError: == does not support array-valued CHEBFUN objects. @ builtins.py:912`
- `chebfun/test_min`: `ValueError: Improper number of dimensions to norm. @ _linalg.py:2871`
- `chebfun/test_minandmax`: `matlab_runtime_numpy.context.MatlabError: Function returned NaN value. @ builtins.py:912`
- `chebfun/test_mldivide`: `RecursionError: maximum recursion depth exceeded @ context.py:217`
- `chebfun/test_mrdivide`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_mtimes`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_nextpow2`: `_TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:28`
- `chebfun/test_norm`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_null`: `ValueError: object arrays are not supported @ _util.py:412`
- `chebfun/test_or`: `TypeError: 'numpy.ndarray' object is not callable @ builtins.py:849`
- `chebfun/test_orth`: `ValueError: object arrays are not supported @ _util.py:412`
- `chebfun/test_pchip`: `AttributeError: No MATLAB method or function 'pchip' found for arguments @ context.py:248`
- `chebfun/test_permute`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_plus`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_polyfit`: `TypeError: polyfit() missing 1 required positional argument: 'n' @ test_polyfit.py:23`
- `chebfun/test_polyfitL1`: `_TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:28`
- `chebfun/test_polyval`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_power`: `TypeError: '<' not supported between instances of 'chebfun' and 'int' @ array.py:1048`
- `chebfun/test_prod`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_qr`: `numpy._core._exceptions._UFuncInputCastingError: Cannot cast ufunc 'svd' input from dtype('O') to dtype('float64') with casting rule 'same_kind' @ _linalg.py:1850`
- `chebfun/test_range`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_rdivide`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_realsqrt`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_residue`: `AttributeError: No MATLAB method or function 'residue' found for arguments @ context.py:248`
- `chebfun/test_restrict`: `ValueError: cannot reshape array of size 0 into shape (4,1,1) @ array.py:747`
- `chebfun/test_roots`: `_TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:28`
- `chebfun/test_round`: `ValueError: Improper number of dimensions to norm. @ _linalg.py:2871`
- `chebfun/test_sign`: `_TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:28`
- `chebfun/test_spline`: `AttributeError: No MATLAB method or function 'spline' found for arguments @ context.py:248`
- `chebfun/test_sqrt`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_subspace`: `matlab_runtime_numpy.context.MatlabError: Cannot evaluate chebfun for non-numeric type. @ builtins.py:912`
- `chebfun/test_subsref`: `ValueError: zip() argument 2 is longer than argument 1 @ builtins.py:953`
- `chebfun/test_sum`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_times`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `chebfun/test_trig`: `AttributeError: No MATLAB method or function 'compose' found for arguments @ context.py:248`
- `chebfun/test_trigcasting`: `TypeError: 'chebfun' object is not subscriptable @ array.py:770`
- `chebfun/test_trigpade`: `ValueError: Expected scalar (size 1), got array with shape (1, 3) @ array.py:95`
- `chebfun/test_trigratinterp`: `ValueError: Expected scalar (size 1), got array with shape (1, 3) @ array.py:95`
- `chebfun/test_trigremez`: `IndexError: Index 1 exceeds array dimension size 0 @ array.py:305`
- `chebfun/test_truncate`: `AttributeError: No MATLAB method or function 'chebpoly' found for arguments @ context.py:248`
- `chebfun/test_vectorCheck`: `matlab_runtime_numpy.context.MatlabError: module 'matlab_runtime_numpy' has no attribute 'quadgk' @ stdlib.py:1445`
- `chebfun/test_volt`: `AttributeError: 'numpy.ndarray' object has no attribute 'funs' @ context.py:320`
- `misc/test_besselroots`: `TypeError: 'numpy.ndarray' object is not callable @ test_besselroots.py:26`
- `misc/test_blowup`: `matlab_runtime_numpy.context.MatlabError: operands could not be broadcast together with shapes (1,20,0) (1,20) @ stdlib.py:1445`
- `misc/test_coeffs2vals`: `ValueError: too many values to unpack (expected 2) @ array.py:697`
- `misc/test_hermpoly`: `matlab_runtime_numpy.context.MatlabError: Cannot evaluate chebfun for non-numeric type. @ builtins.py:912`
- `misc/test_jac2jac`: `NotImplementedError: adding a nonzero scalar to a sparse array is not supported @ _base.py:832`
- `misc/test_jacpts`: `TypeError: 'numpy.ndarray' object is not callable @ jacpts.py:654`
- `misc/test_lagpoly`: `matlab_runtime_numpy.context.MatlabError: Cannot evaluate chebfun for non-numeric type. @ builtins.py:912`
- `misc/test_lobpts`: `ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)->(n?,m?) (size 1 is different from 8) @ array.py:977`
- `misc/test_minimax`: `IndexError: Index 1 exceeds array dimension size 0 @ array.py:305`
- `misc/test_pde15s`: `matlab_runtime_numpy.context.MatlabError: name 'pdeset' is not defined @ stdlib.py:1445`
- `misc/test_pswf`: `matlab_runtime_numpy.context.MatlabError: Cannot evaluate chebfun for non-numeric type. @ builtins.py:912`
- `misc/test_pswfpts`: `matlab_runtime_numpy.context.MatlabError: Cannot evaluate chebfun for non-numeric type. @ builtins.py:912`
- `misc/test_quantumstates`: `AttributeError: No MATLAB method or function 'quantumstates' found for arguments @ context.py:248`
- `misc/test_radaupts`: `ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)->(n?,m?) (size 1 is different from 8) @ array.py:977`
- `misc/test_randnfun`: `ValueError: The truth value of an empty array is ambiguous. Use `array.size > 0` to check that an array is not empty. @ array.py:768`
- `misc/test_ratinterp`: `TypeError: unsupported operand type(s) for *: 'float' and 'LazySymbol' @ array.py:976`
- `misc/test_smoothie`: `TypeError: unsupported operand type(s) for /: 'LazySymbol' and 'int' @ _methods.py:178`
- `misc/test_splitting`: `matlab_runtime_numpy.context.MatlabError: operands could not be broadcast together with shapes (1,20,0) (1,20) @ stdlib.py:1445`
- `misc/test_ultrapoly`: `TypeError: '<=' not supported between instances of 'slice' and 'float' @ array.py:1148`
- `misc/test_ultrapts`: `TypeError: 'numpy.ndarray' object is not callable @ ultrapts.py:714`

## Full Test Matrix

| Test | Python Status | Python Subtests | Python Time |
|---|---|---:|---:|
| `chebtech1/test_alias` | `pass` | 11/11 | 0.008s |
| `chebtech1/test_chebpts` | `pass` | 11/11 | 0.003s |
| `chebtech1/test_coeffs2vals` | `pass` | 14/14 | 0.004s |
| `chebtech1/test_constructor` | `pass` | 9/9 | 0.027s |
| `chebtech1/test_extrapolate` | `pass` | 3/3 | 0.002s |
| `chebtech1/test_vals2coeffs` | `pass` | 14/14 | 0.003s |
| `chebtech2/test_alias` | `pass` | 11/11 | 0.004s |
| `chebtech2/test_chebpts` | `pass` | 11/11 | 0.002s |
| `chebtech2/test_coeffs2vals` | `pass` | 8/8 | 0.002s |
| `chebtech2/test_constructor` | `pass` | 18/18 | 0.050s |
| `chebtech2/test_extrapolate` | `pass` | 9/9 | 0.004s |
| `chebtech2/test_vals2coeffs` | `pass` | 8/8 | 0.002s |
| `chebtech/test_abs` | `pass` | 8/8 | 0.071s |
| `chebtech/test_alias` | `pass` | 18/18 | 1.387s |
| `chebtech/test_angles` | `pass` | 2/2 | 0.002s |
| `chebtech/test_any` | `pass` | 8/8 | 0.016s |
| `chebtech/test_assignColumns` | `pass` | 3/3 | 12.390s |
| `chebtech/test_bary` | `pass` | 4/4 | 0.004s |
| `chebtech/test_cell2mat` | `pass` | 2/2 | 0.032s |
| `chebtech/test_chebTcoeffs2chebUcoeffs` | `pass` | 3/3 | 0.001s |
| `chebtech/test_clenshaw` | `pass` | 5/5 | 0.001s |
| `chebtech/test_compose` | `pass` | 44/44 | 0.541s |
| `chebtech/test_conj` | `pass` | 4/4 | 0.035s |
| `chebtech/test_cumsum` | `pass` | 16/16 | 4.627s |
| `chebtech/test_diff` | `pass` | 32/32 | 0.162s |
| `chebtech/test_extractBoundaryRoots` | `pass` | 18/18 | 0.233s |
| `chebtech/test_feval` | `pass` | 18/18 | 4.601s |
| `chebtech/test_fliplr` | `pass` | 4/4 | 0.029s |
| `chebtech/test_flipud` | `pass` | 8/8 | 0.071s |
| `chebtech/test_happinessCheck` | `pass` | 18/18 | 0.056s |
| `chebtech/test_imag` | `pass` | 8/8 | 0.056s |
| `chebtech/test_innerProduct` | `pass` | 22/22 | 0.150s |
| `chebtech/test_isempty` | `pass` | 10/10 | 0.032s |
| `chebtech/test_isequal` | `pass` | 10/10 | 0.035s |
| `chebtech/test_isfinite` | `pass` | 8/8 | 0.009s |
| `chebtech/test_isinf` | `pass` | 8/8 | 0.008s |
| `chebtech/test_isnan` | `pass` | 10/10 | 0.010s |
| `chebtech/test_isreal` | `pass` | 12/12 | 0.052s |
| `chebtech/test_iszero` | `pass` | 10/10 | 0.004s |
| `chebtech/test_legcoeffs` | `pass` | 4/4 | 0.007s |
| `chebtech/test_length` | `pass` | 6/6 | 0.021s |
| `chebtech/test_mat2cell` | `pass` | 4/4 | 0.033s |
| `chebtech/test_max` | `pass` | 16/16 | 0.192s |
| `chebtech/test_min` | `pass` | 16/16 | 0.157s |
| `chebtech/test_minandmax` | `pass` | 16/16 | 0.346s |
| `chebtech/test_minus` | `pass` | 42/42 | 15.539s |
| `chebtech/test_mldivide` | `pass` | 12/12 | 0.073s |
| `chebtech/test_mrdivide` | `pass` | 18/18 | 0.084s |
| `chebtech/test_mtimes` | `numerical_mismatch` | 22/24 | 0.057s |
| `chebtech/test_plus` | `pass` | 46/46 | 15.642s |
| `chebtech/test_poly` | `pass` | 10/10 | 0.023s |
| `chebtech/test_prolong` | `pass` | 14/14 | 0.533s |
| `chebtech/test_qr` | `numerical_mismatch` | 80/88 | 4.735s |
| `chebtech/test_quadpts` | `numerical_mismatch` | 17/18 | 0.003s |
| `chebtech/test_rdivide` | `pass` | 30/30 | 4.768s |
| `chebtech/test_real` | `pass` | 8/8 | 0.057s |
| `chebtech/test_restrict` | `pass` | 22/22 | 0.463s |
| `chebtech/test_roots` | `pass` | 24/24 | 1.052s |
| `chebtech/test_sample` | `pass` | 6/6 | 0.013s |
| `chebtech/test_scaleInvariance` | `pass` | 8/8 | 1.566s |
| `chebtech/test_sign` | `pass` | 8/8 | 0.062s |
| `chebtech/test_simplify` | `pass` | 28/28 | 12.049s |
| `chebtech/test_size` | `pass` | 6/6 | 0.022s |
| `chebtech/test_sum` | `pass` | 22/22 | 4.114s |
| `chebtech/test_times` | `pass` | 50/50 | 18.067s |
| `chebtech/test_trigcoeffs` | `pass` | 24/24 | 0.636s |
| `chebtech/test_turbo` | `pass` | 20/20 | 0.071s |
| `trigtech/test_abs` | `pass` | 4/4 | 0.021s |
| `trigtech/test_alias` | `pass` | 26/26 | 0.230s |
| `trigtech/test_any` | `pass` | 4/4 | 0.007s |
| `trigtech/test_assignColumns` | `pass` | 4/4 | 6.327s |
| `trigtech/test_cell2mat` | `pass` | 1/1 | 0.012s |
| `trigtech/test_circconv` | `pass` | 4/4 | 0.146s |
| `trigtech/test_coeffs2vals` | `pass` | 15/15 | 0.004s |
| `trigtech/test_compose` | `pass` | 11/11 | 0.300s |
| `trigtech/test_conj` | `pass` | 3/3 | 0.028s |
| `trigtech/test_constructor` | `numerical_mismatch` | 7/9 | 6.476s |
| `trigtech/test_cumsum` | `pass` | 9/9 | 0.351s |
| `trigtech/test_diff` | `pass` | 17/17 | 0.548s |
| `trigtech/test_diffmat` | `pass` | 10/10 | 0.492s |
| `trigtech/test_feval` | `runtime_error` | - | 0.085s |
| `trigtech/test_fliplr` | `pass` | 2/2 | 0.009s |
| `trigtech/test_flipud` | `pass` | 3/3 | 0.034s |
| `trigtech/test_happinessCheck` | `pass` | 6/6 | 0.013s |
| `trigtech/test_imag` | `pass` | 4/4 | 0.029s |
| `trigtech/test_innerProduct` | `pass` | 11/11 | 0.107s |
| `trigtech/test_isempty` | `pass` | 5/5 | 0.228s |
| `trigtech/test_isequal` | `pass` | 5/5 | 0.262s |
| `trigtech/test_isfinite` | `pass` | 4/4 | 12.925s |
| `trigtech/test_isinf` | `pass` | 4/4 | 0.008s |
| `trigtech/test_isnan` | `pass` | 5/5 | 0.007s |
| `trigtech/test_isreal` | `pass` | 6/6 | 0.111s |
| `trigtech/test_iszero` | `pass` | 5/5 | 0.002s |
| `trigtech/test_length` | `pass` | 3/3 | 11.930s |
| `trigtech/test_mat2cell` | `pass` | 2/2 | 0.034s |
| `trigtech/test_max` | `pass` | 7/7 | 0.949s |
| `trigtech/test_min` | `pass` | 7/7 | 0.960s |
| `trigtech/test_minandmax` | `pass` | 7/7 | 1.004s |
| `trigtech/test_minus` | `pass` | 21/21 | 7.561s |
| `trigtech/test_mldivide` | `pass` | 6/6 | 0.035s |
| `trigtech/test_mrdivide` | `pass` | 9/9 | 6.688s |
| `trigtech/test_mtimes` | `numerical_mismatch` | 13/14 | 0.088s |
| `trigtech/test_plus` | `pass` | 23/23 | 20.542s |
| `trigtech/test_poly` | `pass` | 5/5 | 0.018s |
| `trigtech/test_prolong` | `pass` | 11/11 | 0.023s |
| `trigtech/test_qr` | `pass` | 20/20 | 0.083s |
| `trigtech/test_quadpts` | `pass` | 8/8 | 0.002s |
| `trigtech/test_rdivide` | `pass` | 13/13 | 13.053s |
| `trigtech/test_real` | `pass` | 4/4 | 0.201s |
| `trigtech/test_restrict` | `pass` | 9/9 | 0.106s |
| `trigtech/test_roots` | `numerical_mismatch` | 6/7 | 0.734s |
| `trigtech/test_sample` | `pass` | 3/3 | 0.011s |
| `trigtech/test_scaleInvariance` | `pass` | 2/2 | 0.010s |
| `trigtech/test_sign` | `pass` | 4/4 | 0.018s |
| `trigtech/test_simplify` | `pass` | 13/13 | 6.058s |
| `trigtech/test_size` | `pass` | 3/3 | 0.021s |
| `trigtech/test_sum` | `pass` | 11/11 | 2.822s |
| `trigtech/test_times` | `pass` | 23/23 | 10.047s |
| `trigtech/test_trigcoeffs` | `pass` | 15/15 | 0.024s |
| `trigtech/test_vals2coeffs` | `numerical_mismatch` | 9/10 | 0.003s |
| `classicfun/test_isempty` | `pass` | 7/7 | 0.084s |
| `classicfun/test_isequal` | `pass` | 10/10 | 0.104s |
| `classicfun/test_mat2cell` | `pass` | 7/7 | 0.056s |
| `classicfun/test_max` | `pass` | 8/8 | 0.124s |
| `classicfun/test_min` | `pass` | 8/8 | 0.123s |
| `classicfun/test_minandmax` | `pass` | 10/10 | 0.535s |
| `classicfun/test_minus` | `pass` | 22/22 | 13.405s |
| `classicfun/test_mtimes` | `numerical_mismatch` | 12/13 | 0.059s |
| `classicfun/test_plus` | `pass` | 23/23 | 12.943s |
| `classicfun/test_rdivide` | `pass` | 15/15 | 9.994s |
| `classicfun/test_roots` | `pass` | 11/11 | 0.386s |
| `classicfun/test_times` | `pass` | 26/26 | 15.859s |
| `bndfun/test_changeMap` | `pass` | 4/4 | 0.021s |
| `bndfun/test_compose` | `pass` | 9/9 | 0.210s |
| `bndfun/test_constructor` | `pass` | 6/6 | 0.039s |
| `bndfun/test_createMap` | `pass` | 2/2 | 0.001s |
| `bndfun/test_cumsum` | `pass` | 9/9 | 9.680s |
| `bndfun/test_diff` | `pass` | 16/16 | 0.177s |
| `bndfun/test_feval` | `pass` | 10/10 | 6.585s |
| `bndfun/test_innerProduct` | `numerical_mismatch` | 11/12 | 0.197s |
| `bndfun/test_mldivide` | `pass` | 6/6 | 0.052s |
| `bndfun/test_mrdivide` | `pass` | 9/9 | 0.075s |
| `bndfun/test_poly` | `pass` | 5/5 | 0.015s |
| `bndfun/test_qr` | `pass` | 19/19 | 0.137s |
| `bndfun/test_restrict` | `pass` | 15/15 | 0.766s |
| `bndfun/test_sum` | `numerical_mismatch` | 11/12 | 6.370s |
| `unbndfun/test_changeMap` | `pass` | 4/4 | 0.046s |
| `unbndfun/test_compose` | `runtime_error` | - | 0.049s |
| `unbndfun/test_constructor` | `pass` | 16/16 | 0.195s |
| `unbndfun/test_createMap` | `pass` | 3/3 | 0.002s |
| `unbndfun/test_cumsum` | `pass` | 7/7 | 0.130s |
| `unbndfun/test_diff` | `numerical_mismatch` | 13/14 | 0.286s |
| `unbndfun/test_innerProduct` | `pass` | 3/3 | 0.112s |
| `unbndfun/test_mldivide` | `pass` | 1/1 | 0.037s |
| `unbndfun/test_mrdivide` | `pass` | 2/2 | 0.029s |
| `unbndfun/test_restrict` | `pass` | 7/7 | 0.325s |
| `unbndfun/test_sum` | `runtime_error` | - | 0.339s |
| `chebfun/test_aaa` | `pass` | 42/42 | 8.652s |
| `chebfun/test_aaatrig` | `pass` | 46/46 | 2.551s |
| `chebfun/test_abs` | `numerical_mismatch` | 72/78 | 1.808s |
| `chebfun/test_addBreaks` | `pass` | 2/2 | 0.057s |
| `chebfun/test_addBreaksAtRoots` | `pass` | 6/6 | 1.595s |
| `chebfun/test_airy` | `pass` | 8/8 | 0.080s |
| `chebfun/test_all` | `pass` | 6/6 | 0.134s |
| `chebfun/test_and` | `pass` | 12/12 | 1.331s |
| `chebfun/test_any` | `runtime_error` | - | 0.102s |
| `chebfun/test_arclength` | `runtime_error` | - | 5.996s |
| `chebfun/test_assignColumns` | `runtime_error` | - | 0.116s |
| `chebfun/test_atan2` | `runtime_error` | - | 0.042s |
| `chebfun/test_besselh` | `numerical_mismatch` | 10/12 | 6.603s |
| `chebfun/test_besselj` | `runtime_error` | - | 0.473s |
| `chebfun/test_besselyk` | `numerical_mismatch` | 14/16 | 13.027s |
| `chebfun/test_bvp4c` | `missing_builtin` | - | 0.004s |
| `chebfun/test_bvp5c` | `missing_builtin` | - | 0.003s |
| `chebfun/test_cell2quasi` | `runtime_error` | - | 0.007s |
| `chebfun/test_cf` | `runtime_error` | - | 0.031s |
| `chebfun/test_changeTech` | `numerical_mismatch` | 2/4 | 0.038s |
| `chebfun/test_chebcoeffs` | `runtime_error` | - | 6.107s |
| `chebfun/test_chebfun_lu` | `runtime_error` | - | 0.024s |
| `chebfun/test_chebpade` | `runtime_error` | - | 0.045s |
| `chebfun/test_chebpoly` | `runtime_error` | - | 0.043s |
| `chebfun/test_circconv` | `pass` | 4/4 | 0.064s |
| `chebfun/test_comet` | `missing_builtin` | - | 0.021s |
| `chebfun/test_comet3` | `missing_builtin` | - | 0.041s |
| `chebfun/test_complex` | `pass` | 12/12 | 0.123s |
| `chebfun/test_compose_binary` | `runtime_error` | - | 18.569s |
| `chebfun/test_compose_chebfuns` | `runtime_error` | - | 0.532s |
| `chebfun/test_compose_unary` | `runtime_error` | - | 25.009s |
| `chebfun/test_constructor_basic` | `pass` | 24/24 | 2.958s |
| `chebfun/test_constructor_basic_periodic` | `pass` | 18/18 | 4.443s |
| `chebfun/test_constructor_equi` | `runtime_error` | - | 0.010s |
| `chebfun/test_constructor_inputs` | `runtime_error` | - | 12.223s |
| `chebfun/test_constructor_inputs_periodic` | `pass` | 8/8 | 0.074s |
| `chebfun/test_constructor_singfun` | `pass` | 17/17 | 1.012s |
| `chebfun/test_constructor_splitting` | `pass` | 10/10 | 2.371s |
| `chebfun/test_constructor_turbo` | `pass` | 7/7 | 0.234s |
| `chebfun/test_constructor_unbndfun` | `pass` | 15/15 | 0.220s |
| `chebfun/test_conv` | `runtime_error` | - | 0.177s |
| `chebfun/test_cov` | `runtime_error` | - | 0.214s |
| `chebfun/test_cummax` | `pass` | 5/5 | 0.143s |
| `chebfun/test_cummin` | `pass` | 5/5 | 0.132s |
| `chebfun/test_cumsum` | `runtime_error` | - | 13.732s |
| `chebfun/test_dct` | `pass` | 32/32 | 0.018s |
| `chebfun/test_defineInterval` | `runtime_error` | - | 0.012s |
| `chebfun/test_definePoint` | `pass` | 13/13 | 0.203s |
| `chebfun/test_deltaOps` | `missing_builtin` | - | 0.015s |
| `chebfun/test_deriv` | `pass` | 8/8 | 0.079s |
| `chebfun/test_diag` | `runtime_error` | - | 0.020s |
| `chebfun/test_diff` | `pass` | 11/11 | 1.240s |
| `chebfun/test_dlt` | `runtime_error` | - | 0.008s |
| `chebfun/test_doubleLength` | `pass` | 7/7 | 0.069s |
| `chebfun/test_dst` | `pass` | 32/32 | 0.015s |
| `chebfun/test_ellipj` | `runtime_error` | - | 0.020s |
| `chebfun/test_ellipke` | `runtime_error` | - | 0.006s |
| `chebfun/test_end` | `runtime_error` | - | 0.007s |
| `chebfun/test_eq` | `pass` | 8/8 | 0.162s |
| `chebfun/test_erfX` | `runtime_error` | - | 0.184s |
| `chebfun/test_exp` | `pass` | 2/2 | 0.054s |
| `chebfun/test_extractColumns` | `runtime_error` | - | 0.018s |
| `chebfun/test_feval` | `pass` | 35/35 | 4.290s |
| `chebfun/test_find` | `runtime_error` | - | 0.075s |
| `chebfun/test_fix` | `runtime_error` | - | 0.135s |
| `chebfun/test_fliplr` | `pass` | 11/11 | 0.522s |
| `chebfun/test_flipud` | `pass` | 11/11 | 0.520s |
| `chebfun/test_floor` | `runtime_error` | - | 0.113s |
| `chebfun/test_fracCalc` | `runtime_error` | - | 0.022s |
| `chebfun/test_fred` | `runtime_error` | - | 1.298s |
| `chebfun/test_get` | `runtime_error` | - | 0.039s |
| `chebfun/test_getValuesAtBreakpoints` | `pass` | 6/6 | 0.110s |
| `chebfun/test_gmres` | `missing_builtin` | - | 0.011s |
| `chebfun/test_horzcat` | `runtime_error` | - | 0.065s |
| `chebfun/test_hypot` | `pass` | 2/2 | 0.063s |
| `chebfun/test_idlt` | `runtime_error` | - | 0.008s |
| `chebfun/test_imag` | `pass` | 6/6 | 0.170s |
| `chebfun/test_innerProduct` | `runtime_error` | - | 2.084s |
| `chebfun/test_interp1` | `runtime_error` | - | 0.004s |
| `chebfun/test_inv` | `runtime_error` | - | 0.021s |
| `chebfun/test_isempty` | `pass` | 13/13 | 0.084s |
| `chebfun/test_isequal` | `pass` | 10/10 | 0.813s |
| `chebfun/test_isfinite` | `pass` | 6/6 | 0.641s |
| `chebfun/test_isinf` | `pass` | 6/6 | 0.643s |
| `chebfun/test_isnan` | `pass` | 8/8 | 0.673s |
| `chebfun/test_iszero` | `pass` | 14/14 | 0.677s |
| `chebfun/test_ivp` | `missing_builtin` | - | 0.002s |
| `chebfun/test_jaccoeffs` | `runtime_error` | - | 0.026s |
| `chebfun/test_join` | `missing_builtin` | - | 0.019s |
| `chebfun/test_kron` | `runtime_error` | - | 0.002s |
| `chebfun/test_kronOp` | `runtime_error` | - | 0.018s |
| `chebfun/test_le` | `numerical_mismatch` | 9/10 | 0.220s |
| `chebfun/test_legcoeffs` | `runtime_error` | - | 0.050s |
| `chebfun/test_log` | `runtime_error` | - | 0.112s |
| `chebfun/test_logical` | `runtime_error` | - | 0.008s |
| `chebfun/test_lt` | `numerical_mismatch` | 9/10 | 0.218s |
| `chebfun/test_mat2cell` | `runtime_error` | - | 0.139s |
| `chebfun/test_max` | `runtime_error` | - | 0.629s |
| `chebfun/test_mean` | `runtime_error` | - | 0.039s |
| `chebfun/test_merge` | `pass` | 14/14 | 13.838s |
| `chebfun/test_min` | `runtime_error` | - | 0.571s |
| `chebfun/test_minandmax` | `runtime_error` | - | 4.209s |
| `chebfun/test_minus` | `pass` | 17/17 | 0.251s |
| `chebfun/test_mldivide` | `runtime_error` | - | 0.038s |
| `chebfun/test_mrdivide` | `runtime_error` | - | 0.014s |
| `chebfun/test_mtimes` | `runtime_error` | - | 0.230s |
| `chebfun/test_ne` | `pass` | 10/10 | 0.180s |
| `chebfun/test_nextpow2` | `runtime_error` | - | 25.007s |
| `chebfun/test_nodots` | `numerical_mismatch` | 4/7 | 0.079s |
| `chebfun/test_norm` | `runtime_error` | - | 1.079s |
| `chebfun/test_not` | `numerical_mismatch` | 5/9 | 0.655s |
| `chebfun/test_null` | `runtime_error` | - | 0.017s |
| `chebfun/test_or` | `runtime_error` | - | 1.347s |
| `chebfun/test_orth` | `runtime_error` | - | 0.015s |
| `chebfun/test_overlap` | `pass` | 7/7 | 2.370s |
| `chebfun/test_pchip` | `runtime_error` | - | 0.003s |
| `chebfun/test_permute` | `runtime_error` | - | 0.006s |
| `chebfun/test_pinv` | `pass` | 5/5 | 0.108s |
| `chebfun/test_plot` | `missing_builtin` | - | 0.185s |
| `chebfun/test_plot_xylim` | `missing_builtin` | - | 0.003s |
| `chebfun/test_plotcoeffs` | `missing_builtin` | - | 0.036s |
| `chebfun/test_plus` | `runtime_error` | - | 0.348s |
| `chebfun/test_points` | `pass` | 2/2 | 0.006s |
| `chebfun/test_polyfit` | `runtime_error` | - | 0.005s |
| `chebfun/test_polyfitL1` | `runtime_error` | - | 25.010s |
| `chebfun/test_polyval` | `runtime_error` | - | 0.018s |
| `chebfun/test_power` | `runtime_error` | - | 0.047s |
| `chebfun/test_prod` | `runtime_error` | - | 0.089s |
| `chebfun/test_qr` | `runtime_error` | - | 0.007s |
| `chebfun/test_range` | `runtime_error` | - | 0.025s |
| `chebfun/test_rdivide` | `runtime_error` | - | 0.047s |
| `chebfun/test_real` | `pass` | 6/6 | 0.161s |
| `chebfun/test_realpow` | `numerical_mismatch` | 7/8 | 0.039s |
| `chebfun/test_realsqrt` | `runtime_error` | - | 0.070s |
| `chebfun/test_removeDeltas` | `missing_builtin` | - | 0.010s |
| `chebfun/test_repmat` | `pass` | 2/2 | 0.020s |
| `chebfun/test_residue` | `runtime_error` | - | 0.010s |
| `chebfun/test_restrict` | `runtime_error` | - | 0.149s |
| `chebfun/test_roots` | `runtime_error` | - | 25.011s |
| `chebfun/test_round` | `runtime_error` | - | 0.402s |
| `chebfun/test_sign` | `runtime_error` | - | 25.007s |
| `chebfun/test_simplify` | `numerical_mismatch` | 1/3 | 0.101s |
| `chebfun/test_spline` | `runtime_error` | - | 0.004s |
| `chebfun/test_splitting_abs` | `pass` | 14/14 | 2.362s |
| `chebfun/test_sqrt` | `runtime_error` | - | 12.345s |
| `chebfun/test_subspace` | `runtime_error` | - | 0.044s |
| `chebfun/test_subsref` | `runtime_error` | - | 0.010s |
| `chebfun/test_sum` | `runtime_error` | - | 0.109s |
| `chebfun/test_svd` | `pass` | 7/7 | 0.075s |
| `chebfun/test_tan` | `pass` | 1/1 | 0.029s |
| `chebfun/test_times` | `runtime_error` | - | 0.348s |
| `chebfun/test_trig` | `runtime_error` | - | 0.043s |
| `chebfun/test_trigcasting` | `runtime_error` | - | 0.007s |
| `chebfun/test_trigcoeffs` | `pass` | 5/5 | 0.045s |
| `chebfun/test_trigpade` | `runtime_error` | - | 0.012s |
| `chebfun/test_trigratinterp` | `runtime_error` | - | 0.014s |
| `chebfun/test_trigremez` | `runtime_error` | - | 0.348s |
| `chebfun/test_truncate` | `runtime_error` | - | 0.028s |
| `chebfun/test_tweakDomain` | `pass` | 6/6 | 0.040s |
| `chebfun/test_ultracoeffs` | `missing_builtin` | - | 0.006s |
| `chebfun/test_unwrap` | `pass` | 5/5 | 0.072s |
| `chebfun/test_var` | `pass` | 3/3 | 0.092s |
| `chebfun/test_vectorCheck` | `runtime_error` | - | 0.040s |
| `chebfun/test_vertcat` | `missing_builtin` | - | 0.005s |
| `chebfun/test_volt` | `runtime_error` | - | 0.673s |
| `chebfun/test_waterfall` | `missing_builtin` | - | 0.003s |
| `misc/test_bary` | `pass` | 14/14 | 0.019s |
| `misc/test_besselroots` | `runtime_error` | - | 0.004s |
| `misc/test_blowup` | `runtime_error` | - | 0.008s |
| `misc/test_cheb2jac` | `pass` | 4/4 | 0.117s |
| `misc/test_cheb2leg` | `numerical_mismatch` | 10/12 | 0.438s |
| `misc/test_chebpoly` | `missing_builtin` | - | 0.005s |
| `misc/test_chebpolyval` | `pass` | 2/2 | 17.556s |
| `misc/test_chebpolyvalm` | `missing_builtin` | - | 0.004s |
| `misc/test_chebvar` | `missing_builtin` | - | 0.002s |
| `misc/test_coeffs2vals` | `runtime_error` | - | 0.018s |
| `misc/test_conformal` | `missing_builtin` | - | 0.009s |
| `misc/test_conformal2` | `missing_builtin` | - | 0.113s |
| `misc/test_cumsummat` | `pass` | 6/6 | 0.004s |
| `misc/test_diffmat` | `pass` | 62/62 | 0.344s |
| `misc/test_fov` | `missing_builtin` | - | 0.002s |
| `misc/test_gpr` | `missing_builtin` | - | 0.003s |
| `misc/test_hermpoly` | `runtime_error` | - | 0.017s |
| `misc/test_hermpts` | `pass` | 15/15 | 0.029s |
| `misc/test_inufft` | `missing_builtin` | - | 0.005s |
| `misc/test_isSubset` | `pass` | 8/8 | 0.002s |
| `misc/test_jac2cheb` | `pass` | 4/4 | 0.051s |
| `misc/test_jac2jac` | `runtime_error` | - | 0.012s |
| `misc/test_jacpoly` | `pass` | 3/3 | 0.011s |
| `misc/test_jacpts` | `runtime_error` | - | 0.119s |
| `misc/test_lagpoly` | `runtime_error` | - | 0.015s |
| `misc/test_lagpts` | `pass` | 14/14 | 17.608s |
| `misc/test_lebesgue` | `pass` | 11/11 | 0.502s |
| `misc/test_leg2cheb` | `numerical_mismatch` | 10/14 | 1.088s |
| `misc/test_legpoly` | `missing_builtin` | - | 0.067s |
| `misc/test_legpts` | `pass` | 30/30 | 0.022s |
| `misc/test_lobpts` | `runtime_error` | - | 0.050s |
| `misc/test_minimax` | `runtime_error` | - | 0.020s |
| `misc/test_nufft` | `pass` | 18/18 | 4.951s |
| `misc/test_nufft2` | `pass` | 1/1 | 0.763s |
| `misc/test_padeapprox` | `pass` | 3/3 | 0.004s |
| `misc/test_pde15s` | `runtime_error` | - | 0.011s |
| `misc/test_pswf` | `runtime_error` | - | 0.010s |
| `misc/test_pswfpts` | `runtime_error` | - | 0.011s |
| `misc/test_quantumstates` | `runtime_error` | - | 0.007s |
| `misc/test_radaupts` | `runtime_error` | - | 0.076s |
| `misc/test_randnfun` | `runtime_error` | - | 0.019s |
| `misc/test_randnfun2` | `missing_builtin` | - | 0.001s |
| `misc/test_randnfundisk` | `missing_builtin` | - | 0.001s |
| `misc/test_randnfunsphere` | `missing_builtin` | - | 0.001s |
| `misc/test_ratinterp` | `runtime_error` | - | 0.028s |
| `misc/test_scribble` | `missing_builtin` | - | 0.001s |
| `misc/test_smoothie` | `runtime_error` | - | 0.003s |
| `misc/test_splitting` | `runtime_error` | - | 0.094s |
| `misc/test_trigBary` | `pass` | 9/9 | 0.197s |
| `misc/test_ultra2ultra` | `missing_builtin` | - | 0.007s |
| `misc/test_ultrapoly` | `runtime_error` | - | 0.022s |
| `misc/test_ultrapts` | `runtime_error` | - | 0.016s |
