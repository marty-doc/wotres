# tokenize

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tokenize
- **Objects:** 111
- **Updated:** 2026-12-02 11:23:06

## Objects

### tokenize

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/tokenize.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 124, 
  "attribute_names": [
    "AMPER", 
    "AMPEREQUAL", 
    "AT", 
    "BACKQUOTE", 
    "Binnumber", 
    "Bracket", 
    "CIRCUMFLEX", 
    "CIRCUMFLEXEQUAL", 
    "COLON", 
    "COMMA", 
    "COMMENT", 
    "Comment", 
    "ContStr", 
    "DEDENT", 
    "DOT", 
    "DOUBLESLASH", 
    "DOUBLESLASHEQUAL", 
    "DOUBLESTAR", 
    "DOUBLESTAREQUAL", 
    "Decnumber", 
    "Double", 
    "Double3", 
    "ENDMARKER", 
    "EQEQUAL", 
    "EQUAL", 
    "ERRORTOKEN", 
    "Expfloat", 
    "Exponent", 
    "Floatnumber", 
    "Funny", 
    "GREATER", 
    "GREATEREQUAL", 
    "Hexnumber", 
    "INDENT", 
    "ISEOF", 
    "ISNONTERMINAL", 
    "ISTERMINAL", 
    "Ignore", 
    "Imagnumber", 
    "Intnumber", 
    "LBRACE", 
    "LEFTSHIFT", 
    "LEFTSHIFTEQUAL", 
    "LESS", 
    "LESSEQUAL", 
    "LPAR", 
    "LSQB", 
    "MINEQUAL", 
    "MINUS", 
    "NAME", 
    "NEWLINE", 
    "NL", 
    "NOTEQUAL", 
    "NT_OFFSET", 
    "NUMBER", 
    "N_TOKENS", 
    "Name", 
    "Number", 
    "OP", 
    "Octnumber", 
    "Operator", 
    "PERCENT", 
    "PERCENTEQUAL", 
    "PLUS", 
    "PLUSEQUAL", 
    "PlainToken", 
    "Pointfloat", 
    "PseudoExtras", 
    "PseudoToken", 
    "RBRACE", 
    "RIGHTSHIFT", 
    "RIGHTSHIFTEQUAL", 
    "RPAR", 
    "RSQB", 
    "SEMI", 
    "SLASH", 
    "SLASHEQUAL", 
    "STAR", 
    "STAREQUAL", 
    "STRING", 
    "Single", 
    "Single3", 
    "Special", 
    "StopTokenizing", 
    "String", 
    "TILDE", 
    "Token", 
    "TokenError", 
    "Triple", 
    "Untokenizer", 
    "VBAR", 
    "VBAREQUAL", 
    "Whitespace", 
    "any", 
    "chain", 
    "double3prog", 
    "endprogs", 
    "generate_tokens", 
    "group", 
    "main", 
    "maybe", 
    "printtoken", 
    "pseudoprog", 
    "re", 
    "single3prog", 
    "single_quoted", 
    "string", 
    "t", 
    "tabsize", 
    "tok_name", 
    "tokenize", 
    "tokenize_loop", 
    "tokenprog", 
    "triple_quoted", 
    "untokenize"
  ]
}

### tokenize.AMPER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

19

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.AMPEREQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

42

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.AT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.BACKQUOTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

25

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.Binnumber

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0[bB][01]+[lL]?

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.Bracket

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[][(){}]

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.CIRCUMFLEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

33

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.CIRCUMFLEXEQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

44

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.COLON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.COMMA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

12

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.COMMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

53

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.Comment

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

#[^\r\n]*

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.ContStr

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

([uUbB]?[rR]?'[^\n'\\]*(?:\\.[^\n'\\]*)*('|\\\r?\n)|[uUbB]?[rR]?"[^\n"\\]*(?:\\.[^\n"\\]*)*("|\\\r?\n))

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.DEDENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.DOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

23

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.DOUBLESLASH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

48

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.DOUBLESLASHEQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

49

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.DOUBLESTAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

36

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.DOUBLESTAREQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

