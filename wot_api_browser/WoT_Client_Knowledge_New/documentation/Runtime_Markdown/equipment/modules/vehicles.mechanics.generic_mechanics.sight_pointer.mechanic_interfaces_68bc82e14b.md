# vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces
- **Objects:** 3
- **Updated:** 2026-12-02 11:23:25

## Objects

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/generic_mechanics/sight_pointer/mechanic_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ISightPointerStatesEvents", 
    "absolute_import"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "updateComponentParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents.updateComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxAngle, minAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

## Relationships

- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents.updateComponentParams (Runtime class dictionary)