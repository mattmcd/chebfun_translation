"""Immutable dataclass IR nodes representing normalized MATLAB programs."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal


@dataclass(frozen=True, slots=True)
class SourceSpan:
    """1-based line and 0-based column range in the original MATLAB source."""

    start_line: int
    start_col: int
    end_line: int
    end_col: int


# =========================================================================
# Expressions
# =========================================================================


@dataclass(frozen=True, slots=True)
class Identifier:
    name: str
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class NumberLiteral:
    raw: str
    is_imaginary: bool = False
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class CharLiteral:
    """Single-quoted MATLAB char vector (``'abc'``)."""

    value: str
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class StringLiteral:
    """Double-quoted MATLAB string scalar (``"abc"``)."""

    value: str
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class IgnoredOutput:
    """Ignored output or placeholder (``~``)."""

    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class ColonExpr:
    """MATLAB colon expression: ``:``, ``start:stop``, or ``start:step:stop``."""

    start: Expr | None = None
    step: Expr | None = None
    stop: Expr | None = None
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class EndIndex:
    """``end`` keyword used inside an indexing expression.

    ``dim`` (0-based dimension index) and ``total_dims`` are populated by the
    Semantics Tagging Pass for dimension-aware lowering.
    """

    dim: int | None = None
    total_dims: int | None = None
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class UnaryOp:
    """Unary operator (prefix ``+``, ``-``, ``~`` or postfix ``'``, ``.'``)."""

    op: str
    operand: Expr
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class BinaryOp:
    op: str
    left: Expr
    right: Expr
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class MatrixLiteral:
    rows: tuple[tuple[Expr, ...], ...]
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class CellLiteral:
    rows: tuple[tuple[Expr, ...], ...]
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class AnonymousFunc:
    params: tuple[str, ...]
    body: Expr
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class FuncHandle:
    target: str
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class MetaclassQuery:
    target: str
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class FieldAccess:
    target: Expr
    field: str
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class DynamicFieldAccess:
    target: Expr
    field_expr: Expr
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class SuperclassAccess:
    """Superclass dispatch target such as ``obj@chebtech``."""

    target: Expr
    superclass: str
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class AmbiguousAccess:
    """Raw ``target(args...)`` node prior to Symbol Resolution."""

    target: Expr
    args: tuple[Expr, ...]
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class Call:
    """Function, method, constructor, or function-handle invocation."""

    target: Expr
    args: tuple[Expr, ...]
    resolution: str | None = None
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class IndexAccess:
    """Array ``a(i, j)`` or cell ``c{i, j}`` indexing expression."""

    target: Expr
    indices: tuple[Expr, ...]
    is_cell: bool = False
    uses_end: bool = False
    span: SourceSpan | None = None


type Expr = (
    Identifier
    | NumberLiteral
    | CharLiteral
    | StringLiteral
    | IgnoredOutput
    | ColonExpr
    | EndIndex
    | UnaryOp
    | BinaryOp
    | MatrixLiteral
    | CellLiteral
    | AnonymousFunc
    | FuncHandle
    | MetaclassQuery
    | FieldAccess
    | DynamicFieldAccess
    | SuperclassAccess
    | AmbiguousAccess
    | Call
    | IndexAccess
)


# =========================================================================
# Statements
# =========================================================================


@dataclass(frozen=True, slots=True)
class Assign:
    targets: tuple[Expr, ...]
    value: Expr
    is_multi: bool = False
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class ExprStmt:
    expr: Expr
    suppressed: bool = False
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class IfBranch:
    condition: Expr
    body: tuple[Stmt, ...]
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class IfStmt:
    condition: Expr
    then_body: tuple[Stmt, ...]
    elseif_branches: tuple[IfBranch, ...] = ()
    else_body: tuple[Stmt, ...] = ()
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class SwitchCase:
    expr: Expr
    body: tuple[Stmt, ...]
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class SwitchStmt:
    expr: Expr
    cases: tuple[SwitchCase, ...]
    otherwise_body: tuple[Stmt, ...] = ()
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class ForLoop:
    var: str
    iterable: Expr
    body: tuple[Stmt, ...]
    is_parfor: bool = False
    max_workers: Expr | None = None
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class WhileLoop:
    condition: Expr
    body: tuple[Stmt, ...]
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class TryStmt:
    try_body: tuple[Stmt, ...]
    catch_var: str | None = None
    catch_body: tuple[Stmt, ...] = ()
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class SpmdStmt:
    args: tuple[Expr, ...]
    body: tuple[Stmt, ...]
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class GlobalStmt:
    names: tuple[str, ...]
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class PersistentStmt:
    names: tuple[str, ...]
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class JumpStmt:
    kind: Literal["break", "continue", "return"]
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class CommandStmt:
    command: str
    args: tuple[str, ...]
    span: SourceSpan | None = None


type Stmt = (
    Assign
    | ExprStmt
    | IfStmt
    | SwitchStmt
    | ForLoop
    | WhileLoop
    | TryStmt
    | SpmdStmt
    | GlobalStmt
    | PersistentStmt
    | JumpStmt
    | CommandStmt
)


# =========================================================================
# Declarations & Top-Level Module
# =========================================================================


@dataclass(frozen=True, slots=True)
class Attribute:
    name: str
    negated: bool = False
    value: Expr | None = None
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class PropertyDecl:
    name: str
    dimensions: tuple[Expr, ...] = ()
    type_name: str | None = None
    validators: tuple[Expr, ...] = ()
    default: Expr | None = None
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class PropertyBlock:
    attributes: tuple[Attribute, ...] = ()
    properties: tuple[PropertyDecl, ...] = ()
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class ArgumentsBlock:
    attributes: tuple[Attribute, ...] = ()
    declarations: tuple[PropertyDecl, ...] = ()
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class MethodSignature:
    name: str
    in_args: tuple[str, ...] = ()
    out_args: tuple[str, ...] = ()
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class FunctionDef:
    name: str
    in_args: tuple[str, ...] = ()
    out_args: tuple[str, ...] = ()
    body: tuple[Stmt, ...] = ()
    nested_functions: tuple[FunctionDef, ...] = ()
    arguments_blocks: tuple[ArgumentsBlock, ...] = ()
    uses_nargout: bool = False
    uses_nargin: bool = False
    uses_varargin: bool = False
    uses_varargout: bool = False
    mutated_params: tuple[str, ...] = ()
    uses_end_index: bool = False
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class MethodBlock:
    attributes: tuple[Attribute, ...] = ()
    functions: tuple[FunctionDef, ...] = ()
    signatures: tuple[MethodSignature, ...] = ()
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class EventBlock:
    attributes: tuple[Attribute, ...] = ()
    events: tuple[str, ...] = ()
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class EnumMember:
    name: str
    args: tuple[Expr, ...] = ()
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class EnumerationBlock:
    attributes: tuple[Attribute, ...] = ()
    members: tuple[EnumMember, ...] = ()
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class ClassDef:
    name: str
    superclasses: tuple[str, ...] = ()
    attributes: tuple[Attribute, ...] = ()
    property_blocks: tuple[PropertyBlock, ...] = ()
    method_blocks: tuple[MethodBlock, ...] = ()
    event_blocks: tuple[EventBlock, ...] = ()
    enumeration_blocks: tuple[EnumerationBlock, ...] = ()
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class Module:
    kind: Literal["script", "function", "classdef"]
    name: str
    source_path: str | None = None
    classes: tuple[ClassDef, ...] = ()
    functions: tuple[FunctionDef, ...] = ()
    statements: tuple[Stmt, ...] = ()
    span: SourceSpan | None = None


@dataclass(frozen=True, slots=True)
class ClassBundle:
    """Normalized IR for a complete MATLAB ``@ClassName/`` folder."""

    name: str
    package: str | None = None
    classdef_module: Module | None = None
    method_modules: tuple[tuple[str, Module], ...] = ()
    private_modules: tuple[tuple[str, Module], ...] = ()
    superclasses: tuple[str, ...] = ()
    static_methods: tuple[str, ...] = ()
    abstract_methods: tuple[str, ...] = ()
    is_handle: bool = False


type IRNode = (
    SourceSpan
    | Expr
    | Stmt
    | IfBranch
    | SwitchCase
    | Attribute
    | PropertyDecl
    | PropertyBlock
    | ArgumentsBlock
    | MethodSignature
    | FunctionDef
    | MethodBlock
    | EventBlock
    | EnumMember
    | EnumerationBlock
    | ClassDef
    | Module
    | ClassBundle
)

NODE_TYPES: dict[str, type[Any]] = {
    cls.__name__: cls
    for cls in (
        SourceSpan,
        Identifier,
        NumberLiteral,
        CharLiteral,
        StringLiteral,
        IgnoredOutput,
        ColonExpr,
        EndIndex,
        UnaryOp,
        BinaryOp,
        MatrixLiteral,
        CellLiteral,
        AnonymousFunc,
        FuncHandle,
        MetaclassQuery,
        FieldAccess,
        DynamicFieldAccess,
        SuperclassAccess,
        AmbiguousAccess,
        Call,
        IndexAccess,
        Assign,
        ExprStmt,
        IfBranch,
        IfStmt,
        SwitchCase,
        SwitchStmt,
        ForLoop,
        WhileLoop,
        TryStmt,
        SpmdStmt,
        GlobalStmt,
        PersistentStmt,
        JumpStmt,
        CommandStmt,
        Attribute,
        PropertyDecl,
        PropertyBlock,
        ArgumentsBlock,
        MethodSignature,
        FunctionDef,
        MethodBlock,
        EventBlock,
        EnumMember,
        EnumerationBlock,
        ClassDef,
        Module,
        ClassBundle,
    )
}
