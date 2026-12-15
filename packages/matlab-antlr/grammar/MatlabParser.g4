/*
 * Complete, fast SLL-friendly ANTLR4 Parser for modern MATLAB syntax.
 *
 * Uses ANTLR4 native direct left-recursion for expressions and unambiguous
 * statement separation for high-throughput parsing across large codebases.
 */

parser grammar MatlabParser;

options {
    tokenVocab = MatlabLexer;
}

// =========================================================================
// Top-Level File Entry Point
// =========================================================================

sourceFile
    : sep* (classDefFile | scriptOrFunctionFile)? EOF
    ;

classDefFile
    : classDef (sep | functionDef)*
    ;

scriptOrFunctionFile
    : (sep | functionDef | statement)+
    ;

// =========================================================================
// Class Definitions
// =========================================================================

classDef
    : CLASSDEF attrList? className (LT superclassList)?
      (sep | classMemberBlock)*
      END
    ;

className
    : ident
    ;

superclassList
    : qualifiedName (AND qualifiedName)*
    ;

attrList
    : LPAREN attr (COMMA attr)* RPAREN
    ;

attr
    : TILDE? qualifiedName (ASSIGN expr)?
    ;

classMemberBlock
    : propertiesBlock
    | methodsBlock
    | eventsBlock
    | enumerationBlock
    ;

propertiesBlock
    : PROPERTIES attrList?
      (sep | propertyDecl)*
      END
    ;

propertyDecl
    : ident propertyDimensions? qualifiedName? propertyValidators? (ASSIGN expr)?
    ;

propertyDimensions
    : LPAREN dimSpec (COMMA dimSpec)* RPAREN
    ;

dimSpec
    : COLON
    | expr
    ;

propertyValidators
    : LBRACE expr (COMMA expr)* RBRACE
    ;

methodsBlock
    : METHODS attrList?
      (sep | methodItem)*
      END
    ;

methodItem
    : functionDef
    | methodSignatureDecl
    ;

methodSignatureDecl
    : FUNCTION? funcSignature
    ;

eventsBlock
    : EVENTS attrList?
      (sep | ident)*
      END
    ;

enumerationBlock
    : ENUMERATION attrList?
      (sep | enumMember)*
      END
    ;

enumMember
    : ident (LPAREN argList? RPAREN)?
    ;

// =========================================================================
// Function Definitions & Arguments Blocks
// =========================================================================

functionDef
    : FUNCTION funcSignature
      (sep | argumentsBlock | functionDef | statement)*
      END?
    ;

funcSignature
    : (funcOutput ASSIGN)? funcName funcParams?
    | (funcOutput ASSIGN)? END funcParams
    ;

funcOutput
    : ident
    | TILDE
    | LBRACK (funcOutputItem (COMMA? funcOutputItem)*)? RBRACK
    ;

funcOutputItem
    : ident
    | TILDE
    ;

funcName
    : ident (DOT ident)*
    ;

funcParams
    : LPAREN (funcParam (COMMA funcParam)*)? RPAREN
    ;

funcParam
    : ident
    | TILDE
    ;

argumentsBlock
    : ARGUMENTS attrList?
      (sep | argumentDecl)*
      END
    ;

argumentDecl
    : qualifiedName propertyDimensions? qualifiedName? propertyValidators? (ASSIGN expr)?
    ;

// =========================================================================
// Statements (unambiguous: no statement begins or ends with `sep`)
// =========================================================================

stmtList
    : (sep | statement)*
    ;

statement
    : ifStmt
    | switchStmt
    | forStmt
    | parforStmt
    | whileStmt
    | tryStmt
    | spmdStmt
    | globalStmt
    | persistentStmt
    | jumpStmt
    | commandStmt
    | exprOrAssignStmt
    ;

ifStmt
    : IF expr stmtList
      elseifClause*
      elseClause?
      END
    ;

elseifClause
    : ELSEIF expr stmtList
    ;

elseClause
    : ELSE stmtList
    ;

switchStmt
    : SWITCH expr
      sep*
      caseClause*
      otherwiseClause?
      END
    ;

caseClause
    : CASE expr stmtList
    ;

otherwiseClause
    : OTHERWISE stmtList
    ;

forStmt
    : FOR forHeader stmtList END
    ;

