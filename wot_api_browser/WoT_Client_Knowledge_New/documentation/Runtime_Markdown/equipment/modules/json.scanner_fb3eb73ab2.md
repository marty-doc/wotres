# json.scanner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/json.scanner
- **Objects:** 4
- **Updated:** 2026-12-02 11:20:23

## Objects

### json.scanner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/json/scanner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "NUMBER_RE", 
    "c_make_scanner", 
    "make_scanner", 
    "py_make_scanner", 
    "re"
  ]
}

### json.scanner.c_make_scanner

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

JSON scanner object

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "encoding", 
    "object_hook", 
    "object_pairs_hook", 
    "parse_constant", 
    "parse_float", 
    "parse_int", 
    "strict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### json.scanner.make_scanner

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

JSON scanner object

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "encoding", 
    "object_hook", 
    "object_pairs_hook", 
    "parse_constant", 
    "parse_float", 
    "parse_int", 
    "strict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### json.scanner.py_make_scanner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (context)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- json.scanner - **IMPORTS** -> re (Runtime module namespace reference)
- json.scanner.c_make_scanner - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- json.scanner.make_scanner - **INHERITS** -> __builtin__.object (Runtime class __bases__)