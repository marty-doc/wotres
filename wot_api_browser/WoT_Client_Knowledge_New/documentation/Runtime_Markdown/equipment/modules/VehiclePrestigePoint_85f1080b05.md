# VehiclePrestigePoint

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/VehiclePrestigePoint
- **Objects:** 4
- **Updated:** 2026-12-02 10:57:10

## Objects

### VehiclePrestigePoint

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/VehiclePrestigePoint.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "VehiclePrestigePoint", 
    "absolute_import"
  ]
}

**Additional Topics:** Vehicles

### VehiclePrestigePoint.VehiclePrestigePoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Vehicles

### VehiclePrestigePoint.VehiclePrestigePoint.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehiclePrestigePoint.VehiclePrestigePoint"
}

**Additional Topics:** Vehicles

### VehiclePrestigePoint.VehiclePrestigePoint.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehiclePrestigePoint.VehiclePrestigePoint"
}

**Additional Topics:** Vehicles

## Relationships

- VehiclePrestigePoint.VehiclePrestigePoint - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehiclePrestigePoint.VehiclePrestigePoint - **DECLARES_METHOD** -> VehiclePrestigePoint.VehiclePrestigePoint.onLeaveWorld (Runtime class dictionary)
- VehiclePrestigePoint.VehiclePrestigePoint - **DECLARES_METHOD** -> VehiclePrestigePoint.VehiclePrestigePoint.onEnterWorld (Runtime class dictionary)
- VehiclePrestigePoint - **IMPORTS** -> BigWorld (Runtime module namespace reference)