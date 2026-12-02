# LiveTagsInfoComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LiveTagsInfoComponent
- **Objects:** 15
- **Updated:** 2026-12-02 10:56:59

## Objects

### LiveTagsInfoComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/LiveTagsInfoComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "Event", 
    "LiveTagsInfoComponent", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LiveTagsInfoComponent.DynamicScriptComponent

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

### LiveTagsInfoComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LiveTagsInfoComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LiveTagsInfoComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LiveTagsInfoComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LiveTagsInfoComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LiveTagsInfoComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LiveTagsInfoComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LiveTagsInfoComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LiveTagsInfoComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LiveTagsInfoComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LiveTagsInfoComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LiveTagsInfoComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LiveTagsInfoComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LiveTagsInfoComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LiveTagsInfoComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LiveTagsInfoComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### LiveTagsInfoComponent.Event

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

### LiveTagsInfoComponent.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LiveTagsInfoComponent.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### LiveTagsInfoComponent.LiveTagsInfoComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "set_liveTags"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LiveTagsInfoComponent.LiveTagsInfoComponent.set_liveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LiveTagsInfoComponent.LiveTagsInfoComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LiveTagsInfoComponent._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- LiveTagsInfoComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- LiveTagsInfoComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- LiveTagsInfoComponent.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- LiveTagsInfoComponent.Event - **DECLARES_METHOD** -> LiveTagsInfoComponent.Event.clear (Runtime class dictionary)
- LiveTagsInfoComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LiveTagsInfoComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LiveTagsInfoComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LiveTagsInfoComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LiveTagsInfoComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LiveTagsInfoComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LiveTagsInfoComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LiveTagsInfoComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LiveTagsInfoComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LiveTagsInfoComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LiveTagsInfoComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LiveTagsInfoComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LiveTagsInfoComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LiveTagsInfoComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LiveTagsInfoComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LiveTagsInfoComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LiveTagsInfoComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LiveTagsInfoComponent.LiveTagsInfoComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LiveTagsInfoComponent.LiveTagsInfoComponent - **DECLARES_METHOD** -> LiveTagsInfoComponent.LiveTagsInfoComponent.set_liveTags (Runtime class dictionary)