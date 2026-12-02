# gui.game_loading.resources.base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_loading.resources.base
- **Objects:** 8
- **Updated:** 2026-12-02 11:05:40

## Objects

### gui.game_loading.resources.base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/resources/base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseResources", 
    "_logger", 
    "loggers", 
    "typing"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.base.BaseResources

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "get", 
    "onConnected", 
    "onDisconnected", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.base.BaseResources.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.base.BaseResources"
}

**Additional Topics:** Resources and Configuration, Damage and Destruction, User Interface

### gui.game_loading.resources.base.BaseResources.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.base.BaseResources"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.base.BaseResources.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.base.BaseResources"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.base.BaseResources.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.base.BaseResources"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.base.BaseResources.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.base.BaseResources"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.base._logger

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

**Additional Topics:** Resources and Configuration, User Interface, Logging and Diagnostics

## Relationships

- gui.game_loading.resources.base - **IMPORTS** -> gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.resources.base - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.resources.base - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.resources.base.BaseResources - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.base.BaseResources - **DECLARES_METHOD** -> gui.game_loading.resources.base.BaseResources.reset (Runtime class dictionary)
- gui.game_loading.resources.base.BaseResources - **DECLARES_METHOD** -> gui.game_loading.resources.base.BaseResources.get (Runtime class dictionary)
- gui.game_loading.resources.base.BaseResources - **DECLARES_METHOD** -> gui.game_loading.resources.base.BaseResources.onDisconnected (Runtime class dictionary)
- gui.game_loading.resources.base.BaseResources - **DECLARES_METHOD** -> gui.game_loading.resources.base.BaseResources.onConnected (Runtime class dictionary)
- gui.game_loading.resources.base.BaseResources - **DECLARES_METHOD** -> gui.game_loading.resources.base.BaseResources.destroy (Runtime class dictionary)