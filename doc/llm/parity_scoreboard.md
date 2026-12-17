# Chebfun Python-vs-MATLAB Parity Scoreboard (chebfun_m8)

**Overall Pure-Python Test Files Passing:** **455 / 595 (76.5%)**  
**Subtests Passing (across completed files):** **5383 / 5505**

## Per-Suite Summary

| Suite | Python Pass | Pass Rate | Numerical Mismatch | Missing Builtin | Runtime Error | Compile Error |
|---|---:|---:|---:|---:|---:|---:|
| `adchebfun` | 24 / 26 | 92.3% | 2 | 0 | 0 | 0 |
| `bndfun` | 12 / 14 | 85.7% | 2 | 0 | 0 | 0 |
| `chebfun` | 111 / 166 | 66.9% | 10 | 13 | 32 | 0 |
| `chebmatrix` | 10 / 15 | 66.7% | 2 | 3 | 0 | 0 |
| `chebop` | 65 / 99 | 65.7% | 15 | 5 | 14 | 0 |
| `chebtech` | 53 / 55 | 96.4% | 2 | 0 | 0 | 0 |
| `chebtech1` | 6 / 6 | 100.0% | 0 | 0 | 0 | 0 |
| `chebtech2` | 6 / 6 | 100.0% | 0 | 0 | 0 | 0 |
| `classicfun` | 11 / 12 | 91.7% | 1 | 0 | 0 | 0 |
| `deltafun` | 17 / 19 | 89.5% | 1 | 0 | 1 | 0 |
| `functionalBlock` | 1 / 1 | 100.0% | 0 | 0 | 0 | 0 |
| `linop` | 22 / 27 | 81.5% | 1 | 2 | 2 | 0 |
| `misc` | 31 / 52 | 59.6% | 4 | 10 | 7 | 0 |
| `operatorBlock` | 1 / 1 | 100.0% | 0 | 0 | 0 | 0 |
| `singfun` | 19 / 24 | 79.2% | 3 | 0 | 2 | 0 |
| `treeVar` | 6 / 7 | 85.7% | 0 | 1 | 0 | 0 |
| `trigspec` | 1 / 1 | 100.0% | 0 | 0 | 0 | 0 |
| `trigtech` | 49 / 53 | 92.5% | 4 | 0 | 0 | 0 |
| `unbndfun` | 10 / 11 | 90.9% | 1 | 0 | 0 | 0 |

## Remaining Failures by Category

### `numerical_mismatch` (48)

- `adchebfun/test_trig1`: 22/24 subtests passed (failed indices: `[20, 23]`)
- `adchebfun/test_trig2`: 22/24 subtests passed (failed indices: `[5, 8]`)
- `bndfun/test_innerProduct`: 11/12 subtests passed (failed indices: `[6]`)
- `bndfun/test_sum`: 11/12 subtests passed (failed indices: `[3]`)
- `chebfun/test_abs`: 72/78 subtests passed (failed indices: `[12, 25, 38, 51, 64, 77]`)
- `chebfun/test_besselh`: 10/12 subtests passed (failed indices: `[5, 10]`)
- `chebfun/test_changeTech`: 2/4 subtests passed (failed indices: `[1, 3]`)
- `chebfun/test_deltaOps`: 3/6 subtests passed (failed indices: `[1, 2, 3]`)
- `chebfun/test_fix`: 6/7 subtests passed (failed indices: `[7]`)
- `chebfun/test_mldivide`: 8/9 subtests passed (failed indices: `[7]`)
- `chebfun/test_mrdivide`: 9/10 subtests passed (failed indices: `[6]`)
- `chebfun/test_nodots`: 6/7 subtests passed (failed indices: `[7]`)
- `chebfun/test_power`: 40/41 subtests passed (failed indices: `[23]`)
- `chebfun/test_trigcasting`: 13/22 subtests passed (failed indices: `[3, 4, 5, 6, 9, 10, 13, 18, 19]`)
- `chebmatrix/test_changeTech`: 7/13 subtests passed (failed indices: `[1, 2, 5, 6, 11, 12]`)
- `chebmatrix/test_flip`: 10/12 subtests passed (failed indices: `[3, 6]`)
- `chebop/test_autoVectorize`: 1/6 subtests passed (failed indices: `[1, 2, 3, 4, 5]`)
- `chebop/test_bcVectorInput`: 7/9 subtests passed (failed indices: `[1, 3]`)
- `chebop/test_determineDiscretization`: 2/12 subtests passed (failed indices: `[1, 2, 3, 4, 5, 6, 7, 8, 11, 12]`)
- `chebop/test_eigs_periodic`: 2/4 subtests passed (failed indices: `[2, 4]`)
- `chebop/test_eigs_system`: 2/4 subtests passed (failed indices: `[1, 3]`)
- `chebop/test_eigs_system2`: 3/6 subtests passed (failed indices: `[1, 3, 5]`)
- `chebop/test_expm`: 3/7 subtests passed (failed indices: `[1, 3, 4, 5]`)
- `chebop/test_linearize_init_fails`: 6/7 subtests passed (failed indices: `[6]`)
- `chebop/test_maxnorm`: 3/6 subtests passed (failed indices: `[2, 3, 6]`)
- `chebop/test_periodic`: 31/41 subtests passed (failed indices: `[6, 9, 11, 15, 20, 26, 29, 32, 35, 40]`)
- `chebop/test_periodic_nonlin`: 10/13 subtests passed (failed indices: `[4, 8, 12]`)
- `chebop/test_periodic_system`: 19/22 subtests passed (failed indices: `[1, 2, 3]`)
- `chebop/test_promote_functional`: 8/10 subtests passed (failed indices: `[8, 10]`)
- `chebop/test_uminusOp`: 0/4 subtests passed (failed indices: `[1, 2, 3, 4]`)
- `chebop/test_vectorizeOp`: 14/20 subtests passed (failed indices: `[3, 4, 5, 6, 8, 9]`)
- `chebtech/test_mtimes`: 22/24 subtests passed (failed indices: `[23, 24]`)
- `chebtech/test_quadpts`: 17/18 subtests passed (failed indices: `[1]`)
- `classicfun/test_mtimes`: 12/13 subtests passed (failed indices: `[12]`)
- `deltafun/test_feval`: 14/15 subtests passed (failed indices: `[11]`)
- `linop/test_eigsGeneralizedSys`: 3/6 subtests passed (failed indices: `[1, 3, 5]`)
- `misc/test_blowup`: 8/10 subtests passed (failed indices: `[7, 9]`)
- `misc/test_pswf`: 7/8 subtests passed (failed indices: `[8]`)
- `misc/test_randnfun`: 22/23 subtests passed (failed indices: `[2]`)
- `misc/test_ultrapts`: 39/40 subtests passed (failed indices: `[40]`)
- `singfun/test_chebcoeffs`: 3/4 subtests passed (failed indices: `[2]`)
- `singfun/test_compose`: 2/3 subtests passed (failed indices: `[2]`)
- `singfun/test_innerProduct`: 7/8 subtests passed (failed indices: `[6]`)
- `trigtech/test_constructor`: 8/9 subtests passed (failed indices: `[8]`)
- `trigtech/test_mtimes`: 13/14 subtests passed (failed indices: `[14]`)
- `trigtech/test_roots`: 6/7 subtests passed (failed indices: `[4]`)
- `trigtech/test_vals2coeffs`: 9/10 subtests passed (failed indices: `[10]`)
- `unbndfun/test_diff`: 13/14 subtests passed (failed indices: `[11]`)

### `missing_builtin` (34)

