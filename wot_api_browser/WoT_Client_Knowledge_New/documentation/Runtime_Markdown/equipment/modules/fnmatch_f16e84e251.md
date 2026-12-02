# fnmatch

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fnmatch
- **Objects:** 7
- **Updated:** 2026-12-02 10:58:57

## Objects

### fnmatch

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/fnmatch.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_MAXCACHE", 
    "_cache", 
    "_purge", 
    "filter", 
    "fnmatch", 
    "fnmatchcase", 
    "re", 
    "translate"
  ]
}

### fnmatch._MAXCACHE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### fnmatch._purge

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fnmatch.filter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (names, pat)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fnmatch.fnmatch

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, pat)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fnmatch.fnmatchcase

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, pat)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fnmatch.translate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pat)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- fnmatch - **IMPORTS** -> re (Runtime module namespace reference)