# expressions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/expressions
- **Objects:** 18
- **Updated:** 2026-12-02 10:58:57

## Objects

### expressions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/expressions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ExpressionParser", 
    "FastStringIO", 
    "ParserException", 
    "SoftException", 
    "_Tokenizer", 
    "absolute_import", 
    "parseExpression", 
    "token", 
    "tokenize"
  ]
}

### expressions.ExpressionParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_CMP_OPERATORS", 
    "_SUM_OPERATORS", 
    "_parseAndExpression", 
    "_parseCondition", 
    "_parseExpression", 
    "_parseOperator", 
    "_parseOrExpression", 
    "_parseSum", 
    "_parseTerm", 
    "parseExpression"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### expressions.ExpressionParser._parseAndExpression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenizer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "expressions.ExpressionParser"
}

### expressions.ExpressionParser._parseCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenizer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "expressions.ExpressionParser"
}

### expressions.ExpressionParser._parseExpression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenizer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "expressions.ExpressionParser"
}

### expressions.ExpressionParser._parseOperator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenizer, operators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "expressions.ExpressionParser"
}

### expressions.ExpressionParser._parseOrExpression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenizer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "expressions.ExpressionParser"
}

### expressions.ExpressionParser._parseSum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenizer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "expressions.ExpressionParser"
}

### expressions.ExpressionParser._parseTerm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenizer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "expressions.ExpressionParser"
}

### expressions.ExpressionParser.parseExpression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, s)

**Attributes and Metadata (JSON):**

{
  "owner_class": "expressions.ExpressionParser"
}

### expressions.FastStringIO

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

StringIO([s]) -- Return a StringIO-like stream for reading or writing

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### expressions.ParserException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics

### expressions.SoftException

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

**Additional Topics:** Logging and Diagnostics

### expressions._Tokenizer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Tokenizer__next", 
    "match", 
    "peek"
  ], 
  "bases": []
}

### expressions._Tokenizer._Tokenizer__next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "expressions._Tokenizer"
}

### expressions._Tokenizer.match

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "expressions._Tokenizer"
}

### expressions._Tokenizer.peek

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "expressions._Tokenizer"
}

### expressions.parseExpression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (condition)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- expressions - **IMPORTS** -> tokenize (Runtime module namespace reference)
- expressions._Tokenizer - **DECLARES_METHOD** -> expressions._Tokenizer.peek (Runtime class dictionary)
- expressions._Tokenizer - **DECLARES_METHOD** -> expressions._Tokenizer._Tokenizer__next (Runtime class dictionary)
- expressions._Tokenizer - **DECLARES_METHOD** -> expressions._Tokenizer.match (Runtime class dictionary)
- expressions.ParserException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- expressions - **IMPORTS** -> token (Runtime module namespace reference)
- expressions.ExpressionParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- expressions.ExpressionParser - **DECLARES_METHOD** -> expressions.ExpressionParser._parseOperator (Runtime class dictionary)
- expressions.ExpressionParser - **DECLARES_METHOD** -> expressions.ExpressionParser._parseSum (Runtime class dictionary)
- expressions.ExpressionParser - **DECLARES_METHOD** -> expressions.ExpressionParser._parseOrExpression (Runtime class dictionary)
- expressions.ExpressionParser - **DECLARES_METHOD** -> expressions.ExpressionParser._parseAndExpression (Runtime class dictionary)
- expressions.ExpressionParser - **DECLARES_METHOD** -> expressions.ExpressionParser._parseTerm (Runtime class dictionary)
- expressions.ExpressionParser - **DECLARES_METHOD** -> expressions.ExpressionParser._parseExpression (Runtime class dictionary)
- expressions.ExpressionParser - **DECLARES_METHOD** -> expressions.ExpressionParser.parseExpression (Runtime class dictionary)
- expressions.ExpressionParser - **DECLARES_METHOD** -> expressions.ExpressionParser._parseCondition (Runtime class dictionary)
- expressions.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)