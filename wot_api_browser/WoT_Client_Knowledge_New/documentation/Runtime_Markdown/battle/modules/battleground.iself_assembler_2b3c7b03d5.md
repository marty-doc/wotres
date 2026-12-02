# battleground.iself_assembler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battleground.iself_assembler
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:50

## Objects

### battleground.iself_assembler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/battleground/iself_assembler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ISelfAssembler"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.iself_assembler.ISelfAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "assembleOnLoad"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.iself_assembler.ISelfAssembler.assembleOnLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.iself_assembler.ISelfAssembler"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- battleground.iself_assembler.ISelfAssembler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.iself_assembler.ISelfAssembler - **DECLARES_METHOD** -> battleground.iself_assembler.ISelfAssembler.assembleOnLoad (Runtime class dictionary)