# DogTagComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/DogTagComponent
- **Objects:** 6
- **Updated:** 2026-12-02 10:56:49

## Objects

### DogTagComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/DogTagComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "DogTagComponent", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### DogTagComponent.DogTagComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_isObserving", 
    "setSlice_victimsDogTags", 
    "set_killerDogTag"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### DogTagComponent.DogTagComponent._isObserving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "DogTagComponent.DogTagComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### DogTagComponent.DogTagComponent.setSlice_victimsDogTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changePath, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DogTagComponent.DogTagComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### DogTagComponent.DogTagComponent.set_killerDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, old)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DogTagComponent.DogTagComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### DogTagComponent._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- DogTagComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- DogTagComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- DogTagComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- DogTagComponent.DogTagComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- DogTagComponent.DogTagComponent - **DECLARES_METHOD** -> DogTagComponent.DogTagComponent.setSlice_victimsDogTags (Runtime class dictionary)
- DogTagComponent.DogTagComponent - **DECLARES_METHOD** -> DogTagComponent.DogTagComponent.set_killerDogTag (Runtime class dictionary)
- DogTagComponent.DogTagComponent - **DECLARES_METHOD** -> DogTagComponent.DogTagComponent._isObserving (Runtime class dictionary)