forHeader
    : ident ASSIGN expr
    | LPAREN ident ASSIGN expr RPAREN
    ;

parforStmt
    : PARFOR parforHeader stmtList END
    ;

parforHeader
    : ident ASSIGN expr
    | LPAREN ident ASSIGN expr (COMMA expr)? RPAREN
    ;

whileStmt
    : WHILE expr stmtList END
    ;

tryStmt
    : TRY stmtList
      catchClause?
      END
    ;

catchClause
    : CATCH (ident sep)? stmtList
    ;

spmdStmt
    : SPMD (LPAREN argList? RPAREN)? stmtList END
    ;

globalStmt
    : GLOBAL ident+
    ;

persistentStmt
    : PERSISTENT ident+
    ;

jumpStmt
    : BREAK
    | CONTINUE
    | RETURN
    ;

commandStmt
    : ident COMMAND_ARG+
    ;

exprOrAssignStmt
    : TILDE ASSIGN expr
    | expr (ASSIGN expr)?
    ;

// =========================================================================
// Expressions (Direct Left-Recursive for fast ANTLR4 SLL prediction)
// =========================================================================

expr
    : primaryExpr                                                              # PrimaryExpression
    | expr LPAREN argList? RPAREN                                              # CallOrIndexExpr
    | expr LBRACE argList? RBRACE                                              # CellIndexExpr
    | expr DOT ident                                                           # FieldAccessExpr
    | expr DOT LPAREN expr RPAREN                                              # DynamicFieldAccessExpr
    | expr AT qualifiedName                                                    # SuperclassAccessExpr
    | expr (TRANSPOSE | NCTRANSPOSE)                                           # TransposeExpr
    | <assoc=right> expr (CARET | DOT_CARET) expr                              # PowerExpr
    | (PLUS | MINUS | TILDE | MAT_UNARY_PLUS | MAT_UNARY_MINUS) expr           # UnaryExpr
    | expr (STAR | SLASH | BSLASH | DOT_STAR | DOT_SLASH | DOT_BSLASH) expr    # MultiplicativeExpr
    | expr (PLUS | MINUS) expr                                                 # AdditiveExpr
    | expr COLON expr (COLON expr)?                                            # ColonExpr
    | expr (EQ | NE | LT | LE | GT | GE) expr                                  # RelationalExpr
    | expr AND expr                                                            # ElemAndExpr
    | expr OR expr                                                             # ElemOrExpr
    | expr SHORT_AND expr                                                      # ShortAndExpr
    | expr SHORT_OR expr                                                       # ShortOrExpr
    | (AT | MAT_AT) funcParams expr                                            # AnonymousFuncExpr
    ;

argList
    : arg (COMMA arg)*
    ;

arg
    : COLON
    | TILDE
    | expr
    ;

primaryExpr
    : NUMBER
    | CHAR_VECTOR
    | STRING_LITERAL
    | END_INDEX
    | ident
    | funcHandle
    | metaclassQuery
    | matrixLiteral
    | cellLiteral
    | (LPAREN | MAT_LPAREN) expr RPAREN
    ;

funcHandle
    : (AT | MAT_AT) qualifiedName
    ;

metaclassQuery
    : QUESTION qualifiedName
    ;

// =========================================================================
// Matrix [...] and Cell {...} Literals
// =========================================================================

matrixLiteral
    : LBRACK arrayBody? RBRACK
    ;

cellLiteral
    : (LBRACE | MAT_LBRACE) arrayBody? RBRACE
    ;

arrayBody
    : arrayRowSep* arrayRow (arrayRowSep+ arrayRow)* arrayRowSep*
    | arrayRowSep+
    ;

arrayRowSep
    : SEMI
    | NEWLINE
    ;

arrayRow
    : arrayElement (COMMA arrayElement | {self._input.LA(1) not in (self.PLUS, self.MINUS)}? arrayElement)* COMMA?
    ;

arrayElement
    : TILDE
    | expr
    ;

// =========================================================================
// Identifiers & Separators
// =========================================================================

qualifiedName
    : ident (DOT ident)*
    ;

ident
    : ID
    | PROPERTIES
    | METHODS
    | EVENTS
    | ENUMERATION
    | ARGUMENTS
    ;

sep
    : COMMA
    | SEMI
    | NEWLINE
    ;
