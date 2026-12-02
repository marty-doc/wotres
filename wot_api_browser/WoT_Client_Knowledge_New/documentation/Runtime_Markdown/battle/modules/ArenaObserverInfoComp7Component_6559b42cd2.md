# ArenaObserverInfoComp7Component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/ArenaObserverInfoComp7Component
- **Objects:** 10
- **Updated:** 2026-12-02 10:56:36

## Objects

### ArenaObserverInfoComp7Component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/ArenaObserverInfoComp7Component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ArenaObserverInfoComp7Component", 
    "BigWorld", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "onDestroy", 
    "setNested_poiInfo", 
    "setNested_teamBasesInfo", 
    "setNested_vehiclesInfo", 
    "setSlice_poiInfo", 
    "setSlice_teamBasesInfo", 
    "setSlice_vehiclesInfo"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setNested_poiInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changePath, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setNested_teamBasesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changePath, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setNested_vehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changePath, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setSlice_poiInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changePath, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setSlice_teamBasesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changePath, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setSlice_vehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changePath, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### ArenaObserverInfoComp7Component._logger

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

## Relationships

- ArenaObserverInfoComp7Component - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component - **DECLARES_METHOD** -> ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setNested_vehiclesInfo (Runtime class dictionary)
- ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component - **DECLARES_METHOD** -> ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setSlice_vehiclesInfo (Runtime class dictionary)
- ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component - **DECLARES_METHOD** -> ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setSlice_teamBasesInfo (Runtime class dictionary)
- ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component - **DECLARES_METHOD** -> ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.onDestroy (Runtime class dictionary)
- ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component - **DECLARES_METHOD** -> ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setSlice_poiInfo (Runtime class dictionary)
- ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component - **DECLARES_METHOD** -> ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setNested_teamBasesInfo (Runtime class dictionary)
- ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component - **DECLARES_METHOD** -> ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setNested_poiInfo (Runtime class dictionary)
- ArenaObserverInfoComp7Component - **IMPORTS** -> logging (Runtime module namespace reference)
- ArenaObserverInfoComp7Component - **IMPORTS** -> BigWorld (Runtime module namespace reference)