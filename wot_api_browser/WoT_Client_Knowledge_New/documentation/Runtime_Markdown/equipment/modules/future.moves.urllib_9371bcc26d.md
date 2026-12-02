# future.moves.urllib

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/future.moves.urllib
- **Objects:** 2
- **Updated:** 2026-12-02 10:59:59

## Objects

### future.moves.urllib

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/future/moves/urllib/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "PY3", 
    "absolute_import", 
    "error", 
    "parse", 
    "request", 
    "response"
  ]
}

### future.moves.urllib.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

## Relationships

- future.moves.urllib - **IMPORTS** -> future.moves.urllib.request (Runtime module namespace reference)
- future.moves.urllib - **IMPORTS** -> future.moves.urllib.parse (Runtime module namespace reference)
- future.moves.urllib - **IMPORTS** -> future.moves.urllib.error (Runtime module namespace reference)
- future.moves.urllib - **IMPORTS** -> future.moves.urllib.response (Runtime module namespace reference)