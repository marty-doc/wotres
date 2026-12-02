# ConeVisibility

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Detection and Visibility
- **Identifier:** REPL://module/ConeVisibility
- **Objects:** 4
- **Updated:** 2026-12-02 10:56:47

## Objects

### ConeVisibility

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/ConeVisibility.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "ConeVisibility", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### ConeVisibility.ConeVisibility

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### ConeVisibility.ConeVisibility.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConeVisibility.ConeVisibility"
}

**Additional Topics:** Equipment and Consumables

### ConeVisibility.ConeVisibility.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConeVisibility.ConeVisibility"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- ConeVisibility.ConeVisibility - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ConeVisibility.ConeVisibility - **DECLARES_METHOD** -> ConeVisibility.ConeVisibility.onEnterWorld (Runtime class dictionary)
- ConeVisibility.ConeVisibility - **DECLARES_METHOD** -> ConeVisibility.ConeVisibility.onLeaveWorld (Runtime class dictionary)
- ConeVisibility - **IMPORTS** -> BigWorld (Runtime module namespace reference)