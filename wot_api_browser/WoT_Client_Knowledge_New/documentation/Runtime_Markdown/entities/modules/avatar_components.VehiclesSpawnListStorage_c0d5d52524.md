# avatar_components.VehiclesSpawnListStorage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/avatar_components.VehiclesSpawnListStorage
- **Objects:** 10
- **Updated:** 2026-12-02 10:57:27

## Objects

### avatar_components.VehiclesSpawnListStorage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/avatar_components/VehiclesSpawnListStorage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Event", 
    "VehiclesSpawnListStorage", 
    "_logger", 
    "absolute_import", 
    "convertTuplesToVehicleSpawnData", 
    "logging", 
    "pickle"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### avatar_components.VehiclesSpawnListStorage.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### avatar_components.VehiclesSpawnListStorage.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.VehiclesSpawnListStorage.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "handleKey", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "updateSpawnList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage.updateSpawnList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spawnListData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### avatar_components.VehiclesSpawnListStorage._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

### avatar_components.VehiclesSpawnListStorage.convertTuplesToVehicleSpawnData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tuples)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- avatar_components.VehiclesSpawnListStorage - **IMPORTS** -> logging (Runtime module namespace reference)
- avatar_components.VehiclesSpawnListStorage - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage - **DECLARES_METHOD** -> avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage.updateSpawnList (Runtime class dictionary)
- avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage - **DECLARES_METHOD** -> avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage.onBecomePlayer (Runtime class dictionary)
- avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage - **DECLARES_METHOD** -> avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage.handleKey (Runtime class dictionary)
- avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage - **DECLARES_METHOD** -> avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.VehiclesSpawnListStorage - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- avatar_components.VehiclesSpawnListStorage.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- avatar_components.VehiclesSpawnListStorage.Event - **DECLARES_METHOD** -> avatar_components.VehiclesSpawnListStorage.Event.clear (Runtime class dictionary)