# SMReconAbilityEntityComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/SMReconAbilityEntityComponent
- **Objects:** 16
- **Updated:** 2026-12-02 10:57:03

## Objects

### SMReconAbilityEntityComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/SMReconAbilityEntityComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "Event", 
    "SMReconAbilityEntityComponent", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### SMReconAbilityEntityComponent.DynamicScriptComponent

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

### SMReconAbilityEntityComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMReconAbilityEntityComponent.DynamicScriptComponent"
}

### SMReconAbilityEntityComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMReconAbilityEntityComponent.DynamicScriptComponent"
}

### SMReconAbilityEntityComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMReconAbilityEntityComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### SMReconAbilityEntityComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMReconAbilityEntityComponent.DynamicScriptComponent"
}

### SMReconAbilityEntityComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMReconAbilityEntityComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### SMReconAbilityEntityComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMReconAbilityEntityComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Damage and Destruction, Equipment and Consumables, User Interface

### SMReconAbilityEntityComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMReconAbilityEntityComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### SMReconAbilityEntityComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMReconAbilityEntityComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### SMReconAbilityEntityComponent.Event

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

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### SMReconAbilityEntityComponent.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMReconAbilityEntityComponent.Event"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### SMReconAbilityEntityComponent.SMReconAbilityEntityComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onSMReconAbilitySpottedVehicles", 
    "onSMReconEntityCreated", 
    "set_spottedVehiclesIDs"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### SMReconAbilityEntityComponent.SMReconAbilityEntityComponent.onSMReconAbilitySpottedVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMReconAbilityEntityComponent.SMReconAbilityEntityComponent"
}

**Additional Topics:** BigWorld Engine, Detection and Visibility, Equipment and Consumables, User Interface

### SMReconAbilityEntityComponent.SMReconAbilityEntityComponent.onSMReconEntityCreated

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMReconAbilityEntityComponent.SMReconAbilityEntityComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### SMReconAbilityEntityComponent.SMReconAbilityEntityComponent.set_spottedVehiclesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevValues)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMReconAbilityEntityComponent.SMReconAbilityEntityComponent"
}

**Additional Topics:** BigWorld Engine, Detection and Visibility, Equipment and Consumables, User Interface

## Relationships

- SMReconAbilityEntityComponent.SMReconAbilityEntityComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMReconAbilityEntityComponent.SMReconAbilityEntityComponent - **DECLARES_METHOD** -> SMReconAbilityEntityComponent.SMReconAbilityEntityComponent.onSMReconEntityCreated (Runtime class dictionary)
- SMReconAbilityEntityComponent.SMReconAbilityEntityComponent - **DECLARES_METHOD** -> SMReconAbilityEntityComponent.SMReconAbilityEntityComponent.onSMReconAbilitySpottedVehicles (Runtime class dictionary)
- SMReconAbilityEntityComponent.SMReconAbilityEntityComponent - **DECLARES_METHOD** -> SMReconAbilityEntityComponent.SMReconAbilityEntityComponent.set_spottedVehiclesIDs (Runtime class dictionary)
- SMReconAbilityEntityComponent.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- SMReconAbilityEntityComponent.Event - **DECLARES_METHOD** -> SMReconAbilityEntityComponent.Event.clear (Runtime class dictionary)
- SMReconAbilityEntityComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- SMReconAbilityEntityComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMReconAbilityEntityComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMReconAbilityEntityComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMReconAbilityEntityComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMReconAbilityEntityComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMReconAbilityEntityComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMReconAbilityEntityComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMReconAbilityEntityComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMReconAbilityEntityComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMReconAbilityEntityComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMReconAbilityEntityComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMReconAbilityEntityComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMReconAbilityEntityComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMReconAbilityEntityComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMReconAbilityEntityComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMReconAbilityEntityComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMReconAbilityEntityComponent.DynamicScriptComponent._isValid (Runtime property descriptor)