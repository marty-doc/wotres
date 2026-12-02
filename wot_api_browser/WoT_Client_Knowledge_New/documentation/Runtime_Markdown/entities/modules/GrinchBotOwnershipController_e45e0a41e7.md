# GrinchBotOwnershipController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/GrinchBotOwnershipController
- **Objects:** 16
- **Updated:** 2026-12-02 10:56:52

## Objects

### GrinchBotOwnershipController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchBotOwnershipController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchBotOwnershipController", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### GrinchBotOwnershipController.DynamicScriptComponent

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

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchBotOwnershipController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchBotOwnershipController.DynamicScriptComponent"
}

### GrinchBotOwnershipController.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBotOwnershipController.DynamicScriptComponent"
}

### GrinchBotOwnershipController.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBotOwnershipController.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchBotOwnershipController.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchBotOwnershipController.DynamicScriptComponent"
}

### GrinchBotOwnershipController.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBotOwnershipController.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchBotOwnershipController.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchBotOwnershipController.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### GrinchBotOwnershipController.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchBotOwnershipController.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchBotOwnershipController.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBotOwnershipController.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### GrinchBotOwnershipController.GrinchBotOwnershipController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_onAvatarReady", 
    "_sendOwnershipStateChangedEvent", 
    "set_slaves", 
    "set_slavesLimit", 
    "slavesCount"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### GrinchBotOwnershipController.GrinchBotOwnershipController._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchBotOwnershipController.GrinchBotOwnershipController"
}

**Additional Topics:** Equipment and Consumables

### GrinchBotOwnershipController.GrinchBotOwnershipController._sendOwnershipStateChangedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchBotOwnershipController.GrinchBotOwnershipController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### GrinchBotOwnershipController.GrinchBotOwnershipController.set_slaves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchBotOwnershipController.GrinchBotOwnershipController"
}

**Additional Topics:** Equipment and Consumables

### GrinchBotOwnershipController.GrinchBotOwnershipController.set_slavesLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchBotOwnershipController.GrinchBotOwnershipController"
}

**Additional Topics:** Equipment and Consumables

### GrinchBotOwnershipController.GrinchBotOwnershipController.slavesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBotOwnershipController.GrinchBotOwnershipController"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- GrinchBotOwnershipController.GrinchBotOwnershipController - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchBotOwnershipController.GrinchBotOwnershipController - **DECLARES_METHOD** -> GrinchBotOwnershipController.GrinchBotOwnershipController.set_slaves (Runtime class dictionary)
- GrinchBotOwnershipController.GrinchBotOwnershipController - **DECLARES_METHOD** -> GrinchBotOwnershipController.GrinchBotOwnershipController._sendOwnershipStateChangedEvent (Runtime class dictionary)
- GrinchBotOwnershipController.GrinchBotOwnershipController - **DECLARES_METHOD** -> GrinchBotOwnershipController.GrinchBotOwnershipController._onAvatarReady (Runtime class dictionary)
- GrinchBotOwnershipController.GrinchBotOwnershipController - **DECLARES_PROPERTY** -> GrinchBotOwnershipController.GrinchBotOwnershipController.slavesCount (Runtime property descriptor)
- GrinchBotOwnershipController.GrinchBotOwnershipController - **DECLARES_METHOD** -> GrinchBotOwnershipController.GrinchBotOwnershipController.set_slavesLimit (Runtime class dictionary)
- GrinchBotOwnershipController.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchBotOwnershipController.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchBotOwnershipController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchBotOwnershipController.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchBotOwnershipController.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchBotOwnershipController.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchBotOwnershipController.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchBotOwnershipController.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchBotOwnershipController.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchBotOwnershipController.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchBotOwnershipController.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchBotOwnershipController.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchBotOwnershipController.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchBotOwnershipController.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchBotOwnershipController.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchBotOwnershipController.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchBotOwnershipController.DynamicScriptComponent._isValid (Runtime property descriptor)