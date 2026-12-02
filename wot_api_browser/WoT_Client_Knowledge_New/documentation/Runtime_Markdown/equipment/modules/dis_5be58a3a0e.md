# dis

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dis
- **Objects:** 11
- **Updated:** 2026-12-02 10:58:51

## Objects

### dis

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/dis.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "EXTENDED_ARG", 
    "HAVE_ARGUMENT", 
    "_have_code", 
    "_test", 
    "cmp_op", 
    "dis", 
    "disassemble", 
    "disassemble_string", 
    "disco", 
    "distb", 
    "findlabels", 
    "findlinestarts", 
    "hascompare", 
    "hasconst", 
    "hasfree", 
    "hasjabs", 
    "hasjrel", 
    "haslocal", 
    "hasname", 
    "opmap", 
    "opname", 
    "sys", 
    "types"
  ]
}

### dis.EXTENDED_ARG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

145

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dis.HAVE_ARGUMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

90

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dis._test

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dis.dis

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dis.disassemble

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dis.disassemble_string

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dis.disco

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dis.distb

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tb=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dis.findlabels

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dis.findlinestarts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- dis - **IMPORTS** -> sys (Runtime module namespace reference)
- dis - **IMPORTS** -> types (Runtime module namespace reference)