# GunMarkerComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Aiming and Accuracy
- **Identifier:** REPL://module/GunMarkerComponent
- **Objects:** 3
- **Updated:** 2026-12-02 10:56:54

## Objects

### GunMarkerComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/GunMarkerComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "GunMarkerComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### GunMarkerComponent.GunMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "set_gunMarker"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### GunMarkerComponent.GunMarkerComponent.set_gunMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunMarkerComponent.GunMarkerComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

## Relationships

- GunMarkerComponent.GunMarkerComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GunMarkerComponent.GunMarkerComponent - **DECLARES_METHOD** -> GunMarkerComponent.GunMarkerComponent.set_gunMarker (Runtime class dictionary)
- GunMarkerComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)