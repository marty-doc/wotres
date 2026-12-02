# GrinchLauncherControllerComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/GrinchLauncherControllerComponent
- **Objects:** 16
- **Updated:** 2026-12-02 10:56:53

## Objects

### GrinchLauncherControllerComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchLauncherControllerComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "Event", 
    "GrinchLauncherControllerComponent", 
    "TYPE_CHECKING", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchLauncherControllerComponent.DynamicScriptComponent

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

### GrinchLauncherControllerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchLauncherControllerComponent.DynamicScriptComponent"
}

### GrinchLauncherControllerComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchLauncherControllerComponent.DynamicScriptComponent"
}

### GrinchLauncherControllerComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchLauncherControllerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchLauncherControllerComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchLauncherControllerComponent.DynamicScriptComponent"
}

### GrinchLauncherControllerComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchLauncherControllerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchLauncherControllerComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchLauncherControllerComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### GrinchLauncherControllerComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchLauncherControllerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchLauncherControllerComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchLauncherControllerComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### GrinchLauncherControllerComponent.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### GrinchLauncherControllerComponent.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchLauncherControllerComponent.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### GrinchLauncherControllerComponent.GrinchLauncherControllerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "set_launcherState", 
    "updateState"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchLauncherControllerComponent.GrinchLauncherControllerComponent.set_launcherState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchLauncherControllerComponent.GrinchLauncherControllerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchLauncherControllerComponent.GrinchLauncherControllerComponent.updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchLauncherControllerComponent.GrinchLauncherControllerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchLauncherControllerComponent.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- GrinchLauncherControllerComponent.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- GrinchLauncherControllerComponent.Event - **DECLARES_METHOD** -> GrinchLauncherControllerComponent.Event.clear (Runtime class dictionary)
- GrinchLauncherControllerComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchLauncherControllerComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchLauncherControllerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchLauncherControllerComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchLauncherControllerComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchLauncherControllerComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchLauncherControllerComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchLauncherControllerComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchLauncherControllerComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchLauncherControllerComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchLauncherControllerComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchLauncherControllerComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchLauncherControllerComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchLauncherControllerComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchLauncherControllerComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchLauncherControllerComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchLauncherControllerComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchLauncherControllerComponent.GrinchLauncherControllerComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchLauncherControllerComponent.GrinchLauncherControllerComponent - **DECLARES_METHOD** -> GrinchLauncherControllerComponent.GrinchLauncherControllerComponent.updateState (Runtime class dictionary)
- GrinchLauncherControllerComponent.GrinchLauncherControllerComponent - **DECLARES_METHOD** -> GrinchLauncherControllerComponent.GrinchLauncherControllerComponent.set_launcherState (Runtime class dictionary)