# Generated from /Users/mattmcd/Work/Projects/chebfun-translation/packages/matlab-antlr/grammar/MatlabParser.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MatlabParser import MatlabParser
else:
    from MatlabParser import MatlabParser

# This class defines a complete generic visitor for a parse tree produced by MatlabParser.

class MatlabParserVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by MatlabParser#sourceFile.
    def visitSourceFile(self, ctx:MatlabParser.SourceFileContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#classDefFile.
    def visitClassDefFile(self, ctx:MatlabParser.ClassDefFileContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#scriptOrFunctionFile.
    def visitScriptOrFunctionFile(self, ctx:MatlabParser.ScriptOrFunctionFileContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#classDef.
    def visitClassDef(self, ctx:MatlabParser.ClassDefContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#className.
    def visitClassName(self, ctx:MatlabParser.ClassNameContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#superclassList.
    def visitSuperclassList(self, ctx:MatlabParser.SuperclassListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#attrList.
    def visitAttrList(self, ctx:MatlabParser.AttrListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#attr.
    def visitAttr(self, ctx:MatlabParser.AttrContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#classMemberBlock.
    def visitClassMemberBlock(self, ctx:MatlabParser.ClassMemberBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#propertiesBlock.
    def visitPropertiesBlock(self, ctx:MatlabParser.PropertiesBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#propertyDecl.
    def visitPropertyDecl(self, ctx:MatlabParser.PropertyDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#propertyDimensions.
    def visitPropertyDimensions(self, ctx:MatlabParser.PropertyDimensionsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#dimSpec.
    def visitDimSpec(self, ctx:MatlabParser.DimSpecContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#propertyValidators.
    def visitPropertyValidators(self, ctx:MatlabParser.PropertyValidatorsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#methodsBlock.
    def visitMethodsBlock(self, ctx:MatlabParser.MethodsBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#methodItem.
    def visitMethodItem(self, ctx:MatlabParser.MethodItemContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#methodSignatureDecl.
    def visitMethodSignatureDecl(self, ctx:MatlabParser.MethodSignatureDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#eventsBlock.
    def visitEventsBlock(self, ctx:MatlabParser.EventsBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#enumerationBlock.
    def visitEnumerationBlock(self, ctx:MatlabParser.EnumerationBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#enumMember.
    def visitEnumMember(self, ctx:MatlabParser.EnumMemberContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#functionDef.
    def visitFunctionDef(self, ctx:MatlabParser.FunctionDefContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#funcSignature.
    def visitFuncSignature(self, ctx:MatlabParser.FuncSignatureContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#funcOutput.
    def visitFuncOutput(self, ctx:MatlabParser.FuncOutputContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#funcOutputItem.
    def visitFuncOutputItem(self, ctx:MatlabParser.FuncOutputItemContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#funcName.
    def visitFuncName(self, ctx:MatlabParser.FuncNameContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#funcParams.
    def visitFuncParams(self, ctx:MatlabParser.FuncParamsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#funcParam.
    def visitFuncParam(self, ctx:MatlabParser.FuncParamContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#argumentsBlock.
    def visitArgumentsBlock(self, ctx:MatlabParser.ArgumentsBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#argumentDecl.
    def visitArgumentDecl(self, ctx:MatlabParser.ArgumentDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#stmtList.
    def visitStmtList(self, ctx:MatlabParser.StmtListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#statement.
    def visitStatement(self, ctx:MatlabParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#ifStmt.
    def visitIfStmt(self, ctx:MatlabParser.IfStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#elseifClause.
    def visitElseifClause(self, ctx:MatlabParser.ElseifClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#elseClause.
    def visitElseClause(self, ctx:MatlabParser.ElseClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#switchStmt.
    def visitSwitchStmt(self, ctx:MatlabParser.SwitchStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#caseClause.
    def visitCaseClause(self, ctx:MatlabParser.CaseClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#otherwiseClause.
    def visitOtherwiseClause(self, ctx:MatlabParser.OtherwiseClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#forStmt.
    def visitForStmt(self, ctx:MatlabParser.ForStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#forHeader.
    def visitForHeader(self, ctx:MatlabParser.ForHeaderContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#parforStmt.
    def visitParforStmt(self, ctx:MatlabParser.ParforStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#parforHeader.
    def visitParforHeader(self, ctx:MatlabParser.ParforHeaderContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#whileStmt.
    def visitWhileStmt(self, ctx:MatlabParser.WhileStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#tryStmt.
    def visitTryStmt(self, ctx:MatlabParser.TryStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#catchClause.
    def visitCatchClause(self, ctx:MatlabParser.CatchClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#spmdStmt.
    def visitSpmdStmt(self, ctx:MatlabParser.SpmdStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#globalStmt.
    def visitGlobalStmt(self, ctx:MatlabParser.GlobalStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#persistentStmt.
    def visitPersistentStmt(self, ctx:MatlabParser.PersistentStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#jumpStmt.
    def visitJumpStmt(self, ctx:MatlabParser.JumpStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#commandStmt.
    def visitCommandStmt(self, ctx:MatlabParser.CommandStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#exprOrAssignStmt.
    def visitExprOrAssignStmt(self, ctx:MatlabParser.ExprOrAssignStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#SuperclassAccessExpr.
    def visitSuperclassAccessExpr(self, ctx:MatlabParser.SuperclassAccessExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#ShortOrExpr.
    def visitShortOrExpr(self, ctx:MatlabParser.ShortOrExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#PrimaryExpression.
    def visitPrimaryExpression(self, ctx:MatlabParser.PrimaryExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#CellIndexExpr.
    def visitCellIndexExpr(self, ctx:MatlabParser.CellIndexExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#RelationalExpr.
    def visitRelationalExpr(self, ctx:MatlabParser.RelationalExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#UnaryExpr.
    def visitUnaryExpr(self, ctx:MatlabParser.UnaryExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#PowerExpr.
    def visitPowerExpr(self, ctx:MatlabParser.PowerExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#MultiplicativeExpr.
    def visitMultiplicativeExpr(self, ctx:MatlabParser.MultiplicativeExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#ElemAndExpr.
    def visitElemAndExpr(self, ctx:MatlabParser.ElemAndExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#ColonExpr.
    def visitColonExpr(self, ctx:MatlabParser.ColonExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#DynamicFieldAccessExpr.
    def visitDynamicFieldAccessExpr(self, ctx:MatlabParser.DynamicFieldAccessExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#AdditiveExpr.
    def visitAdditiveExpr(self, ctx:MatlabParser.AdditiveExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#ShortAndExpr.
    def visitShortAndExpr(self, ctx:MatlabParser.ShortAndExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#ElemOrExpr.
    def visitElemOrExpr(self, ctx:MatlabParser.ElemOrExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#CallOrIndexExpr.
    def visitCallOrIndexExpr(self, ctx:MatlabParser.CallOrIndexExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#AnonymousFuncExpr.
    def visitAnonymousFuncExpr(self, ctx:MatlabParser.AnonymousFuncExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#FieldAccessExpr.
    def visitFieldAccessExpr(self, ctx:MatlabParser.FieldAccessExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#TransposeExpr.
    def visitTransposeExpr(self, ctx:MatlabParser.TransposeExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#argList.
    def visitArgList(self, ctx:MatlabParser.ArgListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#arg.
    def visitArg(self, ctx:MatlabParser.ArgContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#primaryExpr.
    def visitPrimaryExpr(self, ctx:MatlabParser.PrimaryExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#funcHandle.
    def visitFuncHandle(self, ctx:MatlabParser.FuncHandleContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#metaclassQuery.
    def visitMetaclassQuery(self, ctx:MatlabParser.MetaclassQueryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#matrixLiteral.
    def visitMatrixLiteral(self, ctx:MatlabParser.MatrixLiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#cellLiteral.
    def visitCellLiteral(self, ctx:MatlabParser.CellLiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#arrayBody.
    def visitArrayBody(self, ctx:MatlabParser.ArrayBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#arrayRowSep.
    def visitArrayRowSep(self, ctx:MatlabParser.ArrayRowSepContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#arrayRow.
    def visitArrayRow(self, ctx:MatlabParser.ArrayRowContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#arrayElement.
    def visitArrayElement(self, ctx:MatlabParser.ArrayElementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#qualifiedName.
    def visitQualifiedName(self, ctx:MatlabParser.QualifiedNameContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#ident.
    def visitIdent(self, ctx:MatlabParser.IdentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatlabParser#sep.
    def visitSep(self, ctx:MatlabParser.SepContext):
        return self.visitChildren(ctx)



del MatlabParser