function result = run_chebfun_test(testFilePath)
%RUN_CHEB_FUN_TEST   Execute a single Chebfun test file safely and return structured results.
%
%   RESULT = RUN_CHEB_FUN_TEST(TESTFILEPATH) runs the Chebfun test M-file
%   at TESTFILEPATH in its own directory (matching chebtest.m semantics),
%   preserving and restoring working directory, global Chebfun preferences,
%   warning state, and closing any figures opened by the test.
%
%   Returned struct fields:
%     passed         - logical scalar (true iff non-empty pass vector and all true)
%     pass_vector    - 1xN logical row vector in MATLAB column-major order
%     shape          - 1xD double row vector of original size(pass)
%     failed_indices - 1xK double row vector of 1-based linear failing indices
%     duration_sec   - double execution time in seconds
%     crashed        - logical scalar (true if an unhandled error occurred)
%     error_id       - char error identifier (empty if not crashed)
%     error_message  - char error message (empty if not crashed)
%     error_stack    - char formatted error report (empty if not crashed)

[testDir, testName, ext] = fileparts(char(testFilePath));
assert(strcmp(ext, '.m') && isfile(testFilePath), ...
    'MATLAB_ORACLE:run_chebfun_test:invalidFile', ...
    'Expected an existing .m test file, got: %s', char(testFilePath));

origDir = pwd();
prefState1 = chebfunpref();
prefState2 = cheboppref();
warnState = warning('off', 'CHEBFUN:CHEBFUN:vertcat:join');
warning('off', 'CHEBFUN:CHEBOP2:chebop2:experimental');

cleanupObj = onCleanup(@() restoreState(origDir, prefState1, prefState2, warnState)); %#ok<NASGU>

close all;
cd(testDir);

result = struct( ...
    'passed', false, ...
    'pass_vector', logical([]), ...
    'shape', double([0, 0]), ...
    'failed_indices', double([]), ...
    'duration_sec', 0.0, ...
    'crashed', false, ...
    'error_id', '', ...
    'error_message', '', ...
    'error_stack', '' ...
);

tStart = tic();
try
    pass = feval(testName);
    result.duration_sec = toc(tStart);

    passLogical = logical(pass);
    result.shape = double(size(passLogical));
    result.pass_vector = reshape(passLogical, 1, []);
    result.failed_indices = double(reshape(find(~passLogical), 1, []));
    result.passed = ~isempty(result.pass_vector) && all(result.pass_vector);
catch ME
    result.duration_sec = toc(tStart);
    result.crashed = true;
    result.passed = false;
    result.error_id = char(ME.identifier);
    result.error_message = char(ME.message);
    result.error_stack = char(getReport(ME, 'extended', 'hyperlinks', 'off'));
end

end

function restoreState(origDir, prefState1, prefState2, warnState)
    close all;
    chebfunpref.setDefaults(prefState1);
    cheboppref.setDefaults(prefState2);
    warning(warnState);
    if ( isfolder(origDir) )
        cd(origDir);
    end
end
