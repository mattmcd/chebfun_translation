"""ANTLR4 parse-tree visitor (``ParseTreeToIR``) lowering MATLAB parse trees to raw IR."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Literal, cast

from matlab_antlr.generated.MatlabParser import MatlabParser
from matlab_antlr.generated.MatlabParserVisitor import MatlabParserVisitor
from matlab_ir.nodes import (
    AmbiguousAccess,
    AnonymousFunc,
    ArgumentsBlock,
    Assign,
    Attribute,
    BinaryOp,
    CellLiteral,
    CharLiteral,
    ClassDef,
    ColonExpr,
    CommandStmt,
    DynamicFieldAccess,
    EndIndex,
    EnumerationBlock,
    EnumMember,
    EventBlock,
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
    IgnoredOutput,
    IndexAccess,
    JumpStmt,
    MatrixLiteral,
    MetaclassQuery,
    MethodBlock,
    MethodSignature,
    Module,
    NumberLiteral,
    PersistentStmt,
    PropertyBlock,
    PropertyDecl,
    SourceSpan,
    SpmdStmt,
    Stmt,
    StringLiteral,
    SuperclassAccess,
    SwitchCase,
    SwitchStmt,
    TryStmt,
    UnaryOp,
    WhileLoop,
)


def _span_of(ctx: Any) -> SourceSpan | None:
    start = getattr(ctx, "start", None)
    stop = getattr(ctx, "stop", None)
    if start is None:
        return None
    if stop is None:
        stop = start
    end_text = getattr(stop, "text", "") or ""
    end_col = int(stop.column) + len(end_text)
    return SourceSpan(
        start_line=int(start.line),
        start_col=int(start.column),
        end_line=int(stop.line),
        end_col=end_col,
    )


def _unescape_char_vector(raw: str) -> str:
    if len(raw) >= 2 and raw[0] == "'" and raw[-1] == "'":
        return raw[1:-1].replace("''", "'")
    return raw


def _unescape_string_literal(raw: str) -> str:
    if len(raw) >= 2 and raw[0] == '"' and raw[-1] == '"':
        return raw[1:-1].replace('""', '"')
    return raw


class ParseTreeToIR(MatlabParserVisitor):
    """Lower a ``matlab-antlr`` parse tree into raw immutable ``matlab-ir`` nodes.

    ``a(i)`` expressions are emitted as ``AmbiguousAccess`` nodes so that the
    subsequent Symbol Resolution Pass can disambiguate them into ``Call`` or
    ``IndexAccess``.
    """

    def __init__(self, *, module_name: str = "<anonymous>", source_path: str | None = None) -> None:
        super().__init__()
        self._module_name = module_name
        self._source_path = source_path
        self._in_assign_lhs = False

    def lower(self, tree: Any) -> Module:
        """Lower a ``sourceFile`` parse tree into a ``Module`` IR node."""
        result = self.visit(tree)
        if not isinstance(result, Module):
            msg = f"Expected Module from sourceFile visitor, got {type(result).__name__}"
            raise TypeError(msg)
        return result

    # ------------------------------------------------------------------
    # Top-level file rules
    # ------------------------------------------------------------------

    def visitSourceFile(self, ctx: MatlabParser.SourceFileContext) -> Module:
        if ctx.classDefFile() is not None:
            return cast(Module, self.visit(ctx.classDefFile()))
        if ctx.scriptOrFunctionFile() is not None:
            return cast(Module, self.visit(ctx.scriptOrFunctionFile()))
        return Module(
            kind="script",
            name=self._module_name,
            source_path=self._source_path,
            span=_span_of(ctx),
        )

    def visitClassDefFile(self, ctx: MatlabParser.ClassDefFileContext) -> Module:
        cls_node = cast(ClassDef, self.visit(ctx.classDef()))
        helper_funcs: list[FunctionDef] = []
        for fn_ctx in ctx.functionDef():
            fn, lifted = self._visit_function_with_unclosed_lifting(fn_ctx)
            helper_funcs.append(fn)
            helper_funcs.extend(lifted)
        return Module(
            kind="classdef",
            name=cls_node.name if self._module_name == "<anonymous>" else self._module_name,
            source_path=self._source_path,
            classes=(cls_node,),
            functions=tuple(helper_funcs),
            span=_span_of(ctx),
        )

    def visitScriptOrFunctionFile(self, ctx: MatlabParser.ScriptOrFunctionFileContext) -> Module:
        functions: list[FunctionDef] = []
        statements: list[Stmt] = []
        first_kind: Literal["script", "function"] | None = None

        for child in ctx.children or []:
            if isinstance(child, MatlabParser.FunctionDefContext):
                if first_kind is None:
                    first_kind = "function"
                fn, lifted = self._visit_function_with_unclosed_lifting(child)
                functions.append(fn)
                functions.extend(lifted)
            elif isinstance(child, MatlabParser.StatementContext):
                if first_kind is None:
                    first_kind = "script"
                stmt = self._visit_statement(child, next_sibling=self._next_child(ctx, child))
                if stmt is not None:
                    statements.append(stmt)

        kind: Literal["script", "function"] = first_kind or "script"
        name = self._module_name
        if name == "<anonymous>" and kind == "function" and functions:
            name = functions[0].name
        return Module(
            kind=kind,
            name=name,
            source_path=self._source_path,
            functions=tuple(functions),
            statements=tuple(statements),
            span=_span_of(ctx),
        )

    # ------------------------------------------------------------------
    # Class definitions
    # ------------------------------------------------------------------

    def visitClassDef(self, ctx: MatlabParser.ClassDefContext) -> ClassDef:
        attrs = self._visit_attr_list(ctx.attrList())
        name = ctx.className().getText()
        supers = (
            tuple(q.getText() for q in ctx.superclassList().qualifiedName())
            if ctx.superclassList() is not None
            else ()
        )
        prop_blocks: list[PropertyBlock] = []
        method_blocks: list[MethodBlock] = []
        event_blocks: list[EventBlock] = []
        enum_blocks: list[EnumerationBlock] = []

        for member_ctx in ctx.classMemberBlock():
            if member_ctx.propertiesBlock() is not None:
                prop_blocks.append(cast(PropertyBlock, self.visit(member_ctx.propertiesBlock())))
            elif member_ctx.methodsBlock() is not None:
                method_blocks.append(cast(MethodBlock, self.visit(member_ctx.methodsBlock())))
            elif member_ctx.eventsBlock() is not None:
                event_blocks.append(cast(EventBlock, self.visit(member_ctx.eventsBlock())))
            elif member_ctx.enumerationBlock() is not None:
                enum_blocks.append(
                    cast(EnumerationBlock, self.visit(member_ctx.enumerationBlock()))
                )

        return ClassDef(
            name=name,
            superclasses=supers,
            attributes=attrs,
            property_blocks=tuple(prop_blocks),
            method_blocks=tuple(method_blocks),
            event_blocks=tuple(event_blocks),
            enumeration_blocks=tuple(enum_blocks),
            span=_span_of(ctx),
        )

    def _visit_attr_list(self, ctx: MatlabParser.AttrListContext | None) -> tuple[Attribute, ...]:
        if ctx is None:
            return ()
        return tuple(cast(Attribute, self.visit(a)) for a in ctx.attr())

    def visitAttr(self, ctx: MatlabParser.AttrContext) -> Attribute:
        return Attribute(
            name=ctx.qualifiedName().getText(),
            negated=ctx.TILDE() is not None,
            value=cast(Expr, self.visit(ctx.expr())) if ctx.expr() is not None else None,
            span=_span_of(ctx),
        )

    def visitPropertiesBlock(self, ctx: MatlabParser.PropertiesBlockContext) -> PropertyBlock:
        return PropertyBlock(
            attributes=self._visit_attr_list(ctx.attrList()),
            properties=tuple(cast(PropertyDecl, self.visit(p)) for p in ctx.propertyDecl()),
            span=_span_of(ctx),
        )

    def visitPropertyDecl(self, ctx: MatlabParser.PropertyDeclContext) -> PropertyDecl:
        dims = (
            tuple(cast(Expr, self.visit(d)) for d in ctx.propertyDimensions().dimSpec())
            if ctx.propertyDimensions() is not None
            else ()
        )
        type_name = ctx.qualifiedName().getText() if ctx.qualifiedName() is not None else None
        validators = (
            tuple(cast(Expr, self.visit(e)) for e in ctx.propertyValidators().expr())
            if ctx.propertyValidators() is not None
            else ()
        )
        default = cast(Expr, self.visit(ctx.expr())) if ctx.expr() is not None else None
        return PropertyDecl(
            name=ctx.ident().getText(),
            dimensions=dims,
            type_name=type_name,
            validators=validators,
            default=default,
            span=_span_of(ctx),
        )

    def visitDimSpec(self, ctx: MatlabParser.DimSpecContext) -> Expr:
        if ctx.COLON() is not None:
            return ColonExpr(span=_span_of(ctx))
        return cast(Expr, self.visit(ctx.expr()))

    def visitMethodsBlock(self, ctx: MatlabParser.MethodsBlockContext) -> MethodBlock:
        funcs: list[FunctionDef] = []
        sigs: list[MethodSignature] = []
        for item in ctx.methodItem():
            if item.functionDef() is not None:
                funcs.append(cast(FunctionDef, self.visit(item.functionDef())))
            elif item.methodSignatureDecl() is not None:
                sigs.append(cast(MethodSignature, self.visit(item.methodSignatureDecl())))
        return MethodBlock(
            attributes=self._visit_attr_list(ctx.attrList()),
            functions=tuple(funcs),
            signatures=tuple(sigs),
            span=_span_of(ctx),
        )

    def visitMethodSignatureDecl(
        self, ctx: MatlabParser.MethodSignatureDeclContext
    ) -> MethodSignature:
        name, in_args, out_args = self._extract_func_signature(ctx.funcSignature())
        return MethodSignature(
            name=name,
            in_args=in_args,
            out_args=out_args,
            span=_span_of(ctx),
        )

    def visitEventsBlock(self, ctx: MatlabParser.EventsBlockContext) -> EventBlock:
        return EventBlock(
            attributes=self._visit_attr_list(ctx.attrList()),
            events=tuple(i.getText() for i in ctx.ident()),
            span=_span_of(ctx),
        )

    def visitEnumerationBlock(self, ctx: MatlabParser.EnumerationBlockContext) -> EnumerationBlock:
        return EnumerationBlock(
            attributes=self._visit_attr_list(ctx.attrList()),
            members=tuple(cast(EnumMember, self.visit(m)) for m in ctx.enumMember()),
            span=_span_of(ctx),
        )

    def visitEnumMember(self, ctx: MatlabParser.EnumMemberContext) -> EnumMember:
        args = (
            tuple(cast(Expr, self.visit(a)) for a in ctx.argList().arg())
            if ctx.argList() is not None
            else ()
        )
        return EnumMember(name=ctx.ident().getText(), args=args, span=_span_of(ctx))

    # ------------------------------------------------------------------
    # Functions & Arguments blocks
    # ------------------------------------------------------------------

    def _extract_func_signature(
        self, sig_ctx: MatlabParser.FuncSignatureContext
    ) -> tuple[str, tuple[str, ...], tuple[str, ...]]:
        if sig_ctx.funcName() is not None:
            name = sig_ctx.funcName().getText()
        else:
            name = "end"

        out_args: tuple[str, ...] = ()
        if sig_ctx.funcOutput() is not None:
            out_ctx = sig_ctx.funcOutput()
            if out_ctx.LBRACK() is not None:
                out_args = tuple(item.getText() for item in out_ctx.funcOutputItem())
            else:
                out_args = (out_ctx.getText(),)

        in_args: tuple[str, ...] = ()
        if sig_ctx.funcParams() is not None:
            in_args = tuple(p.getText() for p in sig_ctx.funcParams().funcParam())

        return name, in_args, out_args

    def _visit_function_with_unclosed_lifting(
        self, ctx: MatlabParser.FunctionDefContext
    ) -> tuple[FunctionDef, list[FunctionDef]]:
        """Lower a functionDef and lift sibling functions if ``end`` was omitted."""
        name, in_args, out_args = self._extract_func_signature(ctx.funcSignature())
        has_end = ctx.END() is not None

        body: list[Stmt] = []
        nested: list[FunctionDef] = []
        lifted_siblings: list[FunctionDef] = []
        arg_blocks: list[ArgumentsBlock] = []

        for child in ctx.children or []:
            if isinstance(child, MatlabParser.ArgumentsBlockContext):
                arg_blocks.append(cast(ArgumentsBlock, self.visit(child)))
            elif isinstance(child, MatlabParser.FunctionDefContext):
                sub_fn, sub_lifted = self._visit_function_with_unclosed_lifting(child)
                if has_end:
                    nested.append(sub_fn)
                    nested.extend(sub_lifted)
                else:
                    lifted_siblings.append(sub_fn)
                    lifted_siblings.extend(sub_lifted)
            elif isinstance(child, MatlabParser.StatementContext):
                stmt = self._visit_statement(child, next_sibling=self._next_child(ctx, child))
                if stmt is not None:
                    body.append(stmt)

        fn = FunctionDef(
            name=name,
            in_args=in_args,
            out_args=out_args,
            body=tuple(body),
            nested_functions=tuple(nested),
            arguments_blocks=tuple(arg_blocks),
            uses_varargin="varargin" in in_args,
            uses_varargout="varargout" in out_args,
            span=_span_of(ctx),
        )
        return fn, lifted_siblings

    def visitFunctionDef(self, ctx: MatlabParser.FunctionDefContext) -> FunctionDef:
        fn, _ = self._visit_function_with_unclosed_lifting(ctx)
        return fn

    def visitArgumentsBlock(self, ctx: MatlabParser.ArgumentsBlockContext) -> ArgumentsBlock:
        return ArgumentsBlock(
            attributes=self._visit_attr_list(ctx.attrList()),
            declarations=tuple(cast(PropertyDecl, self.visit(d)) for d in ctx.argumentDecl()),
            span=_span_of(ctx),
        )

    def visitArgumentDecl(self, ctx: MatlabParser.ArgumentDeclContext) -> PropertyDecl:
        qnames = ctx.qualifiedName()
        name = qnames[0].getText()
        type_name = qnames[1].getText() if len(qnames) > 1 else None
        dims = (
            tuple(cast(Expr, self.visit(d)) for d in ctx.propertyDimensions().dimSpec())
            if ctx.propertyDimensions() is not None
            else ()
        )
        validators = (
            tuple(cast(Expr, self.visit(e)) for e in ctx.propertyValidators().expr())
            if ctx.propertyValidators() is not None
            else ()
        )
        default = cast(Expr, self.visit(ctx.expr())) if ctx.expr() is not None else None
        return PropertyDecl(
            name=name,
            dimensions=dims,
            type_name=type_name,
            validators=validators,
            default=default,
            span=_span_of(ctx),
        )

    # ------------------------------------------------------------------
    # Statements
    # ------------------------------------------------------------------

    @staticmethod
    def _next_child(parent: Any, child: Any) -> Any:
        children = parent.children or []
        for idx, item in enumerate(children):
            if item is child:
                return children[idx + 1] if idx + 1 < len(children) else None
        return None

    @staticmethod
    def _is_semicolon_sep(node: Any) -> bool:
        return isinstance(node, MatlabParser.SepContext) and node.SEMI() is not None

    def _visit_stmt_list(self, ctx: MatlabParser.StmtListContext | None) -> tuple[Stmt, ...]:
        if ctx is None:
            return ()
        stmts: list[Stmt] = []
        children = ctx.children or []
        for idx, child in enumerate(children):
            if isinstance(child, MatlabParser.StatementContext):
                nxt = children[idx + 1] if idx + 1 < len(children) else None
                stmt = self._visit_statement(child, next_sibling=nxt)
                if stmt is not None:
                    stmts.append(stmt)
        return tuple(stmts)

    def _visit_statement(
        self, ctx: MatlabParser.StatementContext, *, next_sibling: Any = None
    ) -> Stmt | None:
        if ctx.exprOrAssignStmt() is not None:
            return self._visit_expr_or_assign(
                ctx.exprOrAssignStmt(), suppressed=self._is_semicolon_sep(next_sibling)
            )
        return cast(Stmt, self.visitChildren(ctx))

    def visitIfStmt(self, ctx: MatlabParser.IfStmtContext) -> IfStmt:
        cond = cast(Expr, self.visit(ctx.expr()))
        then_body = self._visit_stmt_list(ctx.stmtList())
        elseif_branches = tuple(
            IfBranch(
                condition=cast(Expr, self.visit(br.expr())),
                body=self._visit_stmt_list(br.stmtList()),
                span=_span_of(br),
            )
            for br in ctx.elseifClause()
        )
        else_body = (
            self._visit_stmt_list(ctx.elseClause().stmtList())
            if ctx.elseClause() is not None
            else ()
        )
        return IfStmt(
            condition=cond,
            then_body=then_body,
            elseif_branches=elseif_branches,
            else_body=else_body,
            span=_span_of(ctx),
        )

    def visitSwitchStmt(self, ctx: MatlabParser.SwitchStmtContext) -> SwitchStmt:
        cases = tuple(
            SwitchCase(
                expr=cast(Expr, self.visit(c.expr())),
                body=self._visit_stmt_list(c.stmtList()),
                span=_span_of(c),
            )
            for c in ctx.caseClause()
        )
        otherwise = (
            self._visit_stmt_list(ctx.otherwiseClause().stmtList())
            if ctx.otherwiseClause() is not None
            else ()
        )
        return SwitchStmt(
            expr=cast(Expr, self.visit(ctx.expr())),
            cases=cases,
            otherwise_body=otherwise,
            span=_span_of(ctx),
        )

    def visitForStmt(self, ctx: MatlabParser.ForStmtContext) -> ForLoop:
        hdr = ctx.forHeader()
        return ForLoop(
            var=hdr.ident().getText(),
            iterable=cast(Expr, self.visit(hdr.expr())),
            body=self._visit_stmt_list(ctx.stmtList()),
            is_parfor=False,
            span=_span_of(ctx),
        )

    def visitParforStmt(self, ctx: MatlabParser.ParforStmtContext) -> ForLoop:
        hdr = ctx.parforHeader()
        exprs = hdr.expr()
        iterable = cast(Expr, self.visit(exprs[0]))
        max_workers = cast(Expr, self.visit(exprs[1])) if len(exprs) > 1 else None
        return ForLoop(
            var=hdr.ident().getText(),
            iterable=iterable,
            body=self._visit_stmt_list(ctx.stmtList()),
            is_parfor=True,
            max_workers=max_workers,
            span=_span_of(ctx),
        )

    def visitWhileStmt(self, ctx: MatlabParser.WhileStmtContext) -> WhileLoop:
        return WhileLoop(
            condition=cast(Expr, self.visit(ctx.expr())),
            body=self._visit_stmt_list(ctx.stmtList()),
            span=_span_of(ctx),
        )

    def visitTryStmt(self, ctx: MatlabParser.TryStmtContext) -> TryStmt:
        catch_var: str | None = None
        catch_body: tuple[Stmt, ...] = ()
        if ctx.catchClause() is not None:
            cc = ctx.catchClause()
            if cc.ident() is not None:
                catch_var = cc.ident().getText()
            catch_body = self._visit_stmt_list(cc.stmtList())
        return TryStmt(
            try_body=self._visit_stmt_list(ctx.stmtList()),
            catch_var=catch_var,
            catch_body=catch_body,
            span=_span_of(ctx),
        )

    def visitSpmdStmt(self, ctx: MatlabParser.SpmdStmtContext) -> SpmdStmt:
        args = (
            tuple(cast(Expr, self.visit(a)) for a in ctx.argList().arg())
            if ctx.argList() is not None
            else ()
        )
        return SpmdStmt(
            args=args,
            body=self._visit_stmt_list(ctx.stmtList()),
            span=_span_of(ctx),
        )

    def visitGlobalStmt(self, ctx: MatlabParser.GlobalStmtContext) -> GlobalStmt:
        return GlobalStmt(names=tuple(i.getText() for i in ctx.ident()), span=_span_of(ctx))

    def visitPersistentStmt(self, ctx: MatlabParser.PersistentStmtContext) -> PersistentStmt:
        return PersistentStmt(names=tuple(i.getText() for i in ctx.ident()), span=_span_of(ctx))

    def visitJumpStmt(self, ctx: MatlabParser.JumpStmtContext) -> JumpStmt:
        if ctx.BREAK() is not None:
            kind: Literal["break", "continue", "return"] = "break"
        elif ctx.CONTINUE() is not None:
            kind = "continue"
        else:
            kind = "return"
        return JumpStmt(kind=kind, span=_span_of(ctx))

    def visitCommandStmt(self, ctx: MatlabParser.CommandStmtContext) -> CommandStmt:
        return CommandStmt(
            command=ctx.ident().getText(),
            args=tuple(tok.getText() for tok in ctx.COMMAND_ARG()),
            span=_span_of(ctx),
        )

    def _visit_expr_or_assign(
        self, ctx: MatlabParser.ExprOrAssignStmtContext, *, suppressed: bool
    ) -> Stmt:
        span = _span_of(ctx)
        if ctx.TILDE() is not None:
            value = cast(Expr, self.visit(ctx.expr(0)))
            return Assign(
                targets=(IgnoredOutput(span=span),),
                value=value,
                is_multi=False,
                span=span,
            )

        exprs = ctx.expr()
        if ctx.ASSIGN() is not None:
            prev_lhs = self._in_assign_lhs
            self._in_assign_lhs = True
            try:
                lhs = cast(Expr, self.visit(exprs[0]))
            finally:
                self._in_assign_lhs = prev_lhs
            rhs = cast(Expr, self.visit(exprs[1]))
            if isinstance(lhs, MatrixLiteral):
                flat_targets = tuple(elem for row in lhs.rows for elem in row)
                return Assign(targets=flat_targets, value=rhs, is_multi=True, span=span)
            return Assign(targets=(lhs,), value=rhs, is_multi=False, span=span)

        return ExprStmt(
            expr=cast(Expr, self.visit(exprs[0])),
            suppressed=suppressed,
            span=span,
        )

    # ------------------------------------------------------------------
    # Expressions
    # ------------------------------------------------------------------

    def visitPrimaryExpression(self, ctx: MatlabParser.PrimaryExpressionContext) -> Expr:
        return cast(Expr, self.visit(ctx.primaryExpr()))

    def visitPrimaryExpr(self, ctx: MatlabParser.PrimaryExprContext) -> Expr:
        span = _span_of(ctx)
        if ctx.NUMBER() is not None:
            raw = ctx.NUMBER().getText()
            return NumberLiteral(
                raw=raw,
                is_imaginary=raw[-1] in ("i", "I", "j", "J"),
                span=span,
            )
        if ctx.CHAR_VECTOR() is not None:
            return CharLiteral(value=_unescape_char_vector(ctx.CHAR_VECTOR().getText()), span=span)
        if ctx.STRING_LITERAL() is not None:
            return StringLiteral(
                value=_unescape_string_literal(ctx.STRING_LITERAL().getText()), span=span
            )
        if ctx.END_INDEX() is not None:
            return EndIndex(span=span)
        if ctx.ident() is not None:
            return Identifier(name=ctx.ident().getText(), span=span)
        if ctx.funcHandle() is not None:
            return FuncHandle(target=ctx.funcHandle().qualifiedName().getText(), span=span)
        if ctx.metaclassQuery() is not None:
            return MetaclassQuery(target=ctx.metaclassQuery().qualifiedName().getText(), span=span)
        if ctx.matrixLiteral() is not None:
            return cast(Expr, self.visit(ctx.matrixLiteral()))
        if ctx.cellLiteral() is not None:
            return cast(Expr, self.visit(ctx.cellLiteral()))
        return cast(Expr, self.visit(ctx.expr()))

    def visitCallOrIndexExpr(self, ctx: MatlabParser.CallOrIndexExprContext) -> AmbiguousAccess:
        target = cast(Expr, self.visit(ctx.expr()))
        args = (
            tuple(cast(Expr, self.visit(a)) for a in ctx.argList().arg())
            if ctx.argList() is not None
            else ()
        )
        return AmbiguousAccess(target=target, args=args, span=_span_of(ctx))

    def visitCellIndexExpr(self, ctx: MatlabParser.CellIndexExprContext) -> IndexAccess:
        target = cast(Expr, self.visit(ctx.expr()))
        indices = (
            tuple(cast(Expr, self.visit(a)) for a in ctx.argList().arg())
            if ctx.argList() is not None
            else ()
        )
        return IndexAccess(target=target, indices=indices, is_cell=True, span=_span_of(ctx))

    def visitFieldAccessExpr(self, ctx: MatlabParser.FieldAccessExprContext) -> FieldAccess:
        return FieldAccess(
            target=cast(Expr, self.visit(ctx.expr())),
            field=ctx.ident().getText(),
            span=_span_of(ctx),
        )

    def visitDynamicFieldAccessExpr(
        self, ctx: MatlabParser.DynamicFieldAccessExprContext
    ) -> DynamicFieldAccess:
        exprs = ctx.expr()
        return DynamicFieldAccess(
            target=cast(Expr, self.visit(exprs[0])),
            field_expr=cast(Expr, self.visit(exprs[1])),
            span=_span_of(ctx),
        )

    def visitSuperclassAccessExpr(
        self, ctx: MatlabParser.SuperclassAccessExprContext
    ) -> SuperclassAccess:
        return SuperclassAccess(
            target=cast(Expr, self.visit(ctx.expr())),
            superclass=ctx.qualifiedName().getText(),
            span=_span_of(ctx),
        )

    def visitTransposeExpr(self, ctx: MatlabParser.TransposeExprContext) -> UnaryOp:
        op = "'" if ctx.TRANSPOSE() is not None else ".'"
        return UnaryOp(op=op, operand=cast(Expr, self.visit(ctx.expr())), span=_span_of(ctx))

    def visitUnaryExpr(self, ctx: MatlabParser.UnaryExprContext) -> UnaryOp:
        op = ctx.children[0].getText()
        return UnaryOp(op=op, operand=cast(Expr, self.visit(ctx.expr())), span=_span_of(ctx))

    def _visit_binary(self, ctx: Any) -> BinaryOp:
        exprs = ctx.expr()
        op = ctx.children[1].getText()
        return BinaryOp(
            op=op,
            left=cast(Expr, self.visit(exprs[0])),
            right=cast(Expr, self.visit(exprs[1])),
            span=_span_of(ctx),
        )

    def visitPowerExpr(self, ctx: MatlabParser.PowerExprContext) -> BinaryOp:
        return self._visit_binary(ctx)

    def visitMultiplicativeExpr(self, ctx: MatlabParser.MultiplicativeExprContext) -> BinaryOp:
        return self._visit_binary(ctx)

    def visitAdditiveExpr(self, ctx: MatlabParser.AdditiveExprContext) -> BinaryOp:
        return self._visit_binary(ctx)

    def visitRelationalExpr(self, ctx: MatlabParser.RelationalExprContext) -> BinaryOp:
        return self._visit_binary(ctx)

    def visitElemAndExpr(self, ctx: MatlabParser.ElemAndExprContext) -> BinaryOp:
        return self._visit_binary(ctx)

    def visitElemOrExpr(self, ctx: MatlabParser.ElemOrExprContext) -> BinaryOp:
        return self._visit_binary(ctx)

    def visitShortAndExpr(self, ctx: MatlabParser.ShortAndExprContext) -> BinaryOp:
        return self._visit_binary(ctx)

    def visitShortOrExpr(self, ctx: MatlabParser.ShortOrExprContext) -> BinaryOp:
        return self._visit_binary(ctx)

    def visitColonExpr(self, ctx: MatlabParser.ColonExprContext) -> ColonExpr:
        exprs = [cast(Expr, self.visit(e)) for e in ctx.expr()]
        if len(exprs) == 2:
            left, right = exprs
            if (
                isinstance(left, ColonExpr)
                and left.start is not None
                and left.step is None
                and left.stop is not None
            ):
                return ColonExpr(start=left.start, step=left.stop, stop=right, span=_span_of(ctx))
            if (
                isinstance(right, ColonExpr)
                and right.start is not None
                and right.step is None
                and right.stop is not None
            ):
                return ColonExpr(start=left, step=right.start, stop=right.stop, span=_span_of(ctx))
            return ColonExpr(start=left, step=None, stop=right, span=_span_of(ctx))
        return ColonExpr(start=exprs[0], step=exprs[1], stop=exprs[2], span=_span_of(ctx))

    def visitAnonymousFuncExpr(self, ctx: MatlabParser.AnonymousFuncExprContext) -> AnonymousFunc:
        params = tuple(p.getText() for p in ctx.funcParams().funcParam())
        body = cast(Expr, self.visit(ctx.expr()))
        return AnonymousFunc(params=params, body=body, span=_span_of(ctx))

    def visitArg(self, ctx: MatlabParser.ArgContext) -> Expr:
        span = _span_of(ctx)
        if ctx.COLON() is not None:
            return ColonExpr(span=span)
        if ctx.TILDE() is not None:
            return IgnoredOutput(span=span)
        prev_lhs = self._in_assign_lhs
        self._in_assign_lhs = False
        try:
            return cast(Expr, self.visit(ctx.expr()))
        finally:
            self._in_assign_lhs = prev_lhs

    def visitMatrixLiteral(self, ctx: MatlabParser.MatrixLiteralContext) -> MatrixLiteral:
        rows = self._visit_array_body(ctx.arrayBody())
        return MatrixLiteral(rows=rows, span=_span_of(ctx))

    def visitCellLiteral(self, ctx: MatlabParser.CellLiteralContext) -> CellLiteral:
        rows = self._visit_array_body(ctx.arrayBody())
        return CellLiteral(rows=rows, span=_span_of(ctx))

    def _visit_array_body(
        self, ctx: MatlabParser.ArrayBodyContext | None
    ) -> tuple[tuple[Expr, ...], ...]:
        if ctx is None:
            return ()
        is_top_lhs = self._in_assign_lhs
        # Only the immediate top-level `[~, x] = ...` keeps bare `~` as IgnoredOutput;
        # any nested `[...]` (e.g. `a([false, ~b]) = []`) is an ordinary value expression.
        self._in_assign_lhs = False
        try:
            out_rows: list[tuple[Expr, ...]] = []
            for row in ctx.arrayRow():
                raw_elems = [cast(Expr, self.visit(elem)) for elem in row.arrayElement()]
                if not is_top_lhs:
                    collapsed: list[Expr] = []
                    i = 0
                    n = len(raw_elems)
                    while i < n:
                        if isinstance(raw_elems[i], IgnoredOutput) and i + 1 < n:
                            collapsed.append(
                                UnaryOp(op="~", operand=raw_elems[i + 1], span=raw_elems[i].span)
                            )
                            i += 2
                        else:
                            collapsed.append(raw_elems[i])
                            i += 1
                    out_rows.append(tuple(collapsed))
                else:
                    out_rows.append(tuple(raw_elems))
            return tuple(out_rows)
        finally:
            self._in_assign_lhs = is_top_lhs

    def visitArrayElement(self, ctx: MatlabParser.ArrayElementContext) -> Expr:
        if ctx.TILDE() is not None:
            return IgnoredOutput(span=_span_of(ctx))
        return cast(Expr, self.visit(ctx.expr()))


def lower_parse_tree(
    tree: Any,
    *,
    module_name: str = "<anonymous>",
    source_path: Path | str | None = None,
) -> Module:
    """Convenience helper invoking ``ParseTreeToIR`` on an ANTLR4 parse tree."""
    path_str = str(source_path) if source_path is not None else None
    inferred_name = (
        Path(source_path).stem
        if source_path is not None and module_name == "<anonymous>"
        else module_name
    )
    return ParseTreeToIR(module_name=inferred_name, source_path=path_str).lower(tree)
