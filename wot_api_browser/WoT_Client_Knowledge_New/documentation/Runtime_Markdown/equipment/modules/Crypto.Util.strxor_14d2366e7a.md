# Crypto.Util.strxor

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Crypto.Util.strxor
- **Objects:** 3
- **Updated:** 2026-12-02 10:56:48

## Objects

### Crypto.Util.strxor

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/Crypto/Util/strxor.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_strxor", 
    "strxor", 
    "strxor_c"
  ]
}

### Crypto.Util.strxor.strxor

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

strxor(a:str, b:str) -> str

Return a XOR b.  Both a and b must have the same length.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Util.strxor.strxor_c

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

strxor_c(s:str, c:int) -> str

Return s XOR chr(c).  c must be in range(256).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- Crypto.Util.strxor - **IMPORTS** -> Crypto.Util._strxor (Runtime module namespace reference)