# struct_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/struct_helpers
- **Objects:** 5
- **Updated:** 2026-12-02 11:23:05

## Objects

### struct_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/struct_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "absolute_import", 
    "pack", 
    "packByte", 
    "unpack", 
    "unpackByte"
  ]
}

### struct_helpers.pack

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Return string containing values v1, v2, ... packed according to fmt.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### struct_helpers.packByte

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### struct_helpers.unpack

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Unpack the string containing packed C structure data, according to fmt.
Requires len(string) == calcsize(fmt).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### struct_helpers.unpackByte

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (char)

**Attributes and Metadata (JSON):**

{
  "callable": true
}
