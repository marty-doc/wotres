# EntityVisualScriptRunner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/EntityVisualScriptRunner
- **Objects:** 19
- **Updated:** 2026-12-02 10:56:50

## Objects

### EntityVisualScriptRunner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/EntityVisualScriptRunner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "EntityContextClient", 
    "EntityVisualScriptRunner", 
    "VehicleContextClient", 
    "absolute_import", 
    "pickle", 
    "zlib"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables

### EntityVisualScriptRunner.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityVisualScriptRunner.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityVisualScriptRunner.DynamicScriptComponent"
}

### EntityVisualScriptRunner.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityVisualScriptRunner.DynamicScriptComponent"
}

### EntityVisualScriptRunner.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityVisualScriptRunner.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityVisualScriptRunner.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityVisualScriptRunner.DynamicScriptComponent"
}

### EntityVisualScriptRunner.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityVisualScriptRunner.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityVisualScriptRunner.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityVisualScriptRunner.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Damage and Destruction, Equipment and Consumables, User Interface

### EntityVisualScriptRunner.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityVisualScriptRunner.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityVisualScriptRunner.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityVisualScriptRunner.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityVisualScriptRunner.EntityContextClient

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "getSelf"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Equipment and Consumables, Localization and Text

### EntityVisualScriptRunner.EntityContextClient.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityVisualScriptRunner.EntityContextClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### EntityVisualScriptRunner.EntityContextClient.getSelf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityVisualScriptRunner.EntityContextClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Equipment and Consumables, Localization and Text

### EntityVisualScriptRunner.EntityVisualScriptRunner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables

### EntityVisualScriptRunner.EntityVisualScriptRunner._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityVisualScriptRunner.EntityVisualScriptRunner"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables

### EntityVisualScriptRunner.EntityVisualScriptRunner.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityVisualScriptRunner.EntityVisualScriptRunner"
}

**Additional Topics:** BigWorld Engine, Damage and Destruction, Equipment and Consumables

### EntityVisualScriptRunner.VehicleContextClient

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "getSelf"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Equipment and Consumables, Localization and Text

### EntityVisualScriptRunner.VehicleContextClient.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityVisualScriptRunner.VehicleContextClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### EntityVisualScriptRunner.VehicleContextClient.getSelf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityVisualScriptRunner.VehicleContextClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Equipment and Consumables, Localization and Text

## Relationships

- EntityVisualScriptRunner.EntityVisualScriptRunner - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- EntityVisualScriptRunner.EntityVisualScriptRunner - **DECLARES_METHOD** -> EntityVisualScriptRunner.EntityVisualScriptRunner.onDestroy (Runtime class dictionary)
- EntityVisualScriptRunner.EntityVisualScriptRunner - **DECLARES_METHOD** -> EntityVisualScriptRunner.EntityVisualScriptRunner._onAvatarReady (Runtime class dictionary)
- EntityVisualScriptRunner.EntityContextClient - **INHERITS** -> visual_script.context.VScriptContext (Runtime class __bases__)
- EntityVisualScriptRunner.EntityContextClient - **DECLARES_METHOD** -> EntityVisualScriptRunner.EntityContextClient.destroy (Runtime class dictionary)
- EntityVisualScriptRunner.EntityContextClient - **DECLARES_METHOD** -> EntityVisualScriptRunner.EntityContextClient.getSelf (Runtime class dictionary)
- EntityVisualScriptRunner.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- EntityVisualScriptRunner.DynamicScriptComponent - **DECLARES_METHOD** -> EntityVisualScriptRunner.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- EntityVisualScriptRunner.DynamicScriptComponent - **DECLARES_METHOD** -> EntityVisualScriptRunner.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- EntityVisualScriptRunner.DynamicScriptComponent - **DECLARES_PROPERTY** -> EntityVisualScriptRunner.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- EntityVisualScriptRunner.DynamicScriptComponent - **DECLARES_PROPERTY** -> EntityVisualScriptRunner.DynamicScriptComponent.spaceID (Runtime property descriptor)
- EntityVisualScriptRunner.DynamicScriptComponent - **DECLARES_METHOD** -> EntityVisualScriptRunner.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- EntityVisualScriptRunner.DynamicScriptComponent - **DECLARES_PROPERTY** -> EntityVisualScriptRunner.DynamicScriptComponent.keyName (Runtime property descriptor)
- EntityVisualScriptRunner.DynamicScriptComponent - **DECLARES_METHOD** -> EntityVisualScriptRunner.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- EntityVisualScriptRunner.DynamicScriptComponent - **DECLARES_PROPERTY** -> EntityVisualScriptRunner.DynamicScriptComponent._isValid (Runtime property descriptor)
- EntityVisualScriptRunner - **IMPORTS** -> zlib (Runtime module namespace reference)
- EntityVisualScriptRunner.VehicleContextClient - **INHERITS** -> visual_script.context.VScriptContext (Runtime class __bases__)
- EntityVisualScriptRunner.VehicleContextClient - **DECLARES_METHOD** -> EntityVisualScriptRunner.VehicleContextClient.destroy (Runtime class dictionary)
- EntityVisualScriptRunner.VehicleContextClient - **DECLARES_METHOD** -> EntityVisualScriptRunner.VehicleContextClient.getSelf (Runtime class dictionary)
- EntityVisualScriptRunner - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- EntityVisualScriptRunner - **IMPORTS** -> BigWorld (Runtime module namespace reference)