# serializable_types.types

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/serializable_types.types
- **Objects:** 3
- **Updated:** 2026-12-02 11:22:42

## Objects

### serializable_types.types

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/serializable_types/types.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "C11nSerializationTypes", 
    "TankmanSerializationTypes"
  ]
}

### serializable_types.types.C11nSerializationTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "DECAL", 
    "DEFAULT", 
    "INSIGNIA", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "SEQUENCE", 
    "STAT_TRACKER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serializable_types.types.TankmanSerializationTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ACHIEVEMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

## Relationships

- serializable_types.types.TankmanSerializationTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serializable_types.types.C11nSerializationTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)