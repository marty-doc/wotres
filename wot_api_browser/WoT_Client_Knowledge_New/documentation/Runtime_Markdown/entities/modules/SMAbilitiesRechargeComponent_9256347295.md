# SMAbilitiesRechargeComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/SMAbilitiesRechargeComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:03

## Objects

### SMAbilitiesRechargeComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/SMAbilitiesRechargeComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "SMAbilitiesRechargeComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMAbilitiesRechargeComponent.DynamicScriptComponent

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

### SMAbilitiesRechargeComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMAbilitiesRechargeComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMAbilitiesRechargeComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesRechargeComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMAbilitiesRechargeComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesRechargeComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMAbilitiesRechargeComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMAbilitiesRechargeComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMAbilitiesRechargeComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesRechargeComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMAbilitiesRechargeComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMAbilitiesRechargeComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### SMAbilitiesRechargeComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMAbilitiesRechargeComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMAbilitiesRechargeComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesRechargeComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### SMAbilitiesRechargeComponent.SMAbilitiesRechargeComponent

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

- SMAbilitiesRechargeComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMAbilitiesRechargeComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMAbilitiesRechargeComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMAbilitiesRechargeComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMAbilitiesRechargeComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMAbilitiesRechargeComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMAbilitiesRechargeComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMAbilitiesRechargeComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMAbilitiesRechargeComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMAbilitiesRechargeComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMAbilitiesRechargeComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMAbilitiesRechargeComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMAbilitiesRechargeComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMAbilitiesRechargeComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMAbilitiesRechargeComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMAbilitiesRechargeComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMAbilitiesRechargeComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- SMAbilitiesRechargeComponent.SMAbilitiesRechargeComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)