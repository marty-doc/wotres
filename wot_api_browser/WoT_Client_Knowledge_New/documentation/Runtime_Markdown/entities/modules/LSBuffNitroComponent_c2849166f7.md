# LSBuffNitroComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSBuffNitroComponent
- **Objects:** 18
- **Updated:** 2026-12-02 10:56:56

## Objects

### LSBuffNitroComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSBuffNitroComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "IntParam", 
    "LSBuffNitroComponent", 
    "_NITRO_APPEARED", 
    "_NITRO_HIDDEN", 
    "absolute_import", 
    "groupComponent", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffNitroComponent.DynamicScriptComponent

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

### LSBuffNitroComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffNitroComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffNitroComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffNitroComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffNitroComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffNitroComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LSBuffNitroComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffNitroComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNitroComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### LSBuffNitroComponent.IntParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffNitroComponent.LSBuffNitroComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onAvatarReady", 
    "_setType", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffNitroComponent.LSBuffNitroComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffNitroComponent.LSBuffNitroComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffNitroComponent.LSBuffNitroComponent._setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nitro)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffNitroComponent.LSBuffNitroComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffNitroComponent.LSBuffNitroComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffNitroComponent.LSBuffNitroComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LSBuffNitroComponent._NITRO_APPEARED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffNitroComponent._NITRO_HIDDEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffNitroComponent.groupComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**specs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- LSBuffNitroComponent.IntParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffNitroComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffNitroComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffNitroComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffNitroComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffNitroComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffNitroComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffNitroComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffNitroComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffNitroComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffNitroComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffNitroComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffNitroComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffNitroComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffNitroComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffNitroComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffNitroComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffNitroComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffNitroComponent - **IMPORTS** -> weakref (Runtime module namespace reference)
- LSBuffNitroComponent.LSBuffNitroComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBuffNitroComponent.LSBuffNitroComponent - **DECLARES_METHOD** -> LSBuffNitroComponent.LSBuffNitroComponent.onDestroy (Runtime class dictionary)
- LSBuffNitroComponent.LSBuffNitroComponent - **DECLARES_METHOD** -> LSBuffNitroComponent.LSBuffNitroComponent._onAvatarReady (Runtime class dictionary)
- LSBuffNitroComponent.LSBuffNitroComponent - **DECLARES_METHOD** -> LSBuffNitroComponent.LSBuffNitroComponent._setType (Runtime class dictionary)