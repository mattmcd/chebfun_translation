"""Unit tests for modern MATLAB syntax supported by matlab-antlr."""

from __future__ import annotations

import pytest

from matlab_antlr import parse_source


@pytest.mark.parametrize(
    ("name", "source"),
    [
        (
            "classdef_full",
            """
            classdef (InferiorClasses = {?chebfun, ?pkg.Other}, Hidden) MyClass < handle & pkg.Base
                properties (Access = private, Constant)
                    Tol (1,1) double {mustBePositive} = 1e-12
                    Name = 'default'
                end
                methods (Static, Access = public)
                    out = externalMethod(x, y);
                    function [a, ~] = compute(x, ~)
                        a = x' + x.';
                    end
                    function v = get.Name(obj)
                        v = obj.Name;
                    end
                end
                events (ListenAccess = protected)
                    Changed
                end
                enumeration
                    Low (0)
                    High (1)
                end
            end
            """,
        ),
        (
            "superclass_and_packages",
            """
            function obj = sub(varargin)
                obj = obj@pkg.SuperClass(varargin{:});
                y = pkg.sub.helper(obj.method(1, 2));
                mc = ?pkg.SuperClass;
            end
            """,
        ),
        (
            "anonymous_handles_and_cells",
            'f = @(x, y) sin(x) + cos(y);\n'
            'g = @sin;\n'
            'h = @pkg.func;\n'
            'c = {f, g, h; \'hello\', "world ""quoted""", [1 -2 3; 4 + 5, 6]};\n'
            'val = c{1, 2}(pi);\n',
        ),
        (
            "dynamic_fields_and_tilde",
            """
            field = 'alpha';
            s.(field) = 42;
            [~, idx] = sort(s.(field));
            [~, ~, v] = find([1 0 2]);
            """,
        ),
        (
            "transpose_vs_char_vector",
            "a = [1 2 3]';\n"
            "b = a'' + a.';\n"
            "c = ['hello' ' ' 'world''s'];\n"
            "d = [a' 'label'];\n"
            "e = (a + b)';\n"
            's = "double quoted ""string""";\n',
        ),
        (
            "matrix_space_disambiguation",
            """
            m1 = [a - b];
            m2 = [a -b];
            m3 = [a+b a-b a + b a - b];
            m4 = [f(1) g(2) (3 + 4) {5} @sin];
            m5 = [1./x 2.^y 3.*z 4.\\w 1. + 2.];
            """,
        ),
        (
            "command_syntax_and_comments",
            """
            %{
                Nested block comment
                %{
                    Inner comment
                %}
            %}
            hold on, axis equal, box on;
            warning off MATLAB:nearlySingularMatrix
            clear all
            close all
            y = 1 + ... trailing comment on continuation
                2;
            """,
        ),
        (
            "control_flow_and_unclosed_functions",
            """
            function y = outer(x)
                global G1 G2
                persistent P
                if x > 0
                    y = 1;
                elseif x == 0
                    y = 0;
                else
                    y = -1;
                end
                switch y
                    case {1, -1}
                        for k = 1:3
                            y = y + k;
                        end
                    otherwise
                        try
                            y = helper(x);
                        catch ME
                            y = 0;
                        end
                end

            function z = helper(x)
                z = x.^2;
            """,
        ),
        (
            "arguments_parfor_spmd",
            """
            function y = modern(x, opts)
                arguments
                    x (:,1) double {mustBeFinite}
                    opts.Scale (1,1) double = 1.0
                end
                parfor k = 1:numel(x)
                    y(k) = x(k) * opts.Scale;
                end
                spmd
                    labindex;
                end
            end
            """,
        ),
        (
            "end_method_overload_and_power_precedence",
            """
            classdef CustomIndex
                methods
                    function e = end(obj, k, n)
                        e = obj.Data(end);
                    end
                end
            end
            function y = powers(x)
                y = -2^2 + 2^-3 + x.^-2;
            end
            """,
        ),
    ],
)
def test_modern_matlab_constructs(name: str, source: str) -> None:
    result = parse_source(source)
    assert result.ok, f"Failed to parse {name}:\n{result.format_errors()}"


def test_syntax_error_reports_line_and_column() -> None:
    result = parse_source("function y = broken(x)\n    y = (1 + ;\nend\n")
    assert not result.ok
    assert result.errors
    assert result.errors[0].line == 2