- `chebfun/test_bvp4c`: `NameError: name 'bvpinit' is not defined @ test_bvp4c.py:22`
- `chebfun/test_bvp5c`: `NameError: name 'bvpinit' is not defined @ test_bvp5c.py:22`
- `chebfun/test_comet`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_comet.py:22`
- `chebfun/test_comet3`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_comet3.py:25`
- `chebfun/test_compose_chebfuns`: `NameError: name 'cheb' is not defined @ test_compose_chebfuns.py:68`
- `chebfun/test_conv`: `NameError: name 'cheb' is not defined @ test_conv.py:126`
- `chebfun/test_ivp`: `NameError: name 'vdp1' is not defined @ test_ivp.py:17`
- `chebfun/test_mtimes`: `NameError: name 'chebfun2' is not defined @ mtimes.py:36`
- `chebfun/test_plot`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_plot.py:39`
- `chebfun/test_plot_xylim`: `NameError: name 'figure' is not defined @ test_plot_xylim.py:20`
- `chebfun/test_plotcoeffs`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_plotcoeffs.py:25`
- `chebfun/test_subsref`: `NameError: name 'chebfun2' is not defined @ test_subsref.py:94`
- `chebfun/test_waterfall`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_waterfall.py:20`
- `chebmatrix/test_plot`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_plot.py:19`
- `chebmatrix/test_plotcoeffs`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_plotcoeffs.py:16`
- `chebmatrix/test_waterfall`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_waterfall.py:21`
- `chebop/test_adjoint`: `NameError: inline: unknown symbol 'domain' @ stdlib.py:1886`
- `chebop/test_quiver`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_quiver.py:17`
- `chebop/test_stringConstructor`: `NameError: name 'stringParser' is not defined @ _class.py:61`
- `chebop/test_svds`: `NameError: inline: unknown symbol 'domain' @ stdlib.py:1886`
- `chebop/test_vdpIVP`: `NameError: name 'vdp1' is not defined @ test_vdpIVP.py:27`
- `linop/test_linopAdjoint`: `NameError: inline: unknown symbol 'domain' @ stdlib.py:1886`
- `linop/test_svds`: `NameError: inline: unknown symbol 'domain' @ stdlib.py:1886`
- `misc/test_chebpolyvalm`: `NameError: name 'polyvalm' is not defined @ test_chebpolyvalm.py:27`
- `misc/test_chebvar`: `NameError: name 'x' is not defined @ test_chebvar.py:21`
- `misc/test_conformal`: `NameError: name 'conformal' is not defined @ test_conformal.py:27`
- `misc/test_conformal2`: `NameError: name 'conformal2' is not defined @ test_conformal2.py:27`
- `misc/test_gpr`: `NameError: name 'gpr' is not defined @ test_gpr.py:20`
- `misc/test_legpoly`: `NameError: name 'legendre' is not defined @ test_legpoly.py:22`
- `misc/test_randnfun2`: `NameError: name 'randnfun2' is not defined @ test_randnfun2.py:20`
- `misc/test_randnfundisk`: `NameError: name 'randnfundisk' is not defined @ test_randnfundisk.py:20`
- `misc/test_randnfunsphere`: `NameError: name 'randnfunsphere' is not defined @ test_randnfunsphere.py:20`
- `misc/test_scribble`: `NameError: name 'scribble' is not defined @ test_scribble.py:24`
- `treeVar/test_plotTree`: `AttributeError: module 'matlab_runtime_numpy' has no attribute 'figure' @ test_plotTree.py:16`

### `runtime_error` (58)

- `chebfun/test_atan2`: `matlab_runtime_numpy.context.MatlabError: Inputs ust be real. @ builtins.py:1062`
- `chebfun/test_besselyk`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun/test_cf`: `ValueError: operands could not be broadcast together with shapes (0,0) (1,17) @ array.py:1079`
- `chebfun/test_chebcoeffs`: `AttributeError: No MATLAB method or function 'chebpoly' found for arguments @ context.py:404`
- `chebfun/test_chebpoly`: `matlab_runtime_numpy.context.MatlabError: The first argument must be a vector of nonnegative integers. @ builtins.py:1062`
- `chebfun/test_compose_binary`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun/test_compose_unary`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun/test_constructor_inputs`: `AttributeError: No MATLAB method or function 'chebpoly' found for arguments @ context.py:404`
- `chebfun/test_cumsum`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun/test_ellipj`: `AttributeError: No MATLAB method or function 'ellipj' found for arguments @ context.py:404`
- `chebfun/test_ellipke`: `AttributeError: No MATLAB method or function 'ellipke' found for arguments @ context.py:404`
- `chebfun/test_interp1`: `AttributeError: No MATLAB method or function 'interp1' found for arguments @ context.py:404`
- `chebfun/test_join`: `ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all() @ stdlib.py:1169`
- `chebfun/test_kron`: `AttributeError: chebfunpref has no preference 'cheb2Prefs' @ prefs.py:219`
- `chebfun/test_max`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun/test_merge`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun/test_min`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun/test_minandmax`: `matlab_runtime_numpy.context.MatlabError: Function returned NaN value. @ builtins.py:1062`
- `chebfun/test_nextpow2`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun/test_norm`: `matlab_runtime_numpy.context.MatlabError: CHEBFUN QR does not support unbounded domains. @ builtins.py:1062`
- `chebfun/test_pchip`: `AttributeError: No MATLAB method or function 'pchip' found for arguments @ context.py:404`
- `chebfun/test_polyfitL1`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun/test_range`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun/test_rdivide`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun/test_residue`: `AttributeError: No MATLAB method or function 'residue' found for arguments @ context.py:404`
- `chebfun/test_roots`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun/test_sign`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun/test_spline`: `AttributeError: No MATLAB method or function 'spline' found for arguments @ context.py:404`
- `chebfun/test_times`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebfun/test_truncate`: `AttributeError: No MATLAB method or function 'chebpoly' found for arguments @ context.py:404`
- `chebfun/test_ultracoeffs`: `ValueError: Expected scalar (size 1), got array with shape (0, 0) @ array.py:89`
- `chebfun/test_vectorCheck`: `matlab_runtime_numpy.context.MatlabError: module 'matlab_runtime_numpy' has no attribute 'quadgk' @ stdlib.py:1969`
- `chebop/test_basic_arithmetic`: `TypeError: ml_add() takes 2 positional arguments but 3 were given @ minus.py:14`
- `chebop/test_eigs_basic`: `AttributeError: No MATLAB method or function 'addConstraint' found for arguments @ context.py:404`
- `chebop/test_eigs_foxli`: `AttributeError: 'numpy.ndarray' object has no attribute 'jacobian' @ builtins.py:1012`
- `chebop/test_eigs_piecewise`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebop/test_firstOrderIntegralEqn`: `matlab_runtime_numpy.context.MatlabError: Dimension mismatch @ builtins.py:1062`
- `chebop/test_followpath`: `matlab_runtime_numpy.context.MatlabError: Matrix dimensions must agree. Use f.*g to multiply two ADCHEBFUN or CHEBFUN objects. @ builtins.py:1062`
- `chebop/test_gmres`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebop/test_intops`: `TypeError: test_intops.<locals>.<lambda>.<locals>.<lambda>() missing 1 required positional argument: 'y' @ array.py:396`
- `chebop/test_ivp_chebmatrix_syntax`: `matlab_runtime_numpy.context.MatlabError: Dimension mismatch @ builtins.py:1062`
- `chebop/test_mtimes`: `matlab_runtime_numpy.context.MatlabError: Operands must have the same size. @ builtins.py:1062`
- `chebop/test_null`: `matlab_runtime_numpy.context.MatlabError: tweakDomain does not support multiple quasimatrix inputs. @ builtins.py:1062`
- `chebop/test_pantograph`: `matlab_runtime_numpy.context.MatlabError: Matrix dimensions must agree. Use f.*g to multiply two ADCHEBFUN or CHEBFUN objects. @ builtins.py:1062`
- `chebop/test_pcg`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `chebop/test_shortPulses`: `AttributeError: 'numpy.ndarray' object has no attribute 'x' @ stdlib.py:3039`
- `deltafun/test_sum`: `ValueError: shape mismatch: value array of shape (0,) could not be broadcast to indexing result of shape (1,) @ array.py:753`
- `linop/test_iszero`: `AttributeError: 'numpy.ndarray' object has no attribute 'iszero' @ context.py:544`
- `linop/test_oldschool`: `IndexError: Linear index 8 exceeds array size 1 @ array.py:459`
- `misc/test_chebpolyval`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `misc/test_fov`: `ValueError: operands could not be broadcast together with shapes (1,51) (1,2) @ array.py:996`
- `misc/test_inufft`: `TypeError: unsupported operand type(s) for *: 'function' and 'complex' @ _interface.py:1118`
- `misc/test_lagpts`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `misc/test_pde15s`: `matlab_runtime_numpy.context.MatlabError: name 'odeset' is not defined @ stdlib.py:1969`
- `misc/test_quantumstates`: `matlab_runtime_numpy.context.MatlabError: Matrix dimensions must agree. @ builtins.py:1062`
- `misc/test_ratinterp`: `AttributeError: No MATLAB method or function 'residue' found for arguments @ context.py:404`
- `singfun/test_make`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`
- `singfun/test_singfun_constructor`: `__mp_main__._TestTimeoutError: Test exceeded per-file timeout @ run_parity_scoreboard.py:29`

