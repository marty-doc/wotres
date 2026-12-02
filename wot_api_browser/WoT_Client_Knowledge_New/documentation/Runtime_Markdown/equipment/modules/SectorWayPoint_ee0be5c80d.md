# SectorWayPoint

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/SectorWayPoint
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:04

## Objects

### SectorWayPoint

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/SectorWayPoint.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "SectorWayPoint", 
    "absolute_import"
  ]
}

### SectorWayPoint.SectorWayPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy"
  ], 
  "bases": [
    "BigWorld.UserDataObject"
  ]
}

### SectorWayPoint.SectorWayPoint.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorWayPoint.SectorWayPoint"
}

**Additional Topics:** Damage and Destruction

## Relationships

- SectorWayPoint.SectorWayPoint - **INHERITS** -> BigWorld.UserDataObject (Runtime class __bases__)
- SectorWayPoint.SectorWayPoint - **DECLARES_METHOD** -> SectorWayPoint.SectorWayPoint.destroy (Runtime class dictionary)
- SectorWayPoint - **IMPORTS** -> BigWorld (Runtime module namespace reference)