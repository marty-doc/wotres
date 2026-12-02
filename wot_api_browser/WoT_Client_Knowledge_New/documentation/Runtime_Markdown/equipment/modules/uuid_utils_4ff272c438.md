# uuid_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/uuid_utils
- **Objects:** 5
- **Updated:** 2026-12-02 11:23:17

## Objects

### uuid_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/uuid_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_getNode", 
    "_node", 
    "absolute_import", 
    "genUUID", 
    "os", 
    "random", 
    "uuid1"
  ]
}

### uuid_utils._getNode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### uuid_utils._node

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** XML and Game Configuration

### uuid_utils.genUUID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### uuid_utils.uuid1

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (node=, clock_seq=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- uuid_utils - **IMPORTS** -> random (Runtime module namespace reference)
- uuid_utils - **IMPORTS** -> os (Runtime module namespace reference)