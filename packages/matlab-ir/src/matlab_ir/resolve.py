"""Symbol Resolution Pass disambiguating MATLAB ``a(i)`` into ``Call`` vs ``IndexAccess``."""

from __future__ import annotations

from dataclasses import dataclass, replace
from pathlib import Path

from matlab_ir.nodes import (
    AmbiguousAccess,
    AnonymousFunc,
    ArgumentsBlock,
    Assign,
    Attribute,
    BinaryOp,
    Call,
    CellLiteral,
    ClassDef,
    ColonExpr,
    DynamicFieldAccess,
    EndIndex,
    EnumerationBlock,
    EnumMember,
    Expr,
    ExprStmt,
    FieldAccess,
    ForLoop,
    FuncHandle,
    FunctionDef,
    GlobalStmt,
    Identifier,
    IfBranch,
    IfStmt,
    IndexAccess,
    MatrixLiteral,
    MethodBlock,
    Module,
    PersistentStmt,
    PropertyBlock,
    PropertyDecl,
    SpmdStmt,
    Stmt,
    SuperclassAccess,
    SwitchCase,
    SwitchStmt,
    TryStmt,
    UnaryOp,
    WhileLoop,
)
from matlab_ir.symbol_table import MatlabSymbolTable


def _extract_dotted_name(expr: Expr) -> list[str] | None:
    """Return ``['a', 'b', 'c']`` for chained ``FieldAccess(Identifier)``, else ``None``."""
    parts: list[str] = []
    cur: Expr = expr
    while isinstance(cur, FieldAccess):
        parts.append(cur.field)
        cur = cur.target
    if isinstance(cur, Identifier):
        parts.append(cur.name)
        parts.reverse()
        return parts
    return None


def _has_indexing_only_arg(args: tuple[Expr, ...]) -> bool:
    """True if any argument is a bare ``:`` or contains an ``end`` index."""
    for arg in args:
        if isinstance(arg, ColonExpr) and arg.start is None and arg.stop is None:
            return True
        if _expr_contains_end(arg):
            return True
    return False


def _expr_contains_end(expr: Expr) -> bool:
    if isinstance(expr, EndIndex):
        return True
    if isinstance(expr, UnaryOp):
        return _expr_contains_end(expr.operand)
    if isinstance(expr, BinaryOp):
        return _expr_contains_end(expr.left) or _expr_contains_end(expr.right)
    if isinstance(expr, ColonExpr):
        return any(
            part is not None and _expr_contains_end(part)
            for part in (expr.start, expr.step, expr.stop)
        )
    if isinstance(expr, (MatrixLiteral, CellLiteral)):
        return any(_expr_contains_end(e) for row in expr.rows for e in row)
    if isinstance(expr, FieldAccess):
        return _expr_contains_end(expr.target)
    if isinstance(expr, DynamicFieldAccess):
        return _expr_contains_end(expr.target) or _expr_contains_end(expr.field_expr)
    return False


def _root_identifier_name(expr: Expr) -> str | None:
    cur: Expr = expr
    while True:
        if isinstance(cur, Identifier):
            return cur.name
        if isinstance(cur, (FieldAccess, DynamicFieldAccess, AmbiguousAccess, IndexAccess)):
            cur = cur.target
            continue
        return None


