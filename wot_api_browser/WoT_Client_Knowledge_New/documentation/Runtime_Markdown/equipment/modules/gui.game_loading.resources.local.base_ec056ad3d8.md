# gui.game_loading.resources.local.base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_loading.resources.local.base
- **Objects:** 12
- **Updated:** 2026-12-02 11:05:42

## Objects

### gui.game_loading.resources.local.base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/resources/local/base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseResources", 
    "LocalResources", 
    "itertools", 
    "typing"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.local.base.BaseResources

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

### gui.game_loading.resources.local.base.BaseResources.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.local.base.BaseResources"
}

**Additional Topics:** Resources and Configuration, Damage and Destruction, User Interface

### gui.game_loading.resources.local.base.BaseResources.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.local.base.BaseResources"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.local.base.BaseResources.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.local.base.BaseResources"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.local.base.BaseResources.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.local.base.BaseResources"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.local.base.BaseResources.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.local.base.BaseResources"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.local.base.LocalResources

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_createIterator", 
    "_cycle", 
    "_iterator", 
    "_source", 
    "destroy", 
    "get", 
    "reset"
  ], 
  "bases": [
    "gui.game_loading.resources.base.BaseResources"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.local.base.LocalResources._createIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.local.base.LocalResources"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.local.base.LocalResources.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.local.base.LocalResources"
}

**Additional Topics:** Resources and Configuration, Damage and Destruction, User Interface

### gui.game_loading.resources.local.base.LocalResources.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.local.base.LocalResources"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.resources.local.base.LocalResources.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.local.base.LocalResources"
}

**Additional Topics:** Resources and Configuration, User Interface

## Relationships

- gui.game_loading.resources.local.base - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.game_loading.resources.local.base.LocalResources - **INHERITS** -> gui.game_loading.resources.base.BaseResources (Runtime class __bases__)
- gui.game_loading.resources.local.base.LocalResources - **DECLARES_METHOD** -> gui.game_loading.resources.local.base.LocalResources.reset (Runtime class dictionary)
- gui.game_loading.resources.local.base.LocalResources - **DECLARES_METHOD** -> gui.game_loading.resources.local.base.LocalResources.get (Runtime class dictionary)
- gui.game_loading.resources.local.base.LocalResources - **DECLARES_METHOD** -> gui.game_loading.resources.local.base.LocalResources.destroy (Runtime class dictionary)
- gui.game_loading.resources.local.base.LocalResources - **DECLARES_METHOD** -> gui.game_loading.resources.local.base.LocalResources._createIterator (Runtime class dictionary)
- gui.game_loading.resources.local.base - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.resources.local.base.BaseResources - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.local.base.BaseResources - **DECLARES_METHOD** -> gui.game_loading.resources.local.base.BaseResources.reset (Runtime class dictionary)
- gui.game_loading.resources.local.base.BaseResources - **DECLARES_METHOD** -> gui.game_loading.resources.local.base.BaseResources.get (Runtime class dictionary)
- gui.game_loading.resources.local.base.BaseResources - **DECLARES_METHOD** -> gui.game_loading.resources.local.base.BaseResources.onDisconnected (Runtime class dictionary)
- gui.game_loading.resources.local.base.BaseResources - **DECLARES_METHOD** -> gui.game_loading.resources.local.base.BaseResources.onConnected (Runtime class dictionary)
- gui.game_loading.resources.local.base.BaseResources - **DECLARES_METHOD** -> gui.game_loading.resources.local.base.BaseResources.destroy (Runtime class dictionary)