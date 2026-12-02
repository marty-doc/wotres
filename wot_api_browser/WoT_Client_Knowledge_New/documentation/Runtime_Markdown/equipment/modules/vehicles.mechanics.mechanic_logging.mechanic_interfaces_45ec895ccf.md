# vehicles.mechanics.mechanic_logging.mechanic_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.mechanic_logging.mechanic_interfaces
- **Objects:** 3
- **Updated:** 2026-12-02 11:23:29

## Objects

### vehicles.mechanics.mechanic_logging.mechanic_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/mechanic_logging/mechanic_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IMechanicInputLoggingComponent"
  ]
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getMechanicLogState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Controls and Input, Logging and Diagnostics

### vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent.getMechanicLogState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent"
}

**Additional Topics:** Entities and Components, User Interface, Controls and Input, Logging and Diagnostics

## Relationships

- vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent.getMechanicLogState (Runtime class dictionary)