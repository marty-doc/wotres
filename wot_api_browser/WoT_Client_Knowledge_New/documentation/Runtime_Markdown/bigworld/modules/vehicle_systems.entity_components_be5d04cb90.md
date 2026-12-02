# vehicle_systems.entity_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/vehicle_systems.entity_components
- **Objects:** 2
- **Updated:** 2026-12-02 11:23:21

## Objects

### vehicle_systems.entity_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/entity_components/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "VehicleComponent", 
    "battle_abilities_component"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.entity_components.VehicleComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- vehicle_systems.entity_components - **IMPORTS** -> vehicle_systems.entity_components.battle_abilities_component (Runtime module namespace reference)
- vehicle_systems.entity_components.VehicleComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)