def _collect_scope_bindings(
    stmts: tuple[Stmt, ...],
) -> tuple[set[str], set[str]]:
    """Pre-scan statements for bound local variable names and callable handle variables."""
    local_vars: set[str] = set()
    callable_vars: set[str] = set()

    def _walk(body: tuple[Stmt, ...]) -> None:
        for stmt in body:
            if isinstance(stmt, Assign):
                for target in stmt.targets:
                    root = _root_identifier_name(target)
                    if root is not None:
                        local_vars.add(root)
                    if (
                        isinstance(target, Identifier)
                        and not stmt.is_multi
                        and isinstance(stmt.value, (AnonymousFunc, FuncHandle))
                    ):
                        callable_vars.add(target.name)
            elif isinstance(stmt, IfStmt):
                _walk(stmt.then_body)
                for br in stmt.elseif_branches:
                    _walk(br.body)
                _walk(stmt.else_body)
            elif isinstance(stmt, SwitchStmt):
                for case in stmt.cases:
                    _walk(case.body)
                _walk(stmt.otherwise_body)
            elif isinstance(stmt, ForLoop):
                local_vars.add(stmt.var)
                _walk(stmt.body)
            elif isinstance(stmt, WhileLoop):
                _walk(stmt.body)
            elif isinstance(stmt, TryStmt):
                _walk(stmt.try_body)
                if stmt.catch_var is not None:
                    local_vars.add(stmt.catch_var)
                _walk(stmt.catch_body)
            elif isinstance(stmt, SpmdStmt):
                _walk(stmt.body)
            elif isinstance(stmt, (GlobalStmt, PersistentStmt)):
                local_vars.update(stmt.names)

    _walk(stmts)
    return local_vars, callable_vars


def _infer_enclosing_class(module: Module) -> str | None:
    if module.classes:
        return module.classes[0].name
    if module.source_path:
        parent = Path(module.source_path).resolve().parent
        if parent.name.startswith("@"):
            return parent.name[1:]
        if parent.name == "private" and parent.parent.name.startswith("@"):
            return parent.parent.name[1:]
    return None


@dataclass(frozen=True, slots=True)
class _ResolutionScope:
    local_vars: frozenset[str]
    callable_vars: frozenset[str]
    local_functions: frozenset[str]
    nested_functions: frozenset[str]
    enclosing_class: str | None
    source_path: str | None


