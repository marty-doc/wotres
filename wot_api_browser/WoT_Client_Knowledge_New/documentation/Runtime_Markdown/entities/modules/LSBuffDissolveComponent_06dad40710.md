# LSBuffDissolveComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSBuffDissolveComponent
- **Objects:** 23
- **Updated:** 2026-12-02 10:56:56

## Objects

### LSBuffDissolveComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSBuffDissolveComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "DissolveUpdater", 
    "DynamicScriptComponent", 
    "FloatParam", 
    "LSBuffDissolveComponent", 
    "absolute_import", 
    "clamp", 
    "clamp01", 
    "division", 
    "groupComponent", 
    "partial", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffDissolveComponent.DissolveUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "UPDATE_RATE", 
    "_updateDissolve", 
    "appearanceRef", 
    "componentRef", 
    "dissolveFactor", 
    "dissolveFashions", 
    "dissolveHandler", 
    "entityRef", 
    "fadeInTime", 
    "fadeOutTime", 
    "maxDissolveFactor", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffDissolveComponent.DissolveUpdater._updateDissolve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, updater)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffDissolveComponent.DissolveUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffDissolveComponent.DissolveUpdater.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffDissolveComponent.DissolveUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffDissolveComponent.DissolveUpdater.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffDissolveComponent.DissolveUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffDissolveComponent.DynamicScriptComponent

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

### LSBuffDissolveComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffDissolveComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffDissolveComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDissolveComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffDissolveComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDissolveComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffDissolveComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffDissolveComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffDissolveComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDissolveComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffDissolveComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffDissolveComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LSBuffDissolveComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffDissolveComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffDissolveComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDissolveComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### LSBuffDissolveComponent.FloatParam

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

### LSBuffDissolveComponent.LSBuffDissolveComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffDissolveComponent.LSBuffDissolveComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffDissolveComponent.LSBuffDissolveComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### LSBuffDissolveComponent.LSBuffDissolveComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffDissolveComponent.LSBuffDissolveComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffDissolveComponent.LSBuffDissolveComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffDissolveComponent.LSBuffDissolveComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LSBuffDissolveComponent.clamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (minVal, maxVal, val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffDissolveComponent.clamp01

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffDissolveComponent.groupComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**specs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffDissolveComponent.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- LSBuffDissolveComponent.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSBuffDissolveComponent.DissolveUpdater - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSBuffDissolveComponent.DissolveUpdater - **DECLARES_METHOD** -> LSBuffDissolveComponent.DissolveUpdater.stop (Runtime class dictionary)
- LSBuffDissolveComponent.DissolveUpdater - **DECLARES_METHOD** -> LSBuffDissolveComponent.DissolveUpdater.start (Runtime class dictionary)
- LSBuffDissolveComponent.DissolveUpdater - **DECLARES_METHOD** -> LSBuffDissolveComponent.DissolveUpdater._updateDissolve (Runtime class dictionary)
- LSBuffDissolveComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffDissolveComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffDissolveComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffDissolveComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffDissolveComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffDissolveComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffDissolveComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffDissolveComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffDissolveComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffDissolveComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffDissolveComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffDissolveComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffDissolveComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffDissolveComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffDissolveComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffDissolveComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffDissolveComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffDissolveComponent.LSBuffDissolveComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBuffDissolveComponent.LSBuffDissolveComponent - **DECLARES_METHOD** -> LSBuffDissolveComponent.LSBuffDissolveComponent._onAvatarReady (Runtime class dictionary)
- LSBuffDissolveComponent.LSBuffDissolveComponent - **DECLARES_METHOD** -> LSBuffDissolveComponent.LSBuffDissolveComponent._onAppearanceReady (Runtime class dictionary)
- LSBuffDissolveComponent.LSBuffDissolveComponent - **DECLARES_METHOD** -> LSBuffDissolveComponent.LSBuffDissolveComponent.onDestroy (Runtime class dictionary)
- LSBuffDissolveComponent - **IMPORTS** -> weakref (Runtime module namespace reference)
- LSBuffDissolveComponent.FloatParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffDissolveComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)