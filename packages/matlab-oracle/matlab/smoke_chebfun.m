%SMOKE_CHEB_FUN   Baseline MATLAB R2026a smoke script for Chebfun.
%
%   Verifies that vendor/chebfun can be added to the MATLAB path, basic
%   1D Chebyshev operations execute accurately, and representative native
%   Chebfun tests pass in MATLAB R2026a.
%
%   Usage (standalone):
%     matlab -batch "run('packages/matlab-oracle/matlab/smoke_chebfun.m')"

function report = smoke_chebfun(chebfunDir)

if ( nargin < 1 || isempty(chebfunDir) )
    scriptDir = fileparts(mfilename('fullpath'));
    repoRoot = fileparts(fileparts(fileparts(scriptDir)));
    chebfunDir = fullfile(repoRoot, 'vendor', 'chebfun');
end

assert(isfolder(chebfunDir), ...
    'MATLAB_ORACLE:smoke:missingChebfun', ...
    'Chebfun directory not found: %s', chebfunDir);

% Always prepend vendor/chebfun so it takes precedence over any installed
% MATLAB Add-On version of Chebfun.
addpath(chebfunDir, '-begin');

resolvedRoot = char(java.io.File(chebfunroot()).getCanonicalPath());
expectedRoot = char(java.io.File(chebfunDir).getCanonicalPath());
assert(strcmp(resolvedRoot, expectedRoot), ...
    'MATLAB_ORACLE:smoke:wrongChebfunRoot', ...
    'Expected chebfunroot() == %s, got %s', expectedRoot, resolvedRoot);

fprintf('MATLAB version : %s\n', version);
fprintf('Chebfun root   : %s\n', chebfunroot());

% 1. Basic numerical smoke assertions on 1D chebfun operations
f = chebfun(@sin, [0, pi]);
integralErr = abs(sum(f) - 2.0);
assert(integralErr < 1e-13, ...
    'MATLAB_ORACLE:smoke:sumFailed', ...
    'Expected sum(chebfun(@sin, [0, pi])) == 2, error was %.3e', integralErr);

df = diff(f);
derivErr = norm(df - chebfun(@cos, [0, pi]), inf);
assert(derivErr < 1e-12, ...
    'MATLAB_ORACLE:smoke:diffFailed', ...
    'Expected diff(sin) == cos on [0, pi], error was %.3e', derivErr);

% 2. Execute representative native Chebfun test functions
starterTests = {
    fullfile(chebfunDir, 'tests', 'chebtech2', 'test_constructor.m')
    fullfile(chebfunDir, 'tests', 'chebfun', 'test_constructor_basic.m')
};

helperDir = fileparts(mfilename('fullpath'));
if ( isempty(which('run_chebfun_test')) )
    addpath(helperDir);
end

results = struct('test_path', {}, 'passed', {}, 'num_subtests', {}, ...
    'failed_indices', {}, 'duration_sec', {});

for k = 1:numel(starterTests)
    testPath = starterTests{k};
    res = run_chebfun_test(testPath);
    assert(~res.crashed, ...
        'MATLAB_ORACLE:smoke:testCrashed', ...
        'Test crashed: %s\n%s', testPath, res.error_stack);
    assert(res.passed, ...
        'MATLAB_ORACLE:smoke:testFailed', ...
        'Test failed: %s (failed subtests: %s)', ...
        testPath, mat2str(res.failed_indices));

    fprintf('  [PASS] %s (%d subtests in %.3fs)\n', ...
        testPath, numel(res.pass_vector), res.duration_sec);

    results(k).test_path = testPath;
    results(k).passed = res.passed;
    results(k).num_subtests = numel(res.pass_vector);
    results(k).failed_indices = res.failed_indices;
    results(k).duration_sec = res.duration_sec;
end

fprintf('Chebfun R2026a smoke check PASSED.\n');

report = struct( ...
    'matlab_version', version, ...
    'chebfun_root', chebfunroot(), ...
    'integral_error', integralErr, ...
    'deriv_error', derivErr, ...
    'passed', true, ...
    'num_tests', numel(results) ...
);

end