class _SymbolResolver:
    def __init__(self, symbol_table: MatlabSymbolTable, module: Module) -> None:
        self._table = symbol_table
        self._module = module
        self._top_level_funcs = frozenset(fn.name for fn in module.functions)
        self._default_class = _infer_enclosing_class(module)

    def resolve_module(self) -> Module:
        resolved_classes = tuple(self._resolve_class(cls) for cls in self._module.classes)
        base_scope = _ResolutionScope(
            local_vars=frozenset(),
            callable_vars=frozenset(),
            local_functions=self._top_level_funcs,
            nested_functions=frozenset(),
            enclosing_class=self._default_class,
            source_path=self._module.source_path,
        )
        resolved_funcs = tuple(
            self._resolve_function(fn, base_scope) for fn in self._module.functions
        )

        script_vars, script_callables = _collect_scope_bindings(self._module.statements)
        script_scope = replace(
            base_scope,
            local_vars=frozenset(script_vars),
            callable_vars=frozenset(script_callables),
        )
        resolved_stmts = tuple(
            self._resolve_stmt(stmt, script_scope) for stmt in self._module.statements
        )
        return replace(
            self._module,
            classes=resolved_classes,
            functions=resolved_funcs,
            statements=resolved_stmts,
        )

    def _resolve_class(self, cls: ClassDef) -> ClassDef:
        cls_scope = _ResolutionScope(
            local_vars=frozenset(),
            callable_vars=frozenset(),
            local_functions=self._top_level_funcs,
            nested_functions=frozenset(),
            enclosing_class=cls.name,
            source_path=self._module.source_path,
        )
        attrs = tuple(self._resolve_attr(a, cls_scope) for a in cls.attributes)
        prop_blocks = tuple(self._resolve_prop_block(pb, cls_scope) for pb in cls.property_blocks)
        method_blocks = tuple(
            self._resolve_method_block(mb, cls_scope) for mb in cls.method_blocks
        )
        enum_blocks = tuple(
            self._resolve_enum_block(eb, cls_scope) for eb in cls.enumeration_blocks
        )
        return replace(
            cls,
            attributes=attrs,
            property_blocks=prop_blocks,
            method_blocks=method_blocks,
            enumeration_blocks=enum_blocks,
        )

    def _resolve_attr(self, attr: Attribute, scope: _ResolutionScope) -> Attribute:
        if attr.value is None:
            return attr
        return replace(attr, value=self._resolve_expr(attr.value, scope, is_lhs=False))

    def _resolve_prop_block(self, block: PropertyBlock, scope: _ResolutionScope) -> PropertyBlock:
        return replace(
            block,
            attributes=tuple(self._resolve_attr(a, scope) for a in block.attributes),
            properties=tuple(self._resolve_prop_decl(p, scope) for p in block.properties),
        )

    def _resolve_prop_decl(self, decl: PropertyDecl, scope: _ResolutionScope) -> PropertyDecl:
        return replace(
            decl,
            dimensions=tuple(self._resolve_expr(d, scope, is_lhs=False) for d in decl.dimensions),
            validators=tuple(self._resolve_expr(v, scope, is_lhs=False) for v in decl.validators),
            default=(
                self._resolve_expr(decl.default, scope, is_lhs=False)
                if decl.default is not None
                else None
            ),
        )

    def _resolve_method_block(self, block: MethodBlock, scope: _ResolutionScope) -> MethodBlock:
        return replace(
            block,
            attributes=tuple(self._resolve_attr(a, scope) for a in block.attributes),
            functions=tuple(self._resolve_function(fn, scope) for fn in block.functions),
        )

    def _resolve_enum_block(
        self, block: EnumerationBlock, scope: _ResolutionScope
    ) -> EnumerationBlock:
        return replace(
            block,
            attributes=tuple(self._resolve_attr(a, scope) for a in block.attributes),
            members=tuple(
                EnumMember(
                    name=m.name,
                    args=tuple(self._resolve_expr(a, scope, is_lhs=False) for a in m.args),
                    span=m.span,
                )
                for m in block.members
            ),
        )

    def _resolve_function(self, fn: FunctionDef, parent_scope: _ResolutionScope) -> FunctionDef:
        body_vars, body_callables = _collect_scope_bindings(fn.body)
        param_vars = {p for p in fn.in_args if p != "~"}
        out_vars = {o for o in fn.out_args if o != "~"}
        arg_block_vars = {
            d.name.split(".", 1)[0] for ab in fn.arguments_blocks for d in ab.declarations
        }
        nested_names = frozenset(nf.name for nf in fn.nested_functions)

        fn_scope = _ResolutionScope(
            local_vars=parent_scope.local_vars
            | frozenset(param_vars | out_vars | body_vars | arg_block_vars),
            callable_vars=parent_scope.callable_vars | frozenset(body_callables),
            local_functions=parent_scope.local_functions,
            nested_functions=parent_scope.nested_functions | nested_names,
            enclosing_class=parent_scope.enclosing_class,
            source_path=parent_scope.source_path,
        )

        resolved_arg_blocks = tuple(
            ArgumentsBlock(
                attributes=tuple(self._resolve_attr(a, fn_scope) for a in ab.attributes),
                declarations=tuple(self._resolve_prop_decl(d, fn_scope) for d in ab.declarations),
                span=ab.span,
            )
            for ab in fn.arguments_blocks
        )
        resolved_body = tuple(self._resolve_stmt(stmt, fn_scope) for stmt in fn.body)
        resolved_nested = tuple(
            self._resolve_function(nf, fn_scope) for nf in fn.nested_functions
        )
        return replace(
            fn,
            arguments_blocks=resolved_arg_blocks,
            body=resolved_body,
            nested_functions=resolved_nested,
        )

    def _resolve_stmt(self, stmt: Stmt, scope: _ResolutionScope) -> Stmt:
        if isinstance(stmt, Assign):
            return replace(
                stmt,
                targets=tuple(self._resolve_expr(t, scope, is_lhs=True) for t in stmt.targets),
                value=self._resolve_expr(stmt.value, scope, is_lhs=False),
            )
        if isinstance(stmt, ExprStmt):
            return replace(stmt, expr=self._resolve_expr(stmt.expr, scope, is_lhs=False))
        if isinstance(stmt, IfStmt):
            return replace(
                stmt,
                condition=self._resolve_expr(stmt.condition, scope, is_lhs=False),
                then_body=tuple(self._resolve_stmt(s, scope) for s in stmt.then_body),
                elseif_branches=tuple(
                    IfBranch(
                        condition=self._resolve_expr(br.condition, scope, is_lhs=False),
                        body=tuple(self._resolve_stmt(s, scope) for s in br.body),
                        span=br.span,
                    )
                    for br in stmt.elseif_branches
                ),
                else_body=tuple(self._resolve_stmt(s, scope) for s in stmt.else_body),
            )
        if isinstance(stmt, SwitchStmt):
            return replace(
                stmt,
                expr=self._resolve_expr(stmt.expr, scope, is_lhs=False),
                cases=tuple(
                    SwitchCase(
                        expr=self._resolve_expr(c.expr, scope, is_lhs=False),
                        body=tuple(self._resolve_stmt(s, scope) for s in c.body),
                        span=c.span,
                    )
                    for c in stmt.cases
                ),
                otherwise_body=tuple(self._resolve_stmt(s, scope) for s in stmt.otherwise_body),
            )
        if isinstance(stmt, ForLoop):
            return replace(
                stmt,
                iterable=self._resolve_expr(stmt.iterable, scope, is_lhs=False),
                body=tuple(self._resolve_stmt(s, scope) for s in stmt.body),
                max_workers=(
                    self._resolve_expr(stmt.max_workers, scope, is_lhs=False)
                    if stmt.max_workers is not None
                    else None
                ),
            )
        if isinstance(stmt, WhileLoop):
            return replace(
                stmt,
                condition=self._resolve_expr(stmt.condition, scope, is_lhs=False),
                body=tuple(self._resolve_stmt(s, scope) for s in stmt.body),
            )
        if isinstance(stmt, TryStmt):
            return replace(
                stmt,
                try_body=tuple(self._resolve_stmt(s, scope) for s in stmt.try_body),
                catch_body=tuple(self._resolve_stmt(s, scope) for s in stmt.catch_body),
            )
        if isinstance(stmt, SpmdStmt):
            return replace(
                stmt,
                args=tuple(self._resolve_expr(a, scope, is_lhs=False) for a in stmt.args),
                body=tuple(self._resolve_stmt(s, scope) for s in stmt.body),
            )
        return stmt

    def _resolve_expr(self, expr: Expr, scope: _ResolutionScope, *, is_lhs: bool) -> Expr:
        if isinstance(expr, AmbiguousAccess):
            return self._resolve_ambiguous_access(expr, scope, is_lhs=is_lhs)
        if isinstance(expr, IndexAccess):
            return replace(
                expr,
                target=self._resolve_expr(expr.target, scope, is_lhs=is_lhs),
                indices=tuple(self._resolve_expr(i, scope, is_lhs=False) for i in expr.indices),
            )
        if isinstance(expr, Call):
            return replace(
                expr,
                target=self._resolve_expr(expr.target, scope, is_lhs=False),
                args=tuple(self._resolve_expr(a, scope, is_lhs=False) for a in expr.args),
            )
        if isinstance(expr, UnaryOp):
            return replace(expr, operand=self._resolve_expr(expr.operand, scope, is_lhs=False))
        if isinstance(expr, BinaryOp):
            return replace(
                expr,
                left=self._resolve_expr(expr.left, scope, is_lhs=False),
                right=self._resolve_expr(expr.right, scope, is_lhs=False),
            )
        if isinstance(expr, ColonExpr):
            return replace(
                expr,
                start=(
                    self._resolve_expr(expr.start, scope, is_lhs=False)
                    if expr.start is not None
                    else None
                ),
                step=(
                    self._resolve_expr(expr.step, scope, is_lhs=False)
                    if expr.step is not None
                    else None
                ),
                stop=(
                    self._resolve_expr(expr.stop, scope, is_lhs=False)
                    if expr.stop is not None
                    else None
                ),
            )
        if isinstance(expr, MatrixLiteral):
            return replace(
                expr,
                rows=tuple(
                    tuple(self._resolve_expr(e, scope, is_lhs=False) for e in row)
                    for row in expr.rows
                ),
            )
        if isinstance(expr, CellLiteral):
            return replace(
                expr,
                rows=tuple(
                    tuple(self._resolve_expr(e, scope, is_lhs=False) for e in row)
                    for row in expr.rows
                ),
            )
        if isinstance(expr, AnonymousFunc):
            anon_scope = replace(
                scope,
                local_vars=scope.local_vars | frozenset(p for p in expr.params if p != "~"),
            )
            return replace(expr, body=self._resolve_expr(expr.body, anon_scope, is_lhs=False))
        if isinstance(expr, FieldAccess):
            return replace(expr, target=self._resolve_expr(expr.target, scope, is_lhs=is_lhs))
        if isinstance(expr, DynamicFieldAccess):
            return replace(
                expr,
                target=self._resolve_expr(expr.target, scope, is_lhs=is_lhs),
                field_expr=self._resolve_expr(expr.field_expr, scope, is_lhs=False),
            )
        if isinstance(expr, SuperclassAccess):
            return replace(expr, target=self._resolve_expr(expr.target, scope, is_lhs=False))
        return expr

    def _resolve_ambiguous_access(
        self,
        node: AmbiguousAccess,
        scope: _ResolutionScope,
        *,
        is_lhs: bool,
    ) -> Call | IndexAccess:
        resolved_target = self._resolve_expr(node.target, scope, is_lhs=is_lhs)
        resolved_args = tuple(self._resolve_expr(a, scope, is_lhs=False) for a in node.args)

        # 1. LHS of assignment (`a(i) = val`, `s.f(i) = val`) is always indexing.
        if is_lhs:
            return IndexAccess(
                target=resolved_target,
                indices=resolved_args,
                is_cell=False,
                span=node.span,
            )

        # 2. Explicit callable targets.
        if isinstance(resolved_target, SuperclassAccess):
            return Call(
                target=resolved_target,
                args=resolved_args,
                resolution="superclass_call",
                span=node.span,
            )
        if isinstance(resolved_target, (AnonymousFunc, FuncHandle)):
            return Call(
                target=resolved_target,
                args=resolved_args,
                resolution="function_handle",
                span=node.span,
            )

        # 3. Direct identifier `a(i)`.
        if isinstance(resolved_target, Identifier):
            return self._resolve_identifier_access(
                resolved_target, resolved_args, scope, node.span
            )

        # 4. Dotted access `a.b(i)` / `pkg.func(i)` / `Class.staticMethod(i)`.
        if isinstance(resolved_target, FieldAccess):
            return self._resolve_field_access(resolved_target, resolved_args, scope, node.span)

        # 5. Chained indexing on arrays/cells/matrices/dynamic fields.
        if isinstance(
            resolved_target, (IndexAccess, MatrixLiteral, CellLiteral, DynamicFieldAccess)
        ):
            return IndexAccess(
                target=resolved_target,
                indices=resolved_args,
                is_cell=False,
                span=node.span,
            )

        return Call(
            target=resolved_target,
            args=resolved_args,
            resolution="unknown_call",
            span=node.span,
        )

    def _resolve_identifier_access(
        self,
        target: Identifier,
        args: tuple[Expr, ...],
        scope: _ResolutionScope,
        span: object,
    ) -> Call | IndexAccess:
        from matlab_ir.nodes import SourceSpan

        typed_span = span if isinstance(span, SourceSpan) else None
        name = target.name

        if name in scope.callable_vars:
            return Call(target=target, args=args, resolution="function_handle", span=typed_span)

        if name in scope.local_vars:
            return IndexAccess(target=target, indices=args, is_cell=False, span=typed_span)

        if name in scope.nested_functions:
            return Call(target=target, args=args, resolution="nested_function", span=typed_span)

        if name in scope.local_functions:
            return Call(target=target, args=args, resolution="local_function", span=typed_span)

        if self._table.is_private_helper(scope.source_path, name):
            return Call(target=target, args=args, resolution="private_function", span=typed_span)

        if self._table.is_builtin(name):
            return Call(target=target, args=args, resolution="builtin", span=typed_span)

        if self._table.is_class(name):
            return Call(target=target, args=args, resolution="class_constructor", span=typed_span)

        if scope.enclosing_class and self._table.is_static_method(scope.enclosing_class, name):
            if self._table.is_workspace_function(name):
                return Call(
                    target=target, args=args, resolution="workspace_function", span=typed_span
                )
            if not args:
                return Call(target=target, args=args, resolution="static_method", span=typed_span)

        if scope.enclosing_class and self._table.is_class_method(scope.enclosing_class, name):
            return Call(target=target, args=args, resolution="class_method", span=typed_span)

        if self._table.is_workspace_function(name):
            return Call(target=target, args=args, resolution="workspace_function", span=typed_span)

        if self._table.is_any_class_method(name):
            return Call(target=target, args=args, resolution="class_method", span=typed_span)

        if _has_indexing_only_arg(args):
            return IndexAccess(target=target, indices=args, is_cell=False, span=typed_span)

        return Call(target=target, args=args, resolution="unknown_call", span=typed_span)

    def _resolve_field_access(
        self,
        target: FieldAccess,
        args: tuple[Expr, ...],
        scope: _ResolutionScope,
        span: object,
    ) -> Call | IndexAccess:
        from matlab_ir.nodes import SourceSpan

        typed_span = span if isinstance(span, SourceSpan) else None
        dotted = _extract_dotted_name(target)
        field_name = target.field

        if dotted is not None:
            full_name = ".".join(dotted)
            prefix = ".".join(dotted[:-1])
            if self._table.is_package_member(full_name) or self._table.is_package(prefix):
                return Call(
                    target=target, args=args, resolution="package_function", span=typed_span
                )
            if self._table.is_class(prefix):
                return Call(
                    target=target, args=args, resolution="class_static_method", span=typed_span
                )

        if _has_indexing_only_arg(args):
            return IndexAccess(target=target, indices=args, is_cell=False, span=typed_span)

        if len(args) == 0:
            return Call(target=target, args=args, resolution="method_call", span=typed_span)

        if scope.enclosing_class and self._table.is_class_property(
            scope.enclosing_class, field_name
        ):
            return IndexAccess(target=target, indices=args, is_cell=False, span=typed_span)

        if scope.enclosing_class and self._table.is_class_method(
            scope.enclosing_class, field_name
        ):
            return Call(target=target, args=args, resolution="method_call", span=typed_span)

        if self._table.is_any_class_method(field_name) and not self._table.is_any_class_property(
            field_name
        ):
            return Call(target=target, args=args, resolution="method_call", span=typed_span)

        if self._table.is_any_class_property(field_name):
            return IndexAccess(target=target, indices=args, is_cell=False, span=typed_span)

        if self._table.is_builtin(field_name):
            return Call(target=target, args=args, resolution="method_call", span=typed_span)

        return IndexAccess(target=target, indices=args, is_cell=False, span=typed_span)


def resolve_symbols(
    module: Module,
    symbol_table: MatlabSymbolTable | None = None,
) -> Module:
    """Disambiguate all ``AmbiguousAccess`` nodes in *module* into ``Call`` or ``IndexAccess``."""
    table = symbol_table if symbol_table is not None else MatlabSymbolTable()
    return _SymbolResolver(table, module).resolve_module()