## Full Test Matrix

| Test | Python Status | Python Subtests | Python Time |
|---|---|---:|---:|
| `adchebfun/test_airy` | `pass` | 6/6 | 0.989s |
| `adchebfun/test_bessel` | `pass` | 6/6 | 2.126s |
| `adchebfun/test_cumprodProd` | `pass` | 6/6 | 1.944s |
| `adchebfun/test_cumsumDiffSumMean` | `pass` | 27/27 | 1.418s |
| `adchebfun/test_deflationFun` | `pass` | 36/36 | 16.088s |
| `adchebfun/test_ellipj` | `pass` | 6/6 | 3.934s |
| `adchebfun/test_erf` | `pass` | 15/15 | 3.414s |
| `adchebfun/test_expLog` | `pass` | 18/18 | 3.522s |
| `adchebfun/test_fevalJump` | `pass` | 6/6 | 0.124s |
| `adchebfun/test_fred` | `pass` | 3/3 | 20.181s |
| `adchebfun/test_innerProduct` | `pass` | 15/15 | 0.565s |
| `adchebfun/test_linearityDetection` | `pass` | 12/12 | 0.813s |
| `adchebfun/test_lintest_rdivide` | `pass` | 15/15 | 0.607s |
| `adchebfun/test_lintest_times` | `pass` | 15/15 | 0.264s |
| `adchebfun/test_norm` | `pass` | 15/15 | 0.615s |
| `adchebfun/test_plusMinus` | `pass` | 30/30 | 1.408s |
| `adchebfun/test_pow2Sqrt` | `pass` | 6/6 | 1.244s |
| `adchebfun/test_power` | `pass` | 15/15 | 4.123s |
| `adchebfun/test_rdivide` | `pass` | 15/15 | 3.609s |
| `adchebfun/test_seed` | `pass` | 5/5 | 0.224s |
| `adchebfun/test_times` | `pass` | 15/15 | 1.044s |
| `adchebfun/test_trig1` | `numerical_mismatch` | 22/24 | 8.570s |
| `adchebfun/test_trig2` | `numerical_mismatch` | 22/24 | 8.461s |
| `adchebfun/test_trig3` | `pass` | 30/30 | 6.998s |
| `adchebfun/test_trig4` | `pass` | 33/33 | 6.677s |
| `adchebfun/test_volt` | `pass` | 3/3 | 9.521s |
| `bndfun/test_changeMap` | `pass` | 4/4 | 0.050s |
| `bndfun/test_compose` | `pass` | 9/9 | 0.542s |
| `bndfun/test_constructor` | `pass` | 6/6 | 0.101s |
| `bndfun/test_createMap` | `pass` | 2/2 | 0.001s |
| `bndfun/test_cumsum` | `pass` | 9/9 | 22.962s |
| `bndfun/test_diff` | `pass` | 16/16 | 0.422s |
| `bndfun/test_feval` | `pass` | 10/10 | 15.363s |
| `bndfun/test_innerProduct` | `numerical_mismatch` | 11/12 | 0.451s |
| `bndfun/test_mldivide` | `pass` | 6/6 | 0.095s |
| `bndfun/test_mrdivide` | `pass` | 9/9 | 0.252s |
| `bndfun/test_poly` | `pass` | 5/5 | 0.035s |
| `bndfun/test_qr` | `pass` | 19/19 | 0.319s |
| `bndfun/test_restrict` | `pass` | 15/15 | 1.742s |
| `bndfun/test_sum` | `numerical_mismatch` | 11/12 | 14.257s |
| `chebfun/test_aaa` | `pass` | 42/42 | 19.673s |
| `chebfun/test_aaatrig` | `pass` | 46/46 | 6.315s |
| `chebfun/test_abs` | `numerical_mismatch` | 72/78 | 2.916s |
| `chebfun/test_addBreaks` | `pass` | 2/2 | 0.088s |
| `chebfun/test_addBreaksAtRoots` | `pass` | 6/6 | 3.636s |
| `chebfun/test_airy` | `pass` | 8/8 | 0.148s |
| `chebfun/test_all` | `pass` | 6/6 | 0.398s |
| `chebfun/test_and` | `pass` | 12/12 | 3.815s |
| `chebfun/test_any` | `pass` | 16/16 | 1.514s |
| `chebfun/test_arclength` | `pass` | 6/6 | 23.521s |
| `chebfun/test_assignColumns` | `pass` | 30/30 | 0.720s |
| `chebfun/test_atan2` | `runtime_error` | - | 0.072s |
| `chebfun/test_besselh` | `numerical_mismatch` | 10/12 | 14.582s |
| `chebfun/test_besselj` | `pass` | 9/9 | 1.793s |
| `chebfun/test_besselyk` | `runtime_error` | - | 25.010s |
| `chebfun/test_bvp4c` | `missing_builtin` | - | 0.004s |
| `chebfun/test_bvp5c` | `missing_builtin` | - | 0.003s |
| `chebfun/test_cell2quasi` | `pass` | 1/1 | 0.008s |
| `chebfun/test_cf` | `runtime_error` | - | 0.362s |
| `chebfun/test_changeTech` | `numerical_mismatch` | 2/4 | 0.073s |
| `chebfun/test_chebcoeffs` | `runtime_error` | - | 12.350s |
| `chebfun/test_chebfun_lu` | `pass` | 8/8 | 0.233s |
| `chebfun/test_chebpade` | `pass` | 6/6 | 0.352s |
| `chebfun/test_chebpoly` | `runtime_error` | - | 0.075s |
| `chebfun/test_circconv` | `pass` | 4/4 | 0.142s |
| `chebfun/test_comet` | `missing_builtin` | - | 0.032s |
| `chebfun/test_comet3` | `missing_builtin` | - | 0.075s |
| `chebfun/test_complex` | `pass` | 12/12 | 0.215s |
| `chebfun/test_compose_binary` | `runtime_error` | - | 25.006s |
| `chebfun/test_compose_chebfuns` | `missing_builtin` | - | 14.078s |
| `chebfun/test_compose_unary` | `runtime_error` | - | 25.003s |
| `chebfun/test_constructor_basic` | `pass` | 24/24 | 6.345s |
| `chebfun/test_constructor_basic_periodic` | `pass` | 18/18 | 9.613s |
| `chebfun/test_constructor_equi` | `pass` | 11/11 | 0.297s |
| `chebfun/test_constructor_inputs` | `runtime_error` | - | 24.481s |
| `chebfun/test_constructor_inputs_periodic` | `pass` | 8/8 | 0.149s |
| `chebfun/test_constructor_singfun` | `pass` | 17/17 | 2.099s |
| `chebfun/test_constructor_splitting` | `pass` | 10/10 | 5.423s |
| `chebfun/test_constructor_turbo` | `pass` | 7/7 | 0.508s |
| `chebfun/test_constructor_unbndfun` | `pass` | 15/15 | 0.477s |
| `chebfun/test_conv` | `missing_builtin` | - | 4.586s |
| `chebfun/test_cov` | `pass` | 10/10 | 0.995s |
| `chebfun/test_cummax` | `pass` | 5/5 | 0.319s |
| `chebfun/test_cummin` | `pass` | 5/5 | 0.276s |
| `chebfun/test_cumsum` | `runtime_error` | - | 25.008s |
| `chebfun/test_dct` | `pass` | 32/32 | 0.032s |
| `chebfun/test_defineInterval` | `pass` | 17/17 | 1.139s |
| `chebfun/test_definePoint` | `pass` | 13/13 | 0.469s |
| `chebfun/test_deltaOps` | `numerical_mismatch` | 3/6 | 0.685s |
| `chebfun/test_deriv` | `pass` | 8/8 | 0.137s |
| `chebfun/test_diag` | `pass` | 3/3 | 0.244s |
| `chebfun/test_diff` | `pass` | 11/11 | 2.402s |
| `chebfun/test_dlt` | `pass` | 5/5 | 1.805s |
| `chebfun/test_doubleLength` | `pass` | 7/7 | 0.125s |
| `chebfun/test_dst` | `pass` | 32/32 | 0.018s |
| `chebfun/test_ellipj` | `runtime_error` | - | 0.130s |
| `chebfun/test_ellipke` | `runtime_error` | - | 0.057s |
| `chebfun/test_end` | `pass` | 12/12 | 1.492s |
| `chebfun/test_eq` | `pass` | 8/8 | 0.299s |
| `chebfun/test_erfX` | `pass` | 10/10 | 0.605s |
| `chebfun/test_exp` | `pass` | 2/2 | 0.105s |
| `chebfun/test_extractColumns` | `pass` | 4/4 | 0.079s |
| `chebfun/test_feval` | `pass` | 35/35 | 8.770s |
| `chebfun/test_find` | `pass` | 9/9 | 0.192s |
| `chebfun/test_fix` | `numerical_mismatch` | 6/7 | 0.577s |
| `chebfun/test_fliplr` | `pass` | 11/11 | 1.025s |
| `chebfun/test_flipud` | `pass` | 11/11 | 1.059s |
| `chebfun/test_floor` | `pass` | 7/7 | 0.535s |
| `chebfun/test_fracCalc` | `pass` | 7/7 | 0.465s |
| `chebfun/test_fred` | `pass` | 3/3 | 5.617s |
| `chebfun/test_get` | `pass` | 38/38 | 0.196s |
| `chebfun/test_getValuesAtBreakpoints` | `pass` | 6/6 | 0.218s |
| `chebfun/test_gmres` | `pass` | 2/2 | 0.127s |
| `chebfun/test_horzcat` | `pass` | 9/9 | 0.140s |
| `chebfun/test_hypot` | `pass` | 2/2 | 0.114s |
| `chebfun/test_idlt` | `pass` | 7/7 | 2.471s |
| `chebfun/test_imag` | `pass` | 6/6 | 0.324s |
| `chebfun/test_innerProduct` | `pass` | 9/9 | 4.785s |
| `chebfun/test_interp1` | `runtime_error` | - | 0.005s |
| `chebfun/test_inv` | `pass` | 48/48 | 12.676s |
| `chebfun/test_isempty` | `pass` | 13/13 | 0.170s |
| `chebfun/test_isequal` | `pass` | 10/10 | 1.796s |
| `chebfun/test_isfinite` | `pass` | 6/6 | 1.389s |
| `chebfun/test_isinf` | `pass` | 6/6 | 1.448s |
| `chebfun/test_isnan` | `pass` | 8/8 | 1.466s |
| `chebfun/test_iszero` | `pass` | 14/14 | 1.512s |
| `chebfun/test_ivp` | `missing_builtin` | - | 0.002s |
| `chebfun/test_jaccoeffs` | `pass` | 3/3 | 0.079s |
| `chebfun/test_join` | `runtime_error` | - | 0.044s |
| `chebfun/test_kron` | `runtime_error` | - | 0.002s |
| `chebfun/test_kronOp` | `pass` | 13/13 | 0.303s |
| `chebfun/test_le` | `pass` | 10/10 | 0.481s |
| `chebfun/test_legcoeffs` | `pass` | 6/6 | 0.146s |
| `chebfun/test_log` | `pass` | 5/5 | 0.275s |
| `chebfun/test_logical` | `pass` | 9/9 | 1.355s |
| `chebfun/test_lt` | `pass` | 10/10 | 0.525s |
| `chebfun/test_mat2cell` | `pass` | 36/36 | 0.472s |
| `chebfun/test_max` | `runtime_error` | - | 25.010s |
| `chebfun/test_mean` | `pass` | 18/18 | 3.894s |
| `chebfun/test_merge` | `runtime_error` | - | 25.006s |
| `chebfun/test_min` | `runtime_error` | - | 25.007s |
| `chebfun/test_minandmax` | `runtime_error` | - | 8.459s |
| `chebfun/test_minus` | `pass` | 17/17 | 0.524s |
| `chebfun/test_mldivide` | `numerical_mismatch` | 8/9 | 1.379s |
| `chebfun/test_mrdivide` | `numerical_mismatch` | 9/10 | 0.922s |
| `chebfun/test_mtimes` | `missing_builtin` | - | 0.854s |
| `chebfun/test_ne` | `pass` | 10/10 | 0.348s |
| `chebfun/test_nextpow2` | `runtime_error` | - | 25.009s |
| `chebfun/test_nodots` | `numerical_mismatch` | 6/7 | 0.228s |
| `chebfun/test_norm` | `runtime_error` | - | 5.406s |
| `chebfun/test_not` | `pass` | 9/9 | 1.299s |
| `chebfun/test_null` | `pass` | 5/5 | 0.075s |
| `chebfun/test_or` | `pass` | 12/12 | 2.705s |
| `chebfun/test_orth` | `pass` | 5/5 | 0.118s |
| `chebfun/test_overlap` | `pass` | 7/7 | 4.702s |
| `chebfun/test_pchip` | `runtime_error` | - | 0.004s |
| `chebfun/test_permute` | `pass` | 4/4 | 0.016s |
| `chebfun/test_pinv` | `pass` | 5/5 | 0.213s |
| `chebfun/test_plot` | `missing_builtin` | - | 0.409s |
| `chebfun/test_plot_xylim` | `missing_builtin` | - | 0.001s |
| `chebfun/test_plotcoeffs` | `missing_builtin` | - | 0.069s |
| `chebfun/test_plus` | `pass` | 34/34 | 6.809s |
| `chebfun/test_points` | `pass` | 2/2 | 0.008s |
| `chebfun/test_polyfit` | `pass` | 14/14 | 1.237s |
| `chebfun/test_polyfitL1` | `runtime_error` | - | 25.004s |
| `chebfun/test_polyval` | `pass` | 4/4 | 0.151s |
| `chebfun/test_power` | `numerical_mismatch` | 40/41 | 16.287s |
| `chebfun/test_prod` | `pass` | 18/18 | 0.437s |
| `chebfun/test_qr` | `pass` | 15/15 | 0.370s |
| `chebfun/test_range` | `runtime_error` | - | 25.006s |
| `chebfun/test_rdivide` | `runtime_error` | - | 25.005s |
| `chebfun/test_real` | `pass` | 6/6 | 0.313s |
| `chebfun/test_realpow` | `pass` | 8/8 | 0.120s |
| `chebfun/test_realsqrt` | `pass` | 8/8 | 0.311s |
| `chebfun/test_removeDeltas` | `pass` | 3/3 | 0.052s |
| `chebfun/test_repmat` | `pass` | 2/2 | 0.032s |
| `chebfun/test_residue` | `runtime_error` | - | 0.013s |
| `chebfun/test_restrict` | `pass` | 29/29 | 1.833s |
| `chebfun/test_roots` | `runtime_error` | - | 25.005s |
| `chebfun/test_round` | `pass` | 6/6 | 0.775s |
| `chebfun/test_sign` | `runtime_error` | - | 25.005s |
| `chebfun/test_simplify` | `pass` | 3/3 | 0.181s |
| `chebfun/test_spline` | `runtime_error` | - | 0.004s |
| `chebfun/test_splitting_abs` | `pass` | 14/14 | 4.211s |
| `chebfun/test_sqrt` | `pass` | 11/11 | 24.765s |
| `chebfun/test_subspace` | `pass` | 6/6 | 0.700s |
| `chebfun/test_subsref` | `missing_builtin` | - | 0.395s |
| `chebfun/test_sum` | `pass` | 36/36 | 3.596s |
| `chebfun/test_svd` | `pass` | 7/7 | 0.150s |
| `chebfun/test_tan` | `pass` | 1/1 | 0.052s |
| `chebfun/test_times` | `runtime_error` | - | 25.011s |
| `chebfun/test_trig` | `pass` | 37/37 | 1.403s |
| `chebfun/test_trigcasting` | `numerical_mismatch` | 13/22 | 1.449s |
| `chebfun/test_trigcoeffs` | `pass` | 5/5 | 0.061s |
| `chebfun/test_trigpade` | `pass` | 30/30 | 1.921s |
| `chebfun/test_trigratinterp` | `pass` | 23/23 | 0.288s |
| `chebfun/test_trigremez` | `pass` | 13/13 | 2.339s |
| `chebfun/test_truncate` | `runtime_error` | - | 0.048s |
| `chebfun/test_tweakDomain` | `pass` | 6/6 | 0.065s |
| `chebfun/test_ultracoeffs` | `runtime_error` | - | 0.032s |
| `chebfun/test_unwrap` | `pass` | 5/5 | 0.128s |
| `chebfun/test_var` | `pass` | 3/3 | 0.165s |
| `chebfun/test_vectorCheck` | `runtime_error` | - | 0.070s |
| `chebfun/test_vertcat` | `pass` | 7/7 | 0.057s |
| `chebfun/test_volt` | `pass` | 3/3 | 2.658s |
| `chebfun/test_waterfall` | `missing_builtin` | - | 0.003s |
| `chebmatrix/test_cellfun` | `pass` | 4/4 | 0.081s |
| `chebmatrix/test_changeTech` | `numerical_mismatch` | 7/13 | 0.428s |
| `chebmatrix/test_constructor` | `pass` | 4/4 | 0.026s |
| `chebmatrix/test_deal` | `pass` | 4/4 | 0.114s |
| `chebmatrix/test_flip` | `numerical_mismatch` | 10/12 | 0.125s |
| `chebmatrix/test_isNotMultOrDiff` | `pass` | 5/5 | 0.030s |
| `chebmatrix/test_length` | `pass` | 6/6 | 0.022s |
| `chebmatrix/test_matrixOutput` | `pass` | 5/5 | 0.286s |
| `chebmatrix/test_norm` | `pass` | 5/5 | 0.258s |
| `chebmatrix/test_plot` | `missing_builtin` | - | 0.012s |
| `chebmatrix/test_plotcoeffs` | `missing_builtin` | - | 0.002s |
| `chebmatrix/test_size` | `pass` | 6/6 | 0.019s |
| `chebmatrix/test_subsassgn` | `pass` | 2/2 | 0.001s |
| `chebmatrix/test_times` | `pass` | 4/4 | 0.236s |
| `chebmatrix/test_waterfall` | `missing_builtin` | - | 0.003s |
| `chebop/test_LorenzIVP` | `pass` | 1/1 | 1.720s |
| `chebop/test_adjoint` | `missing_builtin` | - | 0.407s |
| `chebop/test_autoVectorize` | `numerical_mismatch` | 1/6 | 0.282s |
| `chebop/test_basic_arithmetic` | `runtime_error` | - | 0.014s |
| `chebop/test_bc` | `pass` | 10/10 | 0.949s |
| `chebop/test_bcVectorInput` | `numerical_mismatch` | 7/9 | 1.703s |
| `chebop/test_bcsyntax` | `pass` | 1/1 | 0.003s |
| `chebop/test_carrier_C1` | `pass` | 2/2 | 4.332s |
| `chebop/test_carrier_C2` | `pass` | 2/2 | 4.354s |
| `chebop/test_carrier_US` | `pass` | 2/2 | 4.698s |
| `chebop/test_cellOperator` | `pass` | 1/1 | 0.226s |
| `chebop/test_chap21` | `pass` | 4/4 | 3.342s |
| `chebop/test_cumsum` | `pass` | 2/2 | 0.060s |
| `chebop/test_deflate_bratu` | `pass` | 2/2 | 2.152s |
| `chebop/test_deflate_herceg` | `pass` | 2/2 | 16.252s |
| `chebop/test_deflate_painleve` | `pass` | 2/2 | 3.588s |
| `chebop/test_determineDiscretization` | `numerical_mismatch` | 2/12 | 0.233s |
| `chebop/test_diff` | `pass` | 4/4 | 0.068s |
| `chebop/test_domain` | `pass` | 3/3 | 0.137s |
| `chebop/test_eigs_basic` | `runtime_error` | - | 0.001s |
| `chebop/test_eigs_drum` | `pass` | 2/2 | 1.031s |
| `chebop/test_eigs_foxli` | `runtime_error` | - | 0.011s |
| `chebop/test_eigs_orrsom` | `pass` | 6/6 | 4.445s |
| `chebop/test_eigs_periodic` | `numerical_mismatch` | 2/4 | 12.166s |
| `chebop/test_eigs_piecewise` | `runtime_error` | - | 25.005s |
| `chebop/test_eigs_schrodinger` | `pass` | 1/1 | 1.472s |
| `chebop/test_eigs_system` | `numerical_mismatch` | 2/4 | 3.574s |
| `chebop/test_eigs_system2` | `numerical_mismatch` | 3/6 | 4.690s |
| `chebop/test_ellipjODE` | `pass` | 2/2 | 0.974s |
| `chebop/test_exactInitial` | `pass` | 4/4 | 2.380s |
| `chebop/test_expm` | `numerical_mismatch` | 3/7 | 1.468s |
| `chebop/test_feval` | `pass` | 30/30 | 3.106s |
| `chebop/test_feval2` | `pass` | 3/3 | 0.836s |
| `chebop/test_firstOrderIntegralEqn` | `runtime_error` | - | 0.274s |
| `chebop/test_followpath` | `runtime_error` | - | 0.369s |
| `chebop/test_gmres` | `runtime_error` | - | 25.007s |
| `chebop/test_initialConditions` | `pass` | 14/14 | 0.786s |
| `chebop/test_intops` | `runtime_error` | - | 5.639s |
| `chebop/test_ivp` | `pass` | 1/1 | 0.140s |
| `chebop/test_ivp_chebmatrix_syntax` | `runtime_error` | - | 0.011s |
| `chebop/test_jump_scaled` | `pass` | 1/1 | 0.123s |
| `chebop/test_jumps_manual` | `pass` | 5/5 | 0.126s |
| `chebop/test_linearInit` | `pass` | 6/6 | 1.294s |
| `chebop/test_linearScalarODEs` | `pass` | 14/14 | 2.233s |
| `chebop/test_linearSystem1` | `pass` | 21/21 | 1.730s |
| `chebop/test_linearSystem2` | `pass` | 12/12 | 2.089s |
| `chebop/test_linearizationDimensions` | `pass` | 8/8 | 0.399s |
| `chebop/test_linearize` | `pass` | 9/9 | 1.089s |
| `chebop/test_linearize_init_fails` | `numerical_mismatch` | 6/7 | 0.281s |
| `chebop/test_manualNewton` | `pass` | 1/1 | 2.692s |
| `chebop/test_matrix` | `pass` | 8/8 | 0.212s |
| `chebop/test_maxnorm` | `numerical_mismatch` | 3/6 | 24.643s |
| `chebop/test_minres` | `pass` | 1/1 | 13.406s |
| `chebop/test_mtimes` | `runtime_error` | - | 0.154s |
| `chebop/test_multOutputs_simplify` | `pass` | 3/3 | 1.282s |
| `chebop/test_multipleOutputs` | `pass` | 16/16 | 14.824s |
| `chebop/test_nonlinSys1Breaks_C1` | `pass` | 3/3 | 3.213s |
| `chebop/test_nonlinSys1Breaks_C2` | `pass` | 3/3 | 3.111s |
| `chebop/test_nonlinSys1Breaks_US` | `pass` | 3/3 | 5.251s |
| `chebop/test_nonlinSys1_C1` | `pass` | 2/2 | 2.066s |
| `chebop/test_nonlinSys1_C2` | `pass` | 2/2 | 1.943s |
| `chebop/test_nonlinSys1_US` | `pass` | 2/2 | 3.347s |
| `chebop/test_nonlinSys2_C1` | `pass` | 2/2 | 1.848s |
| `chebop/test_nonlinSys2_C2` | `pass` | 2/2 | 1.812s |
| `chebop/test_nonlinSys2_US` | `pass` | 2/2 | 3.187s |
| `chebop/test_nonlinSysDampingBreaks_C1` | `pass` | 3/3 | 4.504s |
| `chebop/test_nonlinSysDampingBreaks_C2` | `pass` | 3/3 | 4.715s |
| `chebop/test_nonlinSysDampingBreaks_US` | `pass` | 3/3 | 7.631s |
| `chebop/test_nonlinSysDamping_C1` | `pass` | 2/2 | 4.950s |
| `chebop/test_nonlinSysDamping_C2` | `pass` | 2/2 | 4.985s |
| `chebop/test_nonlinSysDamping_US` | `pass` | 2/2 | 7.729s |
| `chebop/test_null` | `runtime_error` | - | 0.326s |
| `chebop/test_pantograph` | `runtime_error` | - | 1.521s |
| `chebop/test_paramODE` | `pass` | 2/2 | 1.360s |
| `chebop/test_paramODE_inBCs` | `pass` | 4/4 | 0.452s |
| `chebop/test_paramODE_linearization` | `pass` | 16/16 | 1.142s |
| `chebop/test_paramODE_nonlin_C1` | `pass` | 1/1 | 1.761s |
| `chebop/test_paramODE_nonlin_C2` | `pass` | 1/1 | 1.862s |
| `chebop/test_paramODE_nonlin_US` | `pass` | 1/1 | 2.338s |
| `chebop/test_pcg` | `runtime_error` | - | 25.008s |
| `chebop/test_periodic` | `numerical_mismatch` | 31/41 | 10.803s |
| `chebop/test_periodic_nonlin` | `numerical_mismatch` | 10/13 | 14.307s |
| `chebop/test_periodic_system` | `numerical_mismatch` | 19/22 | 15.878s |
| `chebop/test_promote_functional` | `numerical_mismatch` | 8/10 | 1.981s |
| `chebop/test_quiver` | `missing_builtin` | - | 0.004s |
| `chebop/test_scalarODE` | `pass` | 3/3 | 1.876s |
| `chebop/test_scalarODE_breakpoints` | `pass` | 4/4 | 5.516s |
| `chebop/test_scalarODE_damping` | `pass` | 3/3 | 9.167s |
| `chebop/test_scalarODE_sign` | `pass` | 4/4 | 4.231s |
| `chebop/test_shortPulses` | `runtime_error` | - | 1.617s |
| `chebop/test_stringConstructor` | `missing_builtin` | - | 0.001s |
| `chebop/test_svds` | `missing_builtin` | - | 0.118s |
| `chebop/test_system3` | `pass` | 1/1 | 0.894s |
| `chebop/test_uminusOp` | `numerical_mismatch` | 0/4 | 0.123s |
| `chebop/test_undampedNewton` | `pass` | 1/1 | 3.872s |
| `chebop/test_vdpIVP` | `missing_builtin` | - | 0.285s |
| `chebop/test_vectorizeOp` | `numerical_mismatch` | 14/20 | 1.601s |
| `chebop/test_wronskian` | `pass` | 4/4 | 0.518s |
| `chebop/test_zerothOrder` | `pass` | 3/3 | 5.044s |
| `chebtech/test_abs` | `pass` | 8/8 | 0.088s |
| `chebtech/test_alias` | `pass` | 18/18 | 1.711s |
| `chebtech/test_angles` | `pass` | 2/2 | 0.001s |
| `chebtech/test_any` | `pass` | 8/8 | 0.021s |
| `chebtech/test_assignColumns` | `pass` | 3/3 | 15.246s |
| `chebtech/test_bary` | `pass` | 4/4 | 0.004s |
| `chebtech/test_cell2mat` | `pass` | 2/2 | 0.038s |
| `chebtech/test_chebTcoeffs2chebUcoeffs` | `pass` | 3/3 | 0.001s |
| `chebtech/test_clenshaw` | `pass` | 5/5 | 0.001s |
| `chebtech/test_compose` | `pass` | 44/44 | 0.657s |
| `chebtech/test_conj` | `pass` | 4/4 | 0.041s |
| `chebtech/test_cumsum` | `pass` | 16/16 | 5.982s |
| `chebtech/test_diff` | `pass` | 32/32 | 0.194s |
| `chebtech/test_extractBoundaryRoots` | `pass` | 18/18 | 0.279s |
| `chebtech/test_feval` | `pass` | 18/18 | 4.580s |
| `chebtech/test_fliplr` | `pass` | 4/4 | 0.041s |
| `chebtech/test_flipud` | `pass` | 8/8 | 0.091s |
| `chebtech/test_happinessCheck` | `pass` | 18/18 | 0.075s |
| `chebtech/test_imag` | `pass` | 8/8 | 0.071s |
| `chebtech/test_innerProduct` | `pass` | 22/22 | 0.193s |
| `chebtech/test_isempty` | `pass` | 10/10 | 0.040s |
| `chebtech/test_isequal` | `pass` | 10/10 | 0.044s |
| `chebtech/test_isfinite` | `pass` | 8/8 | 0.010s |
| `chebtech/test_isinf` | `pass` | 8/8 | 0.010s |
| `chebtech/test_isnan` | `pass` | 10/10 | 0.011s |
| `chebtech/test_isreal` | `pass` | 12/12 | 0.066s |
| `chebtech/test_iszero` | `pass` | 10/10 | 0.002s |
| `chebtech/test_legcoeffs` | `pass` | 4/4 | 0.006s |
| `chebtech/test_length` | `pass` | 6/6 | 0.026s |
| `chebtech/test_mat2cell` | `pass` | 4/4 | 0.041s |
| `chebtech/test_max` | `pass` | 16/16 | 0.253s |
| `chebtech/test_min` | `pass` | 16/16 | 0.204s |
| `chebtech/test_minandmax` | `pass` | 16/16 | 0.437s |
| `chebtech/test_minus` | `pass` | 42/42 | 21.028s |
| `chebtech/test_mldivide` | `pass` | 12/12 | 0.089s |
| `chebtech/test_mrdivide` | `pass` | 18/18 | 0.107s |
| `chebtech/test_mtimes` | `numerical_mismatch` | 22/24 | 0.069s |
| `chebtech/test_plus` | `pass` | 46/46 | 21.174s |
| `chebtech/test_poly` | `pass` | 10/10 | 0.027s |
| `chebtech/test_prolong` | `pass` | 14/14 | 0.725s |
| `chebtech/test_qr` | `pass` | 88/88 | 6.148s |
| `chebtech/test_quadpts` | `numerical_mismatch` | 17/18 | 0.002s |
| `chebtech/test_rdivide` | `pass` | 30/30 | 6.712s |
| `chebtech/test_real` | `pass` | 8/8 | 0.075s |
| `chebtech/test_restrict` | `pass` | 22/22 | 0.641s |
| `chebtech/test_roots` | `pass` | 24/24 | 1.446s |
| `chebtech/test_sample` | `pass` | 6/6 | 0.015s |
| `chebtech/test_scaleInvariance` | `pass` | 8/8 | 2.095s |
| `chebtech/test_sign` | `pass` | 8/8 | 0.082s |
| `chebtech/test_simplify` | `pass` | 28/28 | 16.480s |
| `chebtech/test_size` | `pass` | 6/6 | 0.028s |
| `chebtech/test_sum` | `pass` | 22/22 | 4.604s |
| `chebtech/test_times` | `pass` | 50/50 | 22.901s |
| `chebtech/test_trigcoeffs` | `pass` | 24/24 | 0.873s |
| `chebtech/test_turbo` | `pass` | 20/20 | 0.094s |
| `chebtech1/test_alias` | `pass` | 11/11 | 0.008s |
| `chebtech1/test_chebpts` | `pass` | 11/11 | 0.006s |
| `chebtech1/test_coeffs2vals` | `pass` | 14/14 | 0.008s |
| `chebtech1/test_constructor` | `pass` | 9/9 | 0.051s |
| `chebtech1/test_extrapolate` | `pass` | 3/3 | 0.003s |
| `chebtech1/test_vals2coeffs` | `pass` | 14/14 | 0.007s |
| `chebtech2/test_alias` | `pass` | 11/11 | 0.008s |
| `chebtech2/test_chebpts` | `pass` | 11/11 | 0.001s |
| `chebtech2/test_coeffs2vals` | `pass` | 8/8 | 0.002s |
| `chebtech2/test_constructor` | `pass` | 18/18 | 0.083s |
| `chebtech2/test_extrapolate` | `pass` | 9/9 | 0.006s |
| `chebtech2/test_vals2coeffs` | `pass` | 8/8 | 0.002s |
| `classicfun/test_isempty` | `pass` | 7/7 | 0.115s |
| `classicfun/test_isequal` | `pass` | 10/10 | 0.140s |
| `classicfun/test_mat2cell` | `pass` | 7/7 | 0.074s |
| `classicfun/test_max` | `pass` | 8/8 | 0.170s |
| `classicfun/test_min` | `pass` | 8/8 | 0.163s |
| `classicfun/test_minandmax` | `pass` | 10/10 | 0.731s |
| `classicfun/test_minus` | `pass` | 22/22 | 18.392s |
| `classicfun/test_mtimes` | `numerical_mismatch` | 12/13 | 0.080s |
| `classicfun/test_plus` | `pass` | 23/23 | 17.980s |
| `classicfun/test_rdivide` | `pass` | 15/15 | 13.254s |
| `classicfun/test_roots` | `pass` | 11/11 | 0.518s |
| `classicfun/test_times` | `pass` | 26/26 | 21.668s |
| `deltafun/test_anyDelta` | `pass` | 5/5 | 0.010s |
| `deltafun/test_chebcoeffs` | `pass` | 1/1 | 0.013s |
| `deltafun/test_constructor` | `pass` | 8/8 | 0.042s |
| `deltafun/test_conv` | `pass` | 3/3 | 0.052s |
| `deltafun/test_cumsum` | `pass` | 3/3 | 0.067s |
| `deltafun/test_diff` | `pass` | 5/5 | 0.045s |
| `deltafun/test_feval` | `numerical_mismatch` | 14/15 | 0.058s |
| `deltafun/test_imag` | `pass` | 5/5 | 0.017s |
| `deltafun/test_innerProduct` | `pass` | 7/7 | 0.042s |
| `deltafun/test_isempty` | `pass` | 4/4 | 0.001s |
| `deltafun/test_isequal` | `pass` | 7/7 | 0.037s |
| `deltafun/test_iszero` | `pass` | 2/2 | 0.009s |
| `deltafun/test_minandmax` | `pass` | 13/13 | 0.029s |
| `deltafun/test_plus` | `pass` | 5/5 | 0.062s |
| `deltafun/test_real` | `pass` | 5/5 | 0.023s |
| `deltafun/test_restrict` | `pass` | 10/10 | 0.058s |
| `deltafun/test_sum` | `runtime_error` | - | 0.002s |
| `deltafun/test_times` | `pass` | 10/10 | 0.210s |
| `deltafun/test_zeroDeltaFun` | `pass` | 8/8 | 0.004s |
| `functionalBlock/test_isNotMultOrDiff` | `pass` | 11/11 | 0.017s |
| `linop/test_chebmatrix` | `pass` | 5/5 | 0.478s |
| `linop/test_coeffs` | `pass` | 7/7 | 0.249s |
| `linop/test_concatenation` | `pass` | 8/8 | 0.075s |
| `linop/test_discretization` | `pass` | 5/5 | 0.050s |
| `linop/test_eigs` | `pass` | 6/6 | 1.780s |
| `linop/test_eigsGeneralized` | `pass` | 12/12 | 2.635s |
| `linop/test_eigsGeneralizedSys` | `numerical_mismatch` | 3/6 | 4.651s |
| `linop/test_eigsPiecewise` | `pass` | 6/6 | 5.054s |
| `linop/test_eigsRayleigh` | `pass` | 6/6 | 3.812s |
| `linop/test_expm` | `pass` | 24/24 | 2.058s |
| `linop/test_feval_lr` | `pass` | 5/5 | 0.105s |
| `linop/test_fitBCs` | `pass` | 12/12 | 0.608s |
| `linop/test_functionForm` | `pass` | 4/4 | 0.129s |
| `linop/test_functionals` | `pass` | 4/4 | 0.103s |
| `linop/test_integralops` | `pass` | 6/6 | 3.955s |
| `linop/test_iszero` | `runtime_error` | - | 0.002s |
| `linop/test_linearsystems` | `pass` | 54/54 | 1.103s |
| `linop/test_linjump` | `pass` | 18/18 | 0.782s |
| `linop/test_linop` | `pass` | 8/8 | 0.183s |
| `linop/test_linopAdjoint` | `missing_builtin` | - | 0.320s |
| `linop/test_mult_op` | `pass` | 3/3 | 0.640s |
| `linop/test_oldschool` | `runtime_error` | - | 0.007s |
| `linop/test_operarith` | `pass` | 1/1 | 0.107s |
| `linop/test_periodicbvp` | `pass` | 78/78 | 4.230s |
| `linop/test_svds` | `missing_builtin` | - | 0.102s |
| `linop/test_systemapply` | `pass` | 6/6 | 0.484s |
| `linop/test_times` | `pass` | 1/1 | 0.102s |
| `misc/test_bary` | `pass` | 14/14 | 0.032s |
| `misc/test_besselroots` | `pass` | 6/6 | 0.009s |
| `misc/test_blowup` | `numerical_mismatch` | 8/10 | 12.805s |
| `misc/test_cheb2jac` | `pass` | 4/4 | 0.219s |
| `misc/test_cheb2leg` | `pass` | 12/12 | 0.850s |
| `misc/test_chebpoly` | `pass` | 6/6 | 1.386s |
| `misc/test_chebpolyval` | `runtime_error` | - | 25.014s |
| `misc/test_chebpolyvalm` | `missing_builtin` | - | 0.003s |
| `misc/test_chebvar` | `missing_builtin` | - | 0.001s |
| `misc/test_coeffs2vals` | `pass` | 20/20 | 0.085s |
| `misc/test_conformal` | `missing_builtin` | - | 0.017s |
| `misc/test_conformal2` | `missing_builtin` | - | 0.237s |
| `misc/test_cumsummat` | `pass` | 6/6 | 0.004s |
| `misc/test_diffmat` | `pass` | 62/62 | 0.645s |
| `misc/test_fov` | `runtime_error` | - | 5.995s |
| `misc/test_gpr` | `missing_builtin` | - | 0.001s |
| `misc/test_hermpoly` | `pass` | 14/14 | 1.339s |
| `misc/test_hermpts` | `pass` | 15/15 | 0.046s |
| `misc/test_inufft` | `runtime_error` | - | 0.007s |
| `misc/test_isSubset` | `pass` | 8/8 | 0.002s |
| `misc/test_jac2cheb` | `pass` | 4/4 | 0.095s |
| `misc/test_jac2jac` | `pass` | 4/4 | 7.253s |
| `misc/test_jacpoly` | `pass` | 3/3 | 0.014s |
| `misc/test_jacpts` | `pass` | 31/31 | 1.976s |
| `misc/test_lagpoly` | `pass` | 9/9 | 1.449s |
| `misc/test_lagpts` | `runtime_error` | - | 25.005s |
| `misc/test_lebesgue` | `pass` | 11/11 | 0.966s |
| `misc/test_leg2cheb` | `pass` | 14/14 | 1.961s |
| `misc/test_legpoly` | `missing_builtin` | - | 0.116s |
| `misc/test_legpts` | `pass` | 30/30 | 0.041s |
| `misc/test_lobpts` | `pass` | 9/9 | 0.675s |
| `misc/test_minimax` | `pass` | 20/20 | 24.593s |
| `misc/test_nufft` | `pass` | 18/18 | 8.793s |
| `misc/test_nufft2` | `pass` | 1/1 | 1.365s |
| `misc/test_padeapprox` | `pass` | 3/3 | 0.006s |
| `misc/test_pde15s` | `runtime_error` | - | 0.016s |
| `misc/test_pswf` | `numerical_mismatch` | 7/8 | 0.219s |
| `misc/test_pswfpts` | `pass` | 8/8 | 6.158s |
| `misc/test_quantumstates` | `runtime_error` | - | 1.340s |
| `misc/test_radaupts` | `pass` | 9/9 | 0.891s |
| `misc/test_randnfun` | `numerical_mismatch` | 22/23 | 22.879s |
| `misc/test_randnfun2` | `missing_builtin` | - | 0.002s |
| `misc/test_randnfundisk` | `missing_builtin` | - | 0.001s |
| `misc/test_randnfunsphere` | `missing_builtin` | - | 0.001s |
| `misc/test_ratinterp` | `runtime_error` | - | 0.064s |
| `misc/test_scribble` | `missing_builtin` | - | 0.001s |
| `misc/test_smoothie` | `pass` | 7/7 | 16.387s |
| `misc/test_splitting` | `pass` | 6/6 | 0.196s |
| `misc/test_trigBary` | `pass` | 9/9 | 0.362s |
| `misc/test_ultra2ultra` | `pass` | 4/4 | 0.061s |
| `misc/test_ultrapoly` | `pass` | 5/5 | 0.072s |
| `misc/test_ultrapts` | `numerical_mismatch` | 39/40 | 0.867s |
| `operatorBlock/test_isNotMultOrDiff` | `pass` | 12/12 | 0.011s |
| `singfun/test_chebcoeffs` | `numerical_mismatch` | 3/4 | 14.034s |
| `singfun/test_compose` | `numerical_mismatch` | 2/3 | 15.338s |
| `singfun/test_conj` | `pass` | 6/6 | 0.057s |
| `singfun/test_cumsum` | `pass` | 6/6 | 15.898s |
| `singfun/test_diff` | `pass` | 9/9 | 0.244s |
| `singfun/test_feval` | `pass` | 4/4 | 0.162s |
| `singfun/test_flipud` | `pass` | 7/7 | 0.075s |
| `singfun/test_imag` | `pass` | 6/6 | 0.050s |
| `singfun/test_innerProduct` | `numerical_mismatch` | 7/8 | 0.260s |
| `singfun/test_isempty` | `pass` | 3/3 | 0.005s |
| `singfun/test_isequal` | `pass` | 5/5 | 12.555s |
| `singfun/test_isfinite` | `pass` | 2/2 | 0.017s |
| `singfun/test_isnan` | `pass` | 3/3 | 0.022s |
| `singfun/test_make` | `runtime_error` | - | 25.005s |
| `singfun/test_minandmax` | `pass` | 5/5 | 0.278s |
| `singfun/test_plus` | `pass` | 15/15 | 0.263s |
| `singfun/test_rdivide` | `pass` | 16/16 | 1.458s |
| `singfun/test_real` | `pass` | 4/4 | 0.048s |
| `singfun/test_restrict` | `pass` | 6/6 | 1.058s |
| `singfun/test_roots` | `pass` | 6/6 | 0.144s |
| `singfun/test_singfun_constructor` | `runtime_error` | - | 25.019s |
| `singfun/test_sum` | `pass` | 7/7 | 0.079s |
| `singfun/test_times` | `pass` | 10/10 | 0.296s |
| `singfun/test_zeroSingFun` | `pass` | 2/2 | 0.001s |
| `treeVar/test_bivariate` | `pass` | 7/7 | 0.065s |
| `treeVar/test_diffArguments` | `pass` | 5/5 | 0.034s |
| `treeVar/test_plotTree` | `missing_builtin` | - | 0.003s |
| `treeVar/test_printTree` | `pass` | 4/4 | 0.002s |
| `treeVar/test_sortConditions` | `pass` | 25/25 | 0.028s |
| `treeVar/test_toFirstOrder` | `pass` | 97/97 | 2.219s |
| `treeVar/test_univariate` | `pass` | 49/49 | 0.467s |
| `trigspec/test_multmat` | `pass` | 4/4 | 0.028s |
| `trigtech/test_abs` | `pass` | 4/4 | 0.028s |
| `trigtech/test_alias` | `pass` | 26/26 | 0.320s |
| `trigtech/test_any` | `pass` | 4/4 | 0.008s |
| `trigtech/test_assignColumns` | `pass` | 4/4 | 8.115s |
| `trigtech/test_cell2mat` | `pass` | 1/1 | 0.013s |
| `trigtech/test_circconv` | `pass` | 4/4 | 0.184s |
| `trigtech/test_coeffs2vals` | `pass` | 15/15 | 0.003s |
| `trigtech/test_compose` | `pass` | 11/11 | 0.409s |
| `trigtech/test_conj` | `pass` | 3/3 | 0.035s |
| `trigtech/test_constructor` | `numerical_mismatch` | 8/9 | 8.325s |
| `trigtech/test_cumsum` | `pass` | 9/9 | 0.497s |
| `trigtech/test_diff` | `pass` | 17/17 | 0.743s |
| `trigtech/test_diffmat` | `pass` | 10/10 | 0.635s |
| `trigtech/test_feval` | `pass` | 14/14 | 0.116s |
| `trigtech/test_fliplr` | `pass` | 2/2 | 0.011s |
| `trigtech/test_flipud` | `pass` | 3/3 | 0.061s |
| `trigtech/test_happinessCheck` | `pass` | 6/6 | 0.016s |
| `trigtech/test_imag` | `pass` | 4/4 | 0.037s |
| `trigtech/test_innerProduct` | `pass` | 11/11 | 0.136s |
| `trigtech/test_isempty` | `pass` | 5/5 | 0.305s |
| `trigtech/test_isequal` | `pass` | 5/5 | 0.347s |
| `trigtech/test_isfinite` | `pass` | 4/4 | 17.266s |
| `trigtech/test_isinf` | `pass` | 4/4 | 0.010s |
| `trigtech/test_isnan` | `pass` | 5/5 | 0.008s |
| `trigtech/test_isreal` | `pass` | 6/6 | 0.158s |
| `trigtech/test_iszero` | `pass` | 5/5 | 0.001s |
| `trigtech/test_length` | `pass` | 3/3 | 15.777s |
| `trigtech/test_mat2cell` | `pass` | 2/2 | 0.034s |
| `trigtech/test_max` | `pass` | 7/7 | 1.063s |
| `trigtech/test_min` | `pass` | 7/7 | 1.079s |
| `trigtech/test_minandmax` | `pass` | 7/7 | 1.478s |
| `trigtech/test_minus` | `pass` | 21/21 | 9.046s |
| `trigtech/test_mldivide` | `pass` | 6/6 | 0.036s |
| `trigtech/test_mrdivide` | `pass` | 9/9 | 8.452s |
| `trigtech/test_mtimes` | `numerical_mismatch` | 13/14 | 0.105s |
| `trigtech/test_plus` | `pass` | 23/23 | 25.620s |
| `trigtech/test_poly` | `pass` | 5/5 | 0.018s |
| `trigtech/test_prolong` | `pass` | 11/11 | 0.029s |
| `trigtech/test_qr` | `pass` | 20/20 | 0.093s |
| `trigtech/test_quadpts` | `pass` | 8/8 | 0.001s |
| `trigtech/test_rdivide` | `pass` | 13/13 | 18.233s |
| `trigtech/test_real` | `pass` | 4/4 | 0.255s |
| `trigtech/test_restrict` | `pass` | 9/9 | 0.146s |
| `trigtech/test_roots` | `numerical_mismatch` | 6/7 | 0.842s |
| `trigtech/test_sample` | `pass` | 3/3 | 0.013s |
| `trigtech/test_scaleInvariance` | `pass` | 2/2 | 0.012s |
| `trigtech/test_sign` | `pass` | 4/4 | 0.022s |
| `trigtech/test_simplify` | `pass` | 13/13 | 8.898s |
| `trigtech/test_size` | `pass` | 3/3 | 0.029s |
| `trigtech/test_sum` | `pass` | 11/11 | 4.423s |
| `trigtech/test_times` | `pass` | 23/23 | 12.758s |
| `trigtech/test_trigcoeffs` | `pass` | 15/15 | 0.032s |
| `trigtech/test_vals2coeffs` | `numerical_mismatch` | 9/10 | 0.003s |
| `unbndfun/test_changeMap` | `pass` | 4/4 | 0.107s |
| `unbndfun/test_compose` | `pass` | 3/3 | 0.192s |
| `unbndfun/test_constructor` | `pass` | 16/16 | 0.529s |
| `unbndfun/test_createMap` | `pass` | 3/3 | 0.001s |
| `unbndfun/test_cumsum` | `pass` | 7/7 | 0.301s |
| `unbndfun/test_diff` | `numerical_mismatch` | 13/14 | 0.837s |
| `unbndfun/test_innerProduct` | `pass` | 3/3 | 0.277s |
| `unbndfun/test_mldivide` | `pass` | 1/1 | 0.084s |
| `unbndfun/test_mrdivide` | `pass` | 2/2 | 0.061s |
| `unbndfun/test_restrict` | `pass` | 7/7 | 0.796s |
| `unbndfun/test_sum` | `pass` | 19/19 | 0.932s |
