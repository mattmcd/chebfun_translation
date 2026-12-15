"""Unit tests for ANTLR4 parse-tree lowering (ParseTreeToIR)."""

from __future__ import annotations

from matlab_ir import (
    AmbiguousAccess,
    AnonymousFunc,
    Assign,
    BinaryOp,
    CellLiteral,
    CharLiteral,
    ClassDef,
    ForLoop,
    FunctionDef,
    Identifier,
    IfStmt,
    IgnoredOutput,
    IndexAccess,
    MatrixLiteral,
    StringLiteral,
    UnaryOp,
    WhileLoop,
    lower_source,
)


def test_raw_lowering_emits_core_ir_nodes() -> None:
    source = (
        "function [y, ~] = demo(x, varargin)\n"
        "    f = @(t) sin(t) + 1;\n"
        "    a = [1, 2; 3, 4];\n"
        '    c = {\'hi\'\'s\', "str ""q"""};\n'
        "    y = a(1, 2) + f(x) + c{1};\n"
        "    if x > 0\n"
        "        for k = 1:3\n"
        "            y = y + k;\n"
        "        end\n"
        "    else\n"
        "        while y > 0\n"
        "            y = y - 1;\n"
        "        end\n"
        "    end\n"
        "end\n"
    )
    mod = lower_source(source, resolve=False, tag=False)
    assert mod.kind == "function"
    assert mod.name == "demo"
    assert len(mod.functions) == 1

    fn = mod.functions[0]
    assert isinstance(fn, FunctionDef)
    assert fn.in_args == ("x", "varargin")
    assert fn.out_args == ("y", "~")
    assert fn.uses_varargin is True

    # Statement 0: f = @(t) sin(t) + 1
    s0 = fn.body[0]
    assert isinstance(s0, Assign)
    assert isinstance(s0.value, AnonymousFunc)
    assert s0.value.params == ("t",)
    assert isinstance(s0.value.body, BinaryOp)

    # Statement 1: a = [1, 2; 3, 4]
    s1 = fn.body[1]
    assert isinstance(s1, Assign)
    assert isinstance(s1.value, MatrixLiteral)
    assert len(s1.value.rows) == 2

    # Statement 2: c = {'hi''s', "str ""q"""}
    s2 = fn.body[2]
    assert isinstance(s2, Assign)
    assert isinstance(s2.value, CellLiteral)
    assert s2.value.rows[0][0] == CharLiteral(value="hi's", span=s2.value.rows[0][0].span)
    assert s2.value.rows[0][1] == StringLiteral(value='str "q"', span=s2.value.rows[0][1].span)

    # Statement 3: y = a(1, 2) + f(x) + c{1} (raw IR keeps a(1,2) and f(x) as AmbiguousAccess)
    s3 = fn.body[3]
    assert isinstance(s3, Assign)
    assert isinstance(s3.value, BinaryOp)
    assert isinstance(s3.value.right, IndexAccess)
    assert s3.value.right.is_cell is True
    assert isinstance(s3.value.left, BinaryOp)
    assert isinstance(s3.value.left.left, AmbiguousAccess)
    assert isinstance(s3.value.left.right, AmbiguousAccess)

    # Statement 4: if / for / else / while
    s4 = fn.body[4]
    assert isinstance(s4, IfStmt)
    assert isinstance(s4.then_body[0], ForLoop)
    assert isinstance(s4.else_body[0], WhileLoop)


def test_classdef_and_multi_assign_with_ignored_output() -> None:
    source = """
    classdef (Hidden) Sample < handle
        properties (Access = private)
            Data = []
        end
        methods (Static)
            function out = make(x)
                [~, out] = sort(x');
            end
        end
    end
    """
    mod = lower_source(source, resolve=False, tag=False)
    assert mod.kind == "classdef"
    assert len(mod.classes) == 1
    cls = mod.classes[0]
    assert isinstance(cls, ClassDef)
    assert cls.name == "Sample"
    assert cls.superclasses == ("handle",)
    assert cls.attributes[0].name == "Hidden"
    assert cls.property_blocks[0].properties[0].name == "Data"

    fn = cls.method_blocks[0].functions[0]
    assign = fn.body[0]
    assert isinstance(assign, Assign)
    assert assign.is_multi is True
    assert isinstance(assign.targets[0], IgnoredOutput)
    assert isinstance(assign.targets[1], Identifier)
    assert isinstance(assign.value, AmbiguousAccess)
    assert isinstance(assign.value.args[0], UnaryOp)
    assert assign.value.args[0].op == "'"


def test_unclosed_sibling_functions_are_lifted() -> None:
    source = """
    function y = first(x)
        y = second(x);

    function z = second(x)
        z = x + 1;
    """
    mod = lower_source(source, resolve=False, tag=False)
    assert [fn.name for fn in mod.functions] == ["first", "second"]
    assert mod.functions[0].nested_functions == ()
