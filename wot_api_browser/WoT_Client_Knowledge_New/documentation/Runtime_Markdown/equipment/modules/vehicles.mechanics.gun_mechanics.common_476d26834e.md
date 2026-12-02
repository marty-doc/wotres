# vehicles.mechanics.gun_mechanics.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.common
- **Objects:** 2
- **Updated:** 2026-12-02 11:23:26

## Objects

### vehicles.mechanics.gun_mechanics.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/common/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "IGunMechanicComponent", 
    "absolute_import", 
    "mechanic_interfaces"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.common.IGunMechanicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleGunSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.common.IGunMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.common.IGunMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.common - **IMPORTS** -> vehicles.mechanics.gun_mechanics.common.mechanic_interfaces (Runtime module namespace reference)