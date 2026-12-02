# vehicles.mechanics.mechanic_logging

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/vehicles.mechanics.mechanic_logging
- **Objects:** 9
- **Updated:** 2026-12-02 11:23:29

## Objects

### vehicles.mechanics.mechanic_logging

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/mechanic_logging/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IMechanicInputLoggingComponent", 
    "MechanicInputLogger", 
    "absolute_import", 
    "createMechanicInputLogger", 
    "mechanic_input_logger", 
    "mechanic_interfaces", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.mechanic_logging.IMechanicInputLoggingComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### vehicles.mechanics.mechanic_logging.IMechanicInputLoggingComponent.getMechanicLogState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.IMechanicInputLoggingComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### vehicles.mechanics.mechanic_logging.MechanicInputLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_INPUT_PROFILE_NAME", 
    "destroy", 
    "log", 
    "onComponentDestroyed", 
    "start"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.MechanicInputLogger.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.MechanicInputLogger"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.MechanicInputLogger.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.MechanicInputLogger"
}

### vehicles.mechanics.mechanic_logging.MechanicInputLogger.onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.MechanicInputLogger"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.mechanic_logging.MechanicInputLogger.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.MechanicInputLogger"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.createMechanicInputLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicComponent, *commands)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

## Relationships

- vehicles.mechanics.mechanic_logging.MechanicInputLogger - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.MechanicInputLogger - **INHERITS** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.MechanicInputLogger - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.MechanicInputLogger.start (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.MechanicInputLogger - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.MechanicInputLogger.log (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.MechanicInputLogger - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.MechanicInputLogger.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.MechanicInputLogger - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.MechanicInputLogger.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.IMechanicInputLoggingComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.IMechanicInputLoggingComponent - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.IMechanicInputLoggingComponent.getMechanicLogState (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging - **IMPORTS** -> vehicles.mechanics.mechanic_logging.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging - **IMPORTS** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger (Runtime module namespace reference)