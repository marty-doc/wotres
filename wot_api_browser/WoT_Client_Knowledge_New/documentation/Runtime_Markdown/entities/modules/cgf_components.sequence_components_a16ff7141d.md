# cgf_components.sequence_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.sequence_components
- **Objects:** 4
- **Updated:** 2026-12-02 10:57:55

## Objects

### cgf_components.sequence_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/sequence_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CGF", 
    "SequencePauseComponent", 
    "SequenceSnapshotComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.sequence_components.SequencePauseComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.sequence_components.SequenceSnapshotComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.sequence_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- cgf_components.sequence_components.SequencePauseComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.sequence_components.SequenceSnapshotComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.sequence_components - **IMPORTS** -> CGF (Runtime module namespace reference)