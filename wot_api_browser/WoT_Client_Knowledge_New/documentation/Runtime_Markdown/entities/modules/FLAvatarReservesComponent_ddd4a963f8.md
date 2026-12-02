# FLAvatarReservesComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/FLAvatarReservesComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:50

## Objects

### FLAvatarReservesComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/FLAvatarReservesComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "FLAvatarReservesComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarReservesComponent.DynamicScriptComponent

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

### FLAvatarReservesComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarReservesComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarReservesComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarReservesComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarReservesComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarReservesComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarReservesComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarReservesComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarReservesComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarReservesComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarReservesComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarReservesComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### FLAvatarReservesComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarReservesComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarReservesComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarReservesComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### FLAvatarReservesComponent.FLAvatarReservesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- FLAvatarReservesComponent.FLAvatarReservesComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- FLAvatarReservesComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- FLAvatarReservesComponent.DynamicScriptComponent - **DECLARES_METHOD** -> FLAvatarReservesComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- FLAvatarReservesComponent.DynamicScriptComponent - **DECLARES_METHOD** -> FLAvatarReservesComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- FLAvatarReservesComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> FLAvatarReservesComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- FLAvatarReservesComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> FLAvatarReservesComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- FLAvatarReservesComponent.DynamicScriptComponent - **DECLARES_METHOD** -> FLAvatarReservesComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- FLAvatarReservesComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> FLAvatarReservesComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- FLAvatarReservesComponent.DynamicScriptComponent - **DECLARES_METHOD** -> FLAvatarReservesComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- FLAvatarReservesComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> FLAvatarReservesComponent.DynamicScriptComponent._isValid (Runtime property descriptor)