# xml.parsers.expat

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/xml.parsers.expat
- **Objects:** 11
- **Updated:** 2026-12-02 11:23:50

## Objects

### xml.parsers.expat

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/xml/parsers/expat.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "EXPAT_VERSION", 
    "ErrorString", 
    "ExpatError", 
    "ParserCreate", 
    "XMLParserType", 
    "XML_PARAM_ENTITY_PARSING_ALWAYS", 
    "XML_PARAM_ENTITY_PARSING_NEVER", 
    "XML_PARAM_ENTITY_PARSING_UNLESS_STANDALONE", 
    "error", 
    "errors", 
    "expat_CAPI", 
    "features", 
    "model", 
    "native_encoding", 
    "version_info"
  ]
}

**Additional Topics:** XML and Game Configuration

### xml.parsers.expat.EXPAT_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

expat_2.2.8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** XML and Game Configuration

### xml.parsers.expat.ErrorString

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

ErrorString(errno) -> string
Returns string error for given number.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### xml.parsers.expat.ExpatError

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

**Additional Topics:** XML and Game Configuration

### xml.parsers.expat.ParserCreate

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

ParserCreate([encoding[, namespace_separator]]) -> parser
Return a new XML parser object.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### xml.parsers.expat.XMLParserType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

XML parser

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** XML and Game Configuration

### xml.parsers.expat.XML_PARAM_ENTITY_PARSING_ALWAYS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** BigWorld Engine, Entities and Components, XML and Game Configuration

### xml.parsers.expat.XML_PARAM_ENTITY_PARSING_NEVER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** BigWorld Engine, Entities and Components, XML and Game Configuration

### xml.parsers.expat.XML_PARAM_ENTITY_PARSING_UNLESS_STANDALONE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** BigWorld Engine, Entities and Components, XML and Game Configuration

### xml.parsers.expat.error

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

**Additional Topics:** XML and Game Configuration

### xml.parsers.expat.native_encoding

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

UTF-8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** XML and Game Configuration

## Relationships

- xml.parsers.expat - **IMPORTS** -> pyexpat.errors (Runtime module namespace reference)
- xml.parsers.expat.error - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- xml.parsers.expat - **IMPORTS** -> pyexpat.model (Runtime module namespace reference)
- xml.parsers.expat.ExpatError - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- xml.parsers.expat.XMLParserType - **INHERITS** -> __builtin__.object (Runtime class __bases__)