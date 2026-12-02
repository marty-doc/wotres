# ArtilleryEquipment

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Aiming and Accuracy
- **Identifier:** REPL://module/ArtilleryEquipment
- **Objects:** 3
- **Updated:** 2026-12-02 10:56:36

## Objects

### ArtilleryEquipment

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ArtilleryEquipment.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ArtilleryEquipment", 
    "BigWorld", 
    "absolute_import", 
    "math_utils"
  ]
}

**Additional Topics:** Equipment and Consumables

### ArtilleryEquipment.ArtilleryEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "launchVelocity"
  ], 
  "bases": [
    "BigWorld.UserDataObject"
  ]
}

**Additional Topics:** Equipment and Consumables

### ArtilleryEquipment.ArtilleryEquipment.launchVelocity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArtilleryEquipment.ArtilleryEquipment"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- ArtilleryEquipment.ArtilleryEquipment - **INHERITS** -> BigWorld.UserDataObject (Runtime class __bases__)
- ArtilleryEquipment.ArtilleryEquipment - **DECLARES_PROPERTY** -> ArtilleryEquipment.ArtilleryEquipment.launchVelocity (Runtime property descriptor)
- ArtilleryEquipment - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- ArtilleryEquipment - **IMPORTS** -> math_utils (Runtime module namespace reference)