47

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.Decnumber

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[1-9]\d*[lL]?

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.Double

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[^"\\]*(?:\\.[^"\\]*)*"

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.Double3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[^"\\]*(?:(?:\\.|"(?!""))[^"\\]*)*"""

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.ENDMARKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Interface and HUD

### tokenize.EQEQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

28

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.EQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.ERRORTOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

52

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.Expfloat

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

\d+[eE][-+]?\d+

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.Exponent

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[eE][-+]?\d+

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.Floatnumber

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

((\d+\.\d*|\.\d+)([eE][-+]?\d+)?|\d+[eE][-+]?\d+)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.Funny

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

((\*\*=?|>>=?|<<=?|<>|!=|//=?|[+\-*/%&|^=<>]=?|~)|[][(){}]|(\r?\n|[:;.,`@]))

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.GREATER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

21

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.GREATEREQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

31

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.Hexnumber

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0[xX][\da-fA-F]+[lL]?

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.INDENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.ISEOF

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tokenize.ISNONTERMINAL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tokenize.ISTERMINAL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tokenize.Ignore

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[ \f\t]*(\\\r?\n[ \f\t]*)*(#[^\r\n]*)?

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.Imagnumber

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(\d+[jJ]|((\d+\.\d*|\.\d+)([eE][-+]?\d+)?|\d+[eE][-+]?\d+)[jJ])

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.Intnumber

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(0[xX][\da-fA-F]+[lL]?|0[bB][01]+[lL]?|(0[oO][0-7]+)|(0[0-7]*)[lL]?|[1-9]\d*[lL]?)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.LBRACE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

26

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.LEFTSHIFT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

34

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.LEFTSHIFTEQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

45

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.LESS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.LESSEQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.LPAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.LSQB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.MINEQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

38

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.MINUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.NEWLINE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.NL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

54

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.NOTEQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

29

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.NT_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

256

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.NUMBER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.N_TOKENS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

55

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.Name

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[a-zA-Z_]\w*

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.Number

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

((\d+[jJ]|((\d+\.\d*|\.\d+)([eE][-+]?\d+)?|\d+[eE][-+]?\d+)[jJ])|((\d+\.\d*|\.\d+)([eE][-+]?\d+)?|\d+[eE][-+]?\d+)|(0[xX][\da-fA-F]+[lL]?|0[bB][01]+[lL]?|(0[oO][0-7]+)|(0[0-7]*)[lL]?|[1-9]\d*[lL]?))

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.OP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

51

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.Octnumber

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(0[oO][0-7]+)|(0[0-7]*)[lL]?

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.Operator

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(\*\*=?|>>=?|<<=?|<>|!=|//=?|[+\-*/%&|^=<>]=?|~)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.PERCENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

24

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.PERCENTEQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

41

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.PLUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

14

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.PLUSEQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

37

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.PlainToken

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(((\d+[jJ]|((\d+\.\d*|\.\d+)([eE][-+]?\d+)?|\d+[eE][-+]?\d+)[jJ])|((\d+\.\d*|\.\d+)([eE][-+]?\d+)?|\d+[eE][-+]?\d+)|(0[xX][\da-fA-F]+[lL]?|0[bB][01]+[lL]?|(0[oO][0-7]+)|(0[0-7]*)[lL]?|[1-9]\d*[lL]?))|

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.Pointfloat

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(\d+\.\d*|\.\d+)([eE][-+]?\d+)?

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.PseudoExtras

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(\\\r?\n|\Z|#[^\r\n]*|([uUbB]?[rR]?'''|[uUbB]?[rR]?"""))

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.PseudoToken

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[ \f\t]*((\\\r?\n|\Z|#[^\r\n]*|([uUbB]?[rR]?'''|[uUbB]?[rR]?"""))|((\d+[jJ]|((\d+\.\d*|\.\d+)([eE][-+]?\d+)?|\d+[eE][-+]?\d+)[jJ])|((\d+\.\d*|\.\d+)([eE][-+]?\d+)?|\d+[eE][-+]?\d+)|(0[xX][\da-fA-F]+[l

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.RBRACE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

27

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.RIGHTSHIFT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

35

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.RIGHTSHIFTEQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

46

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.RPAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.RSQB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.SEMI

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

13

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.SLASH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

17

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.SLASHEQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

40

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.STAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

16

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.STAREQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

39

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.STRING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.Single

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[^'\\]*(?:\\.[^'\\]*)*'

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.Single3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[^'\\]*(?:(?:\\.|'(?!''))[^'\\]*)*'''

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.Special

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(\r?\n|[:;.,`@])

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.StopTokenizing

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### tokenize.String

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

([uUbB]?[rR]?'[^\n'\\]*(?:\\.[^\n'\\]*)*'|[uUbB]?[rR]?"[^\n"\\]*(?:\\.[^\n"\\]*)*")

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.TILDE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

32

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.Token

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[ \f\t]*(\\\r?\n[ \f\t]*)*(#[^\r\n]*)?(((\d+[jJ]|((\d+\.\d*|\.\d+)([eE][-+]?\d+)?|\d+[eE][-+]?\d+)[jJ])|((\d+\.\d*|\.\d+)([eE][-+]?\d+)?|\d+[eE][-+]?\d+)|(0[xX][\da-fA-F]+[lL]?|0[bB][01]+[lL]?|(0[oO][

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.TokenError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### tokenize.Triple

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

([uUbB]?[rR]?'''|[uUbB]?[rR]?""")

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.Untokenizer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "add_whitespace", 
    "compat", 
    "untokenize"
  ], 
  "bases": []
}

### tokenize.Untokenizer.add_whitespace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tokenize.Untokenizer"
}

### tokenize.Untokenizer.compat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tokenize.Untokenizer"
}

### tokenize.Untokenizer.untokenize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tokenize.Untokenizer"
}

### tokenize.VBAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

18

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.VBAREQUAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

43

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.Whitespace

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[ \f\t]*

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.any

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*choices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tokenize.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tokenize.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "tokenize.chain"
}

### tokenize.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "tokenize.chain"
}

### tokenize.generate_tokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (readline)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tokenize.group

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*choices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tokenize.main

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tokenize.maybe

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*choices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tokenize.printtoken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (type, token, srow_scol, erow_ecol, line)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tokenize.t

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BR"

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### tokenize.tabsize

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tokenize.tokenize

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tokenize.tokenize_loop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (readline, tokeneater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tokenize.untokenize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iterable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- tokenize.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tokenize.chain - **DECLARES_METHOD** -> tokenize.chain.from_iterable (Runtime class dictionary)
- tokenize.chain - **DECLARES_METHOD** -> tokenize.chain.next (Runtime class dictionary)
- tokenize.Untokenizer - **DECLARES_METHOD** -> tokenize.Untokenizer.compat (Runtime class dictionary)
- tokenize.Untokenizer - **DECLARES_METHOD** -> tokenize.Untokenizer.untokenize (Runtime class dictionary)
- tokenize.Untokenizer - **DECLARES_METHOD** -> tokenize.Untokenizer.add_whitespace (Runtime class dictionary)
- tokenize.TokenError - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- tokenize - **IMPORTS** -> string (Runtime module namespace reference)
- tokenize - **IMPORTS** -> re (Runtime module namespace reference)
- tokenize.StopTokenizing - **INHERITS** -> exceptions.Exception (Runtime class __bases__)