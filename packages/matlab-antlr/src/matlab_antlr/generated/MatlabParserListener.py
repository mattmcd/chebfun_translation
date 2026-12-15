# Generated from /Users/mattmcd/Work/Projects/chebfun-translation/packages/matlab-antlr/grammar/MatlabParser.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MatlabParser import MatlabParser
else:
    from MatlabParser import MatlabParser

# This class defines a complete listener for a parse tree produced by MatlabParser.
class MatlabParserListener(ParseTreeListener):

    # Enter a parse tree produced by MatlabParser#sourceFile.
    def enterSourceFile(self, ctx:MatlabParser.SourceFileContext):
        pass

    # Exit a parse tree produced by MatlabParser#sourceFile.
    def exitSourceFile(self, ctx:MatlabParser.SourceFileContext):
        pass


    # Enter a parse tree produced by MatlabParser#classDefFile.
    def enterClassDefFile(self, ctx:MatlabParser.ClassDefFileContext):
        pass

    # Exit a parse tree produced by MatlabParser#classDefFile.
    def exitClassDefFile(self, ctx:MatlabParser.ClassDefFileContext):
        pass


    # Enter a parse tree produced by MatlabParser#scriptOrFunctionFile.
    def enterScriptOrFunctionFile(self, ctx:MatlabParser.ScriptOrFunctionFileContext):
        pass

    # Exit a parse tree produced by MatlabParser#scriptOrFunctionFile.
    def exitScriptOrFunctionFile(self, ctx:MatlabParser.ScriptOrFunctionFileContext):
        pass


    # Enter a parse tree produced by MatlabParser#classDef.
    def enterClassDef(self, ctx:MatlabParser.ClassDefContext):
        pass

    # Exit a parse tree produced by MatlabParser#classDef.
    def exitClassDef(self, ctx:MatlabParser.ClassDefContext):
        pass


    # Enter a parse tree produced by MatlabParser#className.
    def enterClassName(self, ctx:MatlabParser.ClassNameContext):
        pass

    # Exit a parse tree produced by MatlabParser#className.
    def exitClassName(self, ctx:MatlabParser.ClassNameContext):
        pass


    # Enter a parse tree produced by MatlabParser#superclassList.
    def enterSuperclassList(self, ctx:MatlabParser.SuperclassListContext):
        pass

    # Exit a parse tree produced by MatlabParser#superclassList.
    def exitSuperclassList(self, ctx:MatlabParser.SuperclassListContext):
        pass


    # Enter a parse tree produced by MatlabParser#attrList.
    def enterAttrList(self, ctx:MatlabParser.AttrListContext):
        pass

    # Exit a parse tree produced by MatlabParser#attrList.
    def exitAttrList(self, ctx:MatlabParser.AttrListContext):
        pass


    # Enter a parse tree produced by MatlabParser#attr.
    def enterAttr(self, ctx:MatlabParser.AttrContext):
        pass

    # Exit a parse tree produced by MatlabParser#attr.
    def exitAttr(self, ctx:MatlabParser.AttrContext):
        pass


    # Enter a parse tree produced by MatlabParser#classMemberBlock.
    def enterClassMemberBlock(self, ctx:MatlabParser.ClassMemberBlockContext):
        pass

    # Exit a parse tree produced by MatlabParser#classMemberBlock.
    def exitClassMemberBlock(self, ctx:MatlabParser.ClassMemberBlockContext):
        pass


    # Enter a parse tree produced by MatlabParser#propertiesBlock.
    def enterPropertiesBlock(self, ctx:MatlabParser.PropertiesBlockContext):
        pass

    # Exit a parse tree produced by MatlabParser#propertiesBlock.
    def exitPropertiesBlock(self, ctx:MatlabParser.PropertiesBlockContext):
        pass


    # Enter a parse tree produced by MatlabParser#propertyDecl.
    def enterPropertyDecl(self, ctx:MatlabParser.PropertyDeclContext):
        pass

    # Exit a parse tree produced by MatlabParser#propertyDecl.
    def exitPropertyDecl(self, ctx:MatlabParser.PropertyDeclContext):
        pass


    # Enter a parse tree produced by MatlabParser#propertyDimensions.
    def enterPropertyDimensions(self, ctx:MatlabParser.PropertyDimensionsContext):
        pass

    # Exit a parse tree produced by MatlabParser#propertyDimensions.
    def exitPropertyDimensions(self, ctx:MatlabParser.PropertyDimensionsContext):
        pass


    # Enter a parse tree produced by MatlabParser#dimSpec.
    def enterDimSpec(self, ctx:MatlabParser.DimSpecContext):
        pass

    # Exit a parse tree produced by MatlabParser#dimSpec.
    def exitDimSpec(self, ctx:MatlabParser.DimSpecContext):
        pass


    # Enter a parse tree produced by MatlabParser#propertyValidators.
    def enterPropertyValidators(self, ctx:MatlabParser.PropertyValidatorsContext):
        pass

    # Exit a parse tree produced by MatlabParser#propertyValidators.
    def exitPropertyValidators(self, ctx:MatlabParser.PropertyValidatorsContext):
        pass


    # Enter a parse tree produced by MatlabParser#methodsBlock.
    def enterMethodsBlock(self, ctx:MatlabParser.MethodsBlockContext):
        pass

    # Exit a parse tree produced by MatlabParser#methodsBlock.
    def exitMethodsBlock(self, ctx:MatlabParser.MethodsBlockContext):
        pass


    # Enter a parse tree produced by MatlabParser#methodItem.
    def enterMethodItem(self, ctx:MatlabParser.MethodItemContext):
        pass

    # Exit a parse tree produced by MatlabParser#methodItem.
    def exitMethodItem(self, ctx:MatlabParser.MethodItemContext):
        pass


    # Enter a parse tree produced by MatlabParser#methodSignatureDecl.
    def enterMethodSignatureDecl(self, ctx:MatlabParser.MethodSignatureDeclContext):
        pass

    # Exit a parse tree produced by MatlabParser#methodSignatureDecl.
    def exitMethodSignatureDecl(self, ctx:MatlabParser.MethodSignatureDeclContext):
        pass


    # Enter a parse tree produced by MatlabParser#eventsBlock.
    def enterEventsBlock(self, ctx:MatlabParser.EventsBlockContext):
        pass

    # Exit a parse tree produced by MatlabParser#eventsBlock.
    def exitEventsBlock(self, ctx:MatlabParser.EventsBlockContext):
        pass


    # Enter a parse tree produced by MatlabParser#enumerationBlock.
    def enterEnumerationBlock(self, ctx:MatlabParser.EnumerationBlockContext):
        pass

    # Exit a parse tree produced by MatlabParser#enumerationBlock.
    def exitEnumerationBlock(self, ctx:MatlabParser.EnumerationBlockContext):
        pass


    # Enter a parse tree produced by MatlabParser#enumMember.
    def enterEnumMember(self, ctx:MatlabParser.EnumMemberContext):
        pass

    # Exit a parse tree produced by MatlabParser#enumMember.
    def exitEnumMember(self, ctx:MatlabParser.EnumMemberContext):
        pass


    # Enter a parse tree produced by MatlabParser#functionDef.
    def enterFunctionDef(self, ctx:MatlabParser.FunctionDefContext):
        pass

    # Exit a parse tree produced by MatlabParser#functionDef.
    def exitFunctionDef(self, ctx:MatlabParser.FunctionDefContext):
        pass


    # Enter a parse tree produced by MatlabParser#funcSignature.
    def enterFuncSignature(self, ctx:MatlabParser.FuncSignatureContext):
        pass

    # Exit a parse tree produced by MatlabParser#funcSignature.
    def exitFuncSignature(self, ctx:MatlabParser.FuncSignatureContext):
        pass


    # Enter a parse tree produced by MatlabParser#funcOutput.
    def enterFuncOutput(self, ctx:MatlabParser.FuncOutputContext):
        pass

    # Exit a parse tree produced by MatlabParser#funcOutput.
    def exitFuncOutput(self, ctx:MatlabParser.FuncOutputContext):
        pass


    # Enter a parse tree produced by MatlabParser#funcOutputItem.
    def enterFuncOutputItem(self, ctx:MatlabParser.FuncOutputItemContext):
        pass

    # Exit a parse tree produced by MatlabParser#funcOutputItem.
    def exitFuncOutputItem(self, ctx:MatlabParser.FuncOutputItemContext):
        pass


    # Enter a parse tree produced by MatlabParser#funcName.
    def enterFuncName(self, ctx:MatlabParser.FuncNameContext):
        pass

    # Exit a parse tree produced by MatlabParser#funcName.
    def exitFuncName(self, ctx:MatlabParser.FuncNameContext):
        pass


    # Enter a parse tree produced by MatlabParser#funcParams.
    def enterFuncParams(self, ctx:MatlabParser.FuncParamsContext):
        pass

    # Exit a parse tree produced by MatlabParser#funcParams.
    def exitFuncParams(self, ctx:MatlabParser.FuncParamsContext):
        pass


    # Enter a parse tree produced by MatlabParser#funcParam.
    def enterFuncParam(self, ctx:MatlabParser.FuncParamContext):
        pass

    # Exit a parse tree produced by MatlabParser#funcParam.
    def exitFuncParam(self, ctx:MatlabParser.FuncParamContext):
        pass


    # Enter a parse tree produced by MatlabParser#argumentsBlock.
    def enterArgumentsBlock(self, ctx:MatlabParser.ArgumentsBlockContext):
        pass

    # Exit a parse tree produced by MatlabParser#argumentsBlock.
    def exitArgumentsBlock(self, ctx:MatlabParser.ArgumentsBlockContext):
        pass


    # Enter a parse tree produced by MatlabParser#argumentDecl.
    def enterArgumentDecl(self, ctx:MatlabParser.ArgumentDeclContext):
        pass

    # Exit a parse tree produced by MatlabParser#argumentDecl.
    def exitArgumentDecl(self, ctx:MatlabParser.ArgumentDeclContext):
        pass


    # Enter a parse tree produced by MatlabParser#stmtList.
    def enterStmtList(self, ctx:MatlabParser.StmtListContext):
        pass

    # Exit a parse tree produced by MatlabParser#stmtList.
    def exitStmtList(self, ctx:MatlabParser.StmtListContext):
        pass


    # Enter a parse tree produced by MatlabParser#statement.
    def enterStatement(self, ctx:MatlabParser.StatementContext):
        pass

    # Exit a parse tree produced by MatlabParser#statement.
    def exitStatement(self, ctx:MatlabParser.StatementContext):
        pass


    # Enter a parse tree produced by MatlabParser#ifStmt.
    def enterIfStmt(self, ctx:MatlabParser.IfStmtContext):
        pass

    # Exit a parse tree produced by MatlabParser#ifStmt.
    def exitIfStmt(self, ctx:MatlabParser.IfStmtContext):
        pass


    # Enter a parse tree produced by MatlabParser#elseifClause.
    def enterElseifClause(self, ctx:MatlabParser.ElseifClauseContext):
        pass

    # Exit a parse tree produced by MatlabParser#elseifClause.
    def exitElseifClause(self, ctx:MatlabParser.ElseifClauseContext):
        pass


    # Enter a parse tree produced by MatlabParser#elseClause.
    def enterElseClause(self, ctx:MatlabParser.ElseClauseContext):
        pass

    # Exit a parse tree produced by MatlabParser#elseClause.
    def exitElseClause(self, ctx:MatlabParser.ElseClauseContext):
        pass


    # Enter a parse tree produced by MatlabParser#switchStmt.
    def enterSwitchStmt(self, ctx:MatlabParser.SwitchStmtContext):
        pass

    # Exit a parse tree produced by MatlabParser#switchStmt.
    def exitSwitchStmt(self, ctx:MatlabParser.SwitchStmtContext):
        pass


    # Enter a parse tree produced by MatlabParser#caseClause.
    def enterCaseClause(self, ctx:MatlabParser.CaseClauseContext):
        pass

    # Exit a parse tree produced by MatlabParser#caseClause.
    def exitCaseClause(self, ctx:MatlabParser.CaseClauseContext):
        pass


    # Enter a parse tree produced by MatlabParser#otherwiseClause.
    def enterOtherwiseClause(self, ctx:MatlabParser.OtherwiseClauseContext):
        pass

    # Exit a parse tree produced by MatlabParser#otherwiseClause.
    def exitOtherwiseClause(self, ctx:MatlabParser.OtherwiseClauseContext):
        pass


    # Enter a parse tree produced by MatlabParser#forStmt.
    def enterForStmt(self, ctx:MatlabParser.ForStmtContext):
        pass

    # Exit a parse tree produced by MatlabParser#forStmt.
    def exitForStmt(self, ctx:MatlabParser.ForStmtContext):
        pass


    # Enter a parse tree produced by MatlabParser#forHeader.
    def enterForHeader(self, ctx:MatlabParser.ForHeaderContext):
        pass

    # Exit a parse tree produced by MatlabParser#forHeader.
    def exitForHeader(self, ctx:MatlabParser.ForHeaderContext):
        pass


    # Enter a parse tree produced by MatlabParser#parforStmt.
    def enterParforStmt(self, ctx:MatlabParser.ParforStmtContext):
        pass

    # Exit a parse tree produced by MatlabParser#parforStmt.
    def exitParforStmt(self, ctx:MatlabParser.ParforStmtContext):
        pass


    # Enter a parse tree produced by MatlabParser#parforHeader.
    def enterParforHeader(self, ctx:MatlabParser.ParforHeaderContext):
        pass

    # Exit a parse tree produced by MatlabParser#parforHeader.
    def exitParforHeader(self, ctx:MatlabParser.ParforHeaderContext):
        pass


    # Enter a parse tree produced by MatlabParser#whileStmt.
    def enterWhileStmt(self, ctx:MatlabParser.WhileStmtContext):
        pass

    # Exit a parse tree produced by MatlabParser#whileStmt.
    def exitWhileStmt(self, ctx:MatlabParser.WhileStmtContext):
        pass


    # Enter a parse tree produced by MatlabParser#tryStmt.
    def enterTryStmt(self, ctx:MatlabParser.TryStmtContext):
        pass

    # Exit a parse tree produced by MatlabParser#tryStmt.
    def exitTryStmt(self, ctx:MatlabParser.TryStmtContext):
        pass


    # Enter a parse tree produced by MatlabParser#catchClause.
    def enterCatchClause(self, ctx:MatlabParser.CatchClauseContext):
        pass

    # Exit a parse tree produced by MatlabParser#catchClause.
    def exitCatchClause(self, ctx:MatlabParser.CatchClauseContext):
        pass


    # Enter a parse tree produced by MatlabParser#spmdStmt.
    def enterSpmdStmt(self, ctx:MatlabParser.SpmdStmtContext):
        pass

    # Exit a parse tree produced by MatlabParser#spmdStmt.
    def exitSpmdStmt(self, ctx:MatlabParser.SpmdStmtContext):
        pass


    # Enter a parse tree produced by MatlabParser#globalStmt.
    def enterGlobalStmt(self, ctx:MatlabParser.GlobalStmtContext):
        pass

    # Exit a parse tree produced by MatlabParser#globalStmt.
    def exitGlobalStmt(self, ctx:MatlabParser.GlobalStmtContext):
        pass


    # Enter a parse tree produced by MatlabParser#persistentStmt.
    def enterPersistentStmt(self, ctx:MatlabParser.PersistentStmtContext):
        pass

    # Exit a parse tree produced by MatlabParser#persistentStmt.
    def exitPersistentStmt(self, ctx:MatlabParser.PersistentStmtContext):
        pass


    # Enter a parse tree produced by MatlabParser#jumpStmt.
    def enterJumpStmt(self, ctx:MatlabParser.JumpStmtContext):
        pass

    # Exit a parse tree produced by MatlabParser#jumpStmt.
    def exitJumpStmt(self, ctx:MatlabParser.JumpStmtContext):
        pass


    # Enter a parse tree produced by MatlabParser#commandStmt.
    def enterCommandStmt(self, ctx:MatlabParser.CommandStmtContext):
        pass

    # Exit a parse tree produced by MatlabParser#commandStmt.
    def exitCommandStmt(self, ctx:MatlabParser.CommandStmtContext):
        pass


    # Enter a parse tree produced by MatlabParser#exprOrAssignStmt.
    def enterExprOrAssignStmt(self, ctx:MatlabParser.ExprOrAssignStmtContext):
        pass

    # Exit a parse tree produced by MatlabParser#exprOrAssignStmt.
    def exitExprOrAssignStmt(self, ctx:MatlabParser.ExprOrAssignStmtContext):
        pass


    # Enter a parse tree produced by MatlabParser#SuperclassAccessExpr.
    def enterSuperclassAccessExpr(self, ctx:MatlabParser.SuperclassAccessExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#SuperclassAccessExpr.
    def exitSuperclassAccessExpr(self, ctx:MatlabParser.SuperclassAccessExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#ShortOrExpr.
    def enterShortOrExpr(self, ctx:MatlabParser.ShortOrExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#ShortOrExpr.
    def exitShortOrExpr(self, ctx:MatlabParser.ShortOrExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#PrimaryExpression.
    def enterPrimaryExpression(self, ctx:MatlabParser.PrimaryExpressionContext):
        pass

    # Exit a parse tree produced by MatlabParser#PrimaryExpression.
    def exitPrimaryExpression(self, ctx:MatlabParser.PrimaryExpressionContext):
        pass


    # Enter a parse tree produced by MatlabParser#CellIndexExpr.
    def enterCellIndexExpr(self, ctx:MatlabParser.CellIndexExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#CellIndexExpr.
    def exitCellIndexExpr(self, ctx:MatlabParser.CellIndexExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#RelationalExpr.
    def enterRelationalExpr(self, ctx:MatlabParser.RelationalExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#RelationalExpr.
    def exitRelationalExpr(self, ctx:MatlabParser.RelationalExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#UnaryExpr.
    def enterUnaryExpr(self, ctx:MatlabParser.UnaryExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#UnaryExpr.
    def exitUnaryExpr(self, ctx:MatlabParser.UnaryExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#PowerExpr.
    def enterPowerExpr(self, ctx:MatlabParser.PowerExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#PowerExpr.
    def exitPowerExpr(self, ctx:MatlabParser.PowerExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#MultiplicativeExpr.
    def enterMultiplicativeExpr(self, ctx:MatlabParser.MultiplicativeExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#MultiplicativeExpr.
    def exitMultiplicativeExpr(self, ctx:MatlabParser.MultiplicativeExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#ElemAndExpr.
    def enterElemAndExpr(self, ctx:MatlabParser.ElemAndExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#ElemAndExpr.
    def exitElemAndExpr(self, ctx:MatlabParser.ElemAndExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#ColonExpr.
    def enterColonExpr(self, ctx:MatlabParser.ColonExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#ColonExpr.
    def exitColonExpr(self, ctx:MatlabParser.ColonExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#DynamicFieldAccessExpr.
    def enterDynamicFieldAccessExpr(self, ctx:MatlabParser.DynamicFieldAccessExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#DynamicFieldAccessExpr.
    def exitDynamicFieldAccessExpr(self, ctx:MatlabParser.DynamicFieldAccessExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#AdditiveExpr.
    def enterAdditiveExpr(self, ctx:MatlabParser.AdditiveExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#AdditiveExpr.
    def exitAdditiveExpr(self, ctx:MatlabParser.AdditiveExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#ShortAndExpr.
    def enterShortAndExpr(self, ctx:MatlabParser.ShortAndExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#ShortAndExpr.
    def exitShortAndExpr(self, ctx:MatlabParser.ShortAndExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#ElemOrExpr.
    def enterElemOrExpr(self, ctx:MatlabParser.ElemOrExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#ElemOrExpr.
    def exitElemOrExpr(self, ctx:MatlabParser.ElemOrExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#CallOrIndexExpr.
    def enterCallOrIndexExpr(self, ctx:MatlabParser.CallOrIndexExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#CallOrIndexExpr.
    def exitCallOrIndexExpr(self, ctx:MatlabParser.CallOrIndexExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#AnonymousFuncExpr.
    def enterAnonymousFuncExpr(self, ctx:MatlabParser.AnonymousFuncExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#AnonymousFuncExpr.
    def exitAnonymousFuncExpr(self, ctx:MatlabParser.AnonymousFuncExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#FieldAccessExpr.
    def enterFieldAccessExpr(self, ctx:MatlabParser.FieldAccessExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#FieldAccessExpr.
    def exitFieldAccessExpr(self, ctx:MatlabParser.FieldAccessExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#TransposeExpr.
    def enterTransposeExpr(self, ctx:MatlabParser.TransposeExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#TransposeExpr.
    def exitTransposeExpr(self, ctx:MatlabParser.TransposeExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#argList.
    def enterArgList(self, ctx:MatlabParser.ArgListContext):
        pass

    # Exit a parse tree produced by MatlabParser#argList.
    def exitArgList(self, ctx:MatlabParser.ArgListContext):
        pass


    # Enter a parse tree produced by MatlabParser#arg.
    def enterArg(self, ctx:MatlabParser.ArgContext):
        pass

    # Exit a parse tree produced by MatlabParser#arg.
    def exitArg(self, ctx:MatlabParser.ArgContext):
        pass


    # Enter a parse tree produced by MatlabParser#primaryExpr.
    def enterPrimaryExpr(self, ctx:MatlabParser.PrimaryExprContext):
        pass

    # Exit a parse tree produced by MatlabParser#primaryExpr.
    def exitPrimaryExpr(self, ctx:MatlabParser.PrimaryExprContext):
        pass


    # Enter a parse tree produced by MatlabParser#funcHandle.
    def enterFuncHandle(self, ctx:MatlabParser.FuncHandleContext):
        pass

    # Exit a parse tree produced by MatlabParser#funcHandle.
    def exitFuncHandle(self, ctx:MatlabParser.FuncHandleContext):
        pass


    # Enter a parse tree produced by MatlabParser#metaclassQuery.
    def enterMetaclassQuery(self, ctx:MatlabParser.MetaclassQueryContext):
        pass

    # Exit a parse tree produced by MatlabParser#metaclassQuery.
    def exitMetaclassQuery(self, ctx:MatlabParser.MetaclassQueryContext):
        pass


    # Enter a parse tree produced by MatlabParser#matrixLiteral.
    def enterMatrixLiteral(self, ctx:MatlabParser.MatrixLiteralContext):
        pass

    # Exit a parse tree produced by MatlabParser#matrixLiteral.
    def exitMatrixLiteral(self, ctx:MatlabParser.MatrixLiteralContext):
        pass


    # Enter a parse tree produced by MatlabParser#cellLiteral.
    def enterCellLiteral(self, ctx:MatlabParser.CellLiteralContext):
        pass

    # Exit a parse tree produced by MatlabParser#cellLiteral.
    def exitCellLiteral(self, ctx:MatlabParser.CellLiteralContext):
        pass


    # Enter a parse tree produced by MatlabParser#arrayBody.
    def enterArrayBody(self, ctx:MatlabParser.ArrayBodyContext):
        pass

    # Exit a parse tree produced by MatlabParser#arrayBody.
    def exitArrayBody(self, ctx:MatlabParser.ArrayBodyContext):
        pass


    # Enter a parse tree produced by MatlabParser#arrayRowSep.
    def enterArrayRowSep(self, ctx:MatlabParser.ArrayRowSepContext):
        pass

    # Exit a parse tree produced by MatlabParser#arrayRowSep.
    def exitArrayRowSep(self, ctx:MatlabParser.ArrayRowSepContext):
        pass


    # Enter a parse tree produced by MatlabParser#arrayRow.
    def enterArrayRow(self, ctx:MatlabParser.ArrayRowContext):
        pass

    # Exit a parse tree produced by MatlabParser#arrayRow.
    def exitArrayRow(self, ctx:MatlabParser.ArrayRowContext):
        pass


    # Enter a parse tree produced by MatlabParser#arrayElement.
    def enterArrayElement(self, ctx:MatlabParser.ArrayElementContext):
        pass

    # Exit a parse tree produced by MatlabParser#arrayElement.
    def exitArrayElement(self, ctx:MatlabParser.ArrayElementContext):
        pass


    # Enter a parse tree produced by MatlabParser#qualifiedName.
    def enterQualifiedName(self, ctx:MatlabParser.QualifiedNameContext):
        pass

    # Exit a parse tree produced by MatlabParser#qualifiedName.
    def exitQualifiedName(self, ctx:MatlabParser.QualifiedNameContext):
        pass


    # Enter a parse tree produced by MatlabParser#ident.
    def enterIdent(self, ctx:MatlabParser.IdentContext):
        pass

    # Exit a parse tree produced by MatlabParser#ident.
    def exitIdent(self, ctx:MatlabParser.IdentContext):
        pass


    # Enter a parse tree produced by MatlabParser#sep.
    def enterSep(self, ctx:MatlabParser.SepContext):
        pass

    # Exit a parse tree produced by MatlabParser#sep.
    def exitSep(self, ctx:MatlabParser.SepContext):
        pass



del MatlabParser