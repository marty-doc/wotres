# GeneralSpaceData

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GeneralSpaceData
- **Objects:** 4
- **Updated:** 2026-12-02 10:56:51

## Objects

### GeneralSpaceData

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/GeneralSpaceData.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "GeneralSpaceData", 
    "absolute_import"
  ]
}

### GeneralSpaceData.GeneralSpaceData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "set_environment", 
    "set_replicableHash"
  ], 
  "bases": [
    "BigWorld.Space"
  ]
}

### GeneralSpaceData.GeneralSpaceData.set_environment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GeneralSpaceData.GeneralSpaceData"
}

**Additional Topics:** Maps and Environment

### GeneralSpaceData.GeneralSpaceData.set_replicableHash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GeneralSpaceData.GeneralSpaceData"
}

## Relationships

- GeneralSpaceData.GeneralSpaceData - **INHERITS** -> BigWorld.Space (Runtime class __bases__)
- GeneralSpaceData.GeneralSpaceData - **DECLARES_METHOD** -> GeneralSpaceData.GeneralSpaceData.set_environment (Runtime class dictionary)
- GeneralSpaceData.GeneralSpaceData - **DECLARES_METHOD** -> GeneralSpaceData.GeneralSpaceData.set_replicableHash (Runtime class dictionary)
- GeneralSpaceData - **IMPORTS** -> BigWorld (Runtime module namespace reference)