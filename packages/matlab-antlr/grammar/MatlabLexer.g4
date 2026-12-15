/*
 * Complete ANTLR4 Lexer for modern MATLAB syntax (targeting Python3).
 *
 * Inspired by antlr/grammars-v4/matlab and extended with:
 * - Transpose (') vs. char-vector ('...') disambiguation
 * - Double-quoted string literals ("...") with "" escapes
 * - Bracket-aware matrix/cell separator disambiguation ([a -b] vs [a - b], [a (b)] vs [a(b)])
 * - Statement-start command syntax (hold on, axis equal, warning off MATLAB:id, etc.)
 * - Nested block comments (%{ ... %}) and line continuations (...)
 * - Modern OOP/package/handle/metaclass/validation tokens
 */

lexer grammar MatlabLexer;

options {
    superClass = MatlabLexerBase;
}

// =========================================================================
// Whitespace, Line Continuations, Comments
// =========================================================================

BLOCK_COMMENT
    : '%{' [ \t]* '\r'? '\n'
      ( BLOCK_COMMENT | ~[\r\n]* '\r'? '\n' )*?
      [ \t]* '%}' [ \t]*
      {self._mark_ws()}
      -> channel(HIDDEN)
    ;

LINE_CONTINUATION
    : '...' ~[\r\n]* ('\r'? '\n' | EOF)
      {self._mark_ws()}
      -> channel(HIDDEN)
    ;

COMMENT
    : '%' ~[\r\n]*
      {self._mark_ws()}
      -> channel(HIDDEN)
    ;

WS
    : [ \t\f]+
      {self._mark_ws()}
      -> channel(HIDDEN)
    ;

NEWLINE
    : '\r'? '\n'
    ;

// =========================================================================
// Hard MATLAB Keywords (iskeyword)
// =========================================================================

BREAK      : 'break' ;
CASE       : 'case' ;
CATCH      : 'catch' ;
CLASSDEF   : 'classdef' ;
CONTINUE   : 'continue' ;
ELSE       : 'else' ;
ELSEIF     : 'elseif' ;
END_INDEX  : {self._in_index()}? 'end' ;
END        : 'end' ;
FOR        : 'for' ;
FUNCTION   : 'function' ;
GLOBAL     : 'global' ;
IF         : 'if' ;
OTHERWISE  : 'otherwise' ;
PARFOR     : 'parfor' ;
PERSISTENT : 'persistent' ;
RETURN     : 'return' ;
SPMD       : 'spmd' ;
SWITCH     : 'switch' ;
TRY        : 'try' ;
WHILE      : 'while' ;

// Contextual classdef / function-validation keywords (also allowed as identifiers in parser)
PROPERTIES  : 'properties' ;
METHODS     : 'methods' ;
EVENTS      : 'events' ;
ENUMERATION : 'enumeration' ;
ARGUMENTS   : 'arguments' ;

// =========================================================================
// Operators and Delimiters
// =========================================================================

// Multi-character operators first (longest match)
NCTRANSPOSE : '.\'' ;
DOT_STAR    : '.*' ;
DOT_SLASH   : './' ;
DOT_BSLASH  : '.\\' ;
DOT_CARET   : '.^' ;

EQ          : '==' ;
NE          : '~=' ;
LE          : '<=' ;
GE          : '>=' ;
SHORT_AND   : '&&' ;
SHORT_OR    : '||' ;

// Transpose vs. char-vector disambiguation
// Predicates placed BEFORE the opening quote so longest-match never hijacks transpose as a char vector.
TRANSPOSE
    : {self._can_transpose()}? '\''
    ;

CHAR_VECTOR
    : {not self._can_transpose()}? '\'' ( '\'\'' | ~['\r\n] )* '\''
    ;

STRING_LITERAL
    : '"' ( '""' | ~["\r\n] )* '"'
    ;

// Matrix-aware space-separated unary / grouping tokens
MAT_UNARY_PLUS  : {self._is_matrix_unary_op()}? '+' ;
MAT_UNARY_MINUS : {self._is_matrix_unary_op()}? '-' ;
MAT_LPAREN      : {self._is_matrix_space_delim()}? '(' ;
MAT_LBRACE      : {self._is_matrix_space_delim()}? '{' ;
MAT_AT          : {self._is_matrix_space_delim()}? '@' ;

// Standard single-character operators & punctuation
PLUS        : '+' ;
MINUS       : '-' ;
STAR        : '*' ;
SLASH       : '/' ;
BSLASH      : '\\' ;
CARET       : '^' ;
LT          : '<' ;
GT          : '>' ;
AND         : '&' ;
OR          : '|' ;
TILDE       : '~' ;
ASSIGN      : '=' ;
COLON       : ':' ;
DOT         : '.' ;
COMMA       : ',' ;
SEMI        : ';' ;
AT          : '@' ;
QUESTION    : '?' ;

LPAREN      : '(' ;
RPAREN      : ')' ;
LBRACK      : '[' ;
RBRACK      : ']' ;
LBRACE      : '{' ;
RBRACE      : '}' ;

// =========================================================================
// Literals & Identifiers
// =========================================================================

NUMBER
    : '0' [xX] [0-9a-fA-F]+ ([uUsS] ('8' | '16' | '32' | '64'))?
    | '0' [bB] [01]+ ([uUsS] ('8' | '16' | '32' | '64'))?
    | [0-9]+ '.' [0-9]+ EXPONENT? IMAG?
    | '.' [0-9]+ EXPONENT? IMAG?
    | [0-9]+ '.' {self._next_not_dot_op()}? EXPONENT? IMAG?
    | [0-9]+ EXPONENT? IMAG?
    ;

fragment EXPONENT : [eEdD] [+-]? [0-9]+ ;
fragment IMAG     : [ijIJ] ;

ID
    : [a-zA-Z] [a-zA-Z0-9_]*
      {if self._looks_like_command_args(): self.pushMode(self.COMMAND_MODE)}
    ;

// =========================================================================
// Command Syntax Mode (e.g., `hold on`, `warning off MATLAB:id`, `import pkg.*`)
// =========================================================================

mode COMMAND_MODE;

CMD_LINE_CONTINUATION
    : '...' ~[\r\n]* ('\r'? '\n' | EOF) -> channel(HIDDEN)
    ;

CMD_COMMENT
    : '%' ~[\r\n]* -> channel(HIDDEN)
    ;

CMD_WS
    : [ \t\f]+ -> channel(HIDDEN)
    ;

CMD_NEWLINE
    : '\r'? '\n' -> type(NEWLINE), popMode
    ;

CMD_SEMI
    : ';' -> type(SEMI), popMode
    ;

CMD_COMMA
    : ',' -> type(COMMA), popMode
    ;

COMMAND_ARG
    : ( '\'' ( '\'\'' | ~['\r\n] )* '\''
      | '"' ( '""' | ~["\r\n] )* '"'
      | ~[ \t\f\r\n;,%'"]+
      )+
    ;
