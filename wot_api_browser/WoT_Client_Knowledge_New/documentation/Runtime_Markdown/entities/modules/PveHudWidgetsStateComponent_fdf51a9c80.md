# PveHudWidgetsStateComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/PveHudWidgetsStateComponent
- **Objects:** 23
- **Updated:** 2026-12-02 10:57:02

## Objects

### PveHudWidgetsStateComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/PveHudWidgetsStateComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "EVENT_BUS_SCOPE", 
    "HasCtxEvent", 
    "PveHudWidgetHasCtxEvent", 
    "PveHudWidgetsStateComponent", 
    "WidgetType", 
    "_logger", 
    "absolute_import", 
    "g_eventBus", 
    "getPveHudLogger", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### PveHudWidgetsStateComponent.DynamicScriptComponent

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

**Additional Topics:** User Interface, Equipment and Consumables

### PveHudWidgetsStateComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveHudWidgetsStateComponent.DynamicScriptComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### PveHudWidgetsStateComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PveHudWidgetsStateComponent.DynamicScriptComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### PveHudWidgetsStateComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PveHudWidgetsStateComponent.DynamicScriptComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### PveHudWidgetsStateComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveHudWidgetsStateComponent.DynamicScriptComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### PveHudWidgetsStateComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PveHudWidgetsStateComponent.DynamicScriptComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### PveHudWidgetsStateComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveHudWidgetsStateComponent.DynamicScriptComponent"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables

### PveHudWidgetsStateComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveHudWidgetsStateComponent.DynamicScriptComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### PveHudWidgetsStateComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PveHudWidgetsStateComponent.DynamicScriptComponent"
}

**Additional Topics:** User Interface, BigWorld Engine, Equipment and Consumables

### PveHudWidgetsStateComponent.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### PveHudWidgetsStateComponent.HasCtxEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### PveHudWidgetsStateComponent.PveHudWidgetHasCtxEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANGE_STATE", 
    "INIT_STATE", 
    "RESTORE_STATE", 
    "UPDATE_STATE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### PveHudWidgetsStateComponent.PveHudWidgetsStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onAvatarReady", 
    "_sendEvent", 
    "changeState", 
    "initState", 
    "updateState"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### PveHudWidgetsStateComponent.PveHudWidgetsStateComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveHudWidgetsStateComponent.PveHudWidgetsStateComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### PveHudWidgetsStateComponent.PveHudWidgetsStateComponent._sendEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eventType, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveHudWidgetsStateComponent.PveHudWidgetsStateComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### PveHudWidgetsStateComponent.PveHudWidgetsStateComponent.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveHudWidgetsStateComponent.PveHudWidgetsStateComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### PveHudWidgetsStateComponent.PveHudWidgetsStateComponent.initState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveHudWidgetsStateComponent.PveHudWidgetsStateComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### PveHudWidgetsStateComponent.PveHudWidgetsStateComponent.updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveHudWidgetsStateComponent.PveHudWidgetsStateComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### PveHudWidgetsStateComponent.WidgetType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ALLY_LIST", 
    "BATTLE_COMMUNICATION", 
    "CHAT", 
    "COUNTDOWN", 
    "ENEMY_LIST", 
    "MINIMAP", 
    "PRIMARY_OBJECTIVE", 
    "PROGRESS_COUNTER", 
    "RESPAWN_HUD", 
    "SECONDARY_OBJECTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### PveHudWidgetsStateComponent.WidgetType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "PveHudWidgetsStateComponent.WidgetType"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### PveHudWidgetsStateComponent._logger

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

**Additional Topics:** User Interface, Equipment and Consumables, Logging and Diagnostics

### PveHudWidgetsStateComponent.getPveHudLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Logging and Diagnostics

## Relationships

- PveHudWidgetsStateComponent.PveHudWidgetsStateComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- PveHudWidgetsStateComponent.PveHudWidgetsStateComponent - **DECLARES_METHOD** -> PveHudWidgetsStateComponent.PveHudWidgetsStateComponent.changeState (Runtime class dictionary)
- PveHudWidgetsStateComponent.PveHudWidgetsStateComponent - **DECLARES_METHOD** -> PveHudWidgetsStateComponent.PveHudWidgetsStateComponent._onAvatarReady (Runtime class dictionary)
- PveHudWidgetsStateComponent.PveHudWidgetsStateComponent - **DECLARES_METHOD** -> PveHudWidgetsStateComponent.PveHudWidgetsStateComponent.initState (Runtime class dictionary)
- PveHudWidgetsStateComponent.PveHudWidgetsStateComponent - **DECLARES_METHOD** -> PveHudWidgetsStateComponent.PveHudWidgetsStateComponent.updateState (Runtime class dictionary)
- PveHudWidgetsStateComponent.PveHudWidgetsStateComponent - **DECLARES_METHOD** -> PveHudWidgetsStateComponent.PveHudWidgetsStateComponent._sendEvent (Runtime class dictionary)
- PveHudWidgetsStateComponent.WidgetType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- PveHudWidgetsStateComponent.WidgetType - **DECLARES_METHOD** -> PveHudWidgetsStateComponent.WidgetType._member_type_ (Runtime class dictionary)
- PveHudWidgetsStateComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- PveHudWidgetsStateComponent.DynamicScriptComponent - **DECLARES_METHOD** -> PveHudWidgetsStateComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- PveHudWidgetsStateComponent.DynamicScriptComponent - **DECLARES_METHOD** -> PveHudWidgetsStateComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- PveHudWidgetsStateComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> PveHudWidgetsStateComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- PveHudWidgetsStateComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> PveHudWidgetsStateComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- PveHudWidgetsStateComponent.DynamicScriptComponent - **DECLARES_METHOD** -> PveHudWidgetsStateComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- PveHudWidgetsStateComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> PveHudWidgetsStateComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- PveHudWidgetsStateComponent.DynamicScriptComponent - **DECLARES_METHOD** -> PveHudWidgetsStateComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- PveHudWidgetsStateComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> PveHudWidgetsStateComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- PveHudWidgetsStateComponent.PveHudWidgetHasCtxEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- PveHudWidgetsStateComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- PveHudWidgetsStateComponent.HasCtxEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- PveHudWidgetsStateComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- PveHudWidgetsStateComponent.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)