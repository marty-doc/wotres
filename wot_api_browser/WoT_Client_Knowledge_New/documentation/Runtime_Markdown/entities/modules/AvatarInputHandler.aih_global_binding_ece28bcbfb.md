# AvatarInputHandler.aih_global_binding

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarInputHandler.aih_global_binding
- **Objects:** 27
- **Updated:** 2026-12-02 10:56:40

## Objects

### AvatarInputHandler.aih_global_binding

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/aih_global_binding.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BINDING_ID", 
    "CTRL_MODE_NAME", 
    "DEFAULT_GUN_MARKER_STATE", 
    "GUN_MARKER_FLAG", 
    "Math", 
    "STRATEGIC_CAMERA", 
    "SoftException", 
    "_DEFAULT_VALUES", 
    "_FLOAT_EPSILON", 
    "_GlobalDataDescriptor", 
    "_Observable", 
    "_ObservableVector2", 
    "_logger", 
    "absolute_import", 
    "bindRO", 
    "bindRW", 
    "clear", 
    "logging", 
    "subscribe", 
    "unsubscribe", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.aih_global_binding.BINDING_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AIM_OFFSET", 
    "CLIENT_GUN_MARKER_DATA_PROVIDER", 
    "CLIENT_GUN_MARKER_STATE", 
    "CLIENT_SPG_GUN_MARKER_DATA_PROVIDER", 
    "CTRL_MODE_NAME", 
    "DUAL_ACC_GUN_MARKER_DATA_PROVIDER", 
    "DUAL_ACC_GUN_MARKER_STATE", 
    "GUN_MARKERS_FLAGS", 
    "MULTI_GUN_COLLISIONS", 
    "RANGE", 
    "SERVER_GUN_MARKER_DATA_PROVIDER", 
    "SERVER_GUN_MARKER_STATE", 
    "SERVER_SPG_GUN_MARKER_DATA_PROVIDER", 
    "SPG_SHOTS_INDICATOR_STATE", 
    "STRATEGIC_CAMERA", 
    "ZOOM_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.aih_global_binding.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.aih_global_binding.DEFAULT_GUN_MARKER_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "aih_constants.GunMarkerState"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.aih_global_binding.GUN_MARKER_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ARTY_HIT_ENABLED", 
    "CLIENT_MODE_ENABLED", 
    "CONTROL_ENABLED", 
    "SERVER_MODE_ENABLED", 
    "UNDEFINED", 
    "VIDEO_MODE_ENABLED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.aih_global_binding.STRATEGIC_CAMERA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AERIAL", 
    "DEFAULT", 
    "TRAJECTORY"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.aih_global_binding.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.aih_global_binding._FLOAT_EPSILON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.003

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.aih_global_binding._GlobalDataDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_GlobalDataDescriptor__bindingID", 
    "_GlobalDataDescriptor__reader", 
    "_GlobalDataDescriptor__storage", 
    "_GlobalDataDescriptor__writer", 
    "clear", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Python API and Object Model

### AvatarInputHandler.aih_global_binding._GlobalDataDescriptor.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.aih_global_binding._GlobalDataDescriptor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Python API and Object Model

### AvatarInputHandler.aih_global_binding._GlobalDataDescriptor.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bindingID, subscriber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.aih_global_binding._GlobalDataDescriptor"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Controls and Input, Python API and Object Model

### AvatarInputHandler.aih_global_binding._GlobalDataDescriptor.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bindingID, subscriber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.aih_global_binding._GlobalDataDescriptor"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Controls and Input, Python API and Object Model

### AvatarInputHandler.aih_global_binding._Observable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_isChanged", 
    "change", 
    "clear", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.aih_global_binding._Observable._isChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.aih_global_binding._Observable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.aih_global_binding._Observable.change

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.aih_global_binding._Observable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.aih_global_binding._Observable.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.aih_global_binding._Observable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.aih_global_binding._Observable.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscriber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.aih_global_binding._Observable"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Controls and Input

### AvatarInputHandler.aih_global_binding._Observable.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscriber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.aih_global_binding._Observable"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Controls and Input

### AvatarInputHandler.aih_global_binding._ObservableVector2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_isChanged"
  ], 
  "bases": [
    "AvatarInputHandler.aih_global_binding._Observable"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.aih_global_binding._ObservableVector2._isChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.aih_global_binding._ObservableVector2"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.aih_global_binding._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.aih_global_binding.bindRO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bindingID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.aih_global_binding.bindRW

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bindingID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.aih_global_binding.clear

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.aih_global_binding.subscribe

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bindingID, observer)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Controls and Input

### AvatarInputHandler.aih_global_binding.unsubscribe

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bindingID, observer)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Controls and Input

### AvatarInputHandler.aih_global_binding.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

## Relationships

- AvatarInputHandler.aih_global_binding.GUN_MARKER_FLAG - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.aih_global_binding._Observable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.aih_global_binding._Observable - **DECLARES_METHOD** -> AvatarInputHandler.aih_global_binding._Observable.subscribe (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding._Observable - **DECLARES_METHOD** -> AvatarInputHandler.aih_global_binding._Observable.unsubscribe (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding._Observable - **DECLARES_METHOD** -> AvatarInputHandler.aih_global_binding._Observable.change (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding._Observable - **DECLARES_METHOD** -> AvatarInputHandler.aih_global_binding._Observable.clear (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding._Observable - **DECLARES_METHOD** -> AvatarInputHandler.aih_global_binding._Observable._isChanged (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding._GlobalDataDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.aih_global_binding._GlobalDataDescriptor - **DECLARES_METHOD** -> AvatarInputHandler.aih_global_binding._GlobalDataDescriptor.clear (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding._GlobalDataDescriptor - **DECLARES_METHOD** -> AvatarInputHandler.aih_global_binding._GlobalDataDescriptor.subscribe (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding._GlobalDataDescriptor - **DECLARES_METHOD** -> AvatarInputHandler.aih_global_binding._GlobalDataDescriptor.unsubscribe (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.aih_global_binding.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- AvatarInputHandler.aih_global_binding._ObservableVector2 - **INHERITS** -> AvatarInputHandler.aih_global_binding._Observable (Runtime class __bases__)
- AvatarInputHandler.aih_global_binding._ObservableVector2 - **DECLARES_METHOD** -> AvatarInputHandler.aih_global_binding._ObservableVector2._isChanged (Runtime class dictionary)
- AvatarInputHandler.aih_global_binding - **IMPORTS** -> logging (Runtime module namespace reference)
- AvatarInputHandler.aih_global_binding - **EXPOSES_RUNTIME_INSTANCE** -> aih_constants.GunMarkerState (Instance found in module global namespace)
- AvatarInputHandler.aih_global_binding - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.aih_global_binding - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarInputHandler.aih_global_binding.BINDING_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.aih_global_binding.STRATEGIC_CAMERA - **INHERITS** -> __builtin__.int (Runtime class __bases__)