# SMArtilleryStrikeChannelComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Aiming and Accuracy
- **Identifier:** REPL://module/SMArtilleryStrikeChannelComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:03

## Objects

### SMArtilleryStrikeChannelComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/SMArtilleryStrikeChannelComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "SMArtilleryStrikeChannelComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMArtilleryStrikeChannelComponent.DynamicScriptComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMArtilleryStrikeChannelComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMArtilleryStrikeChannelComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMArtilleryStrikeChannelComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMArtilleryStrikeChannelComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMArtilleryStrikeChannelComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMArtilleryStrikeChannelComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMArtilleryStrikeChannelComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMArtilleryStrikeChannelComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMArtilleryStrikeChannelComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMArtilleryStrikeChannelComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMArtilleryStrikeChannelComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMArtilleryStrikeChannelComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### SMArtilleryStrikeChannelComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMArtilleryStrikeChannelComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMArtilleryStrikeChannelComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMArtilleryStrikeChannelComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### SMArtilleryStrikeChannelComponent.SMArtilleryStrikeChannelComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- SMArtilleryStrikeChannelComponent.SMArtilleryStrikeChannelComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMArtilleryStrikeChannelComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMArtilleryStrikeChannelComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMArtilleryStrikeChannelComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMArtilleryStrikeChannelComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMArtilleryStrikeChannelComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMArtilleryStrikeChannelComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMArtilleryStrikeChannelComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMArtilleryStrikeChannelComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMArtilleryStrikeChannelComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMArtilleryStrikeChannelComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMArtilleryStrikeChannelComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMArtilleryStrikeChannelComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMArtilleryStrikeChannelComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMArtilleryStrikeChannelComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMArtilleryStrikeChannelComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMArtilleryStrikeChannelComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMArtilleryStrikeChannelComponent.DynamicScriptComponent._isValid (Runtime property descriptor)