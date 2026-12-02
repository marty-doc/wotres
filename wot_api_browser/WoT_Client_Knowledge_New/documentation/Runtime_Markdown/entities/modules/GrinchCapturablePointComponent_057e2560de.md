# GrinchCapturablePointComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/GrinchCapturablePointComponent
- **Objects:** 56
- **Updated:** 2026-12-02 10:56:52

## Objects

### GrinchCapturablePointComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchCapturablePointComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "CapturablePointCommonDescr", 
    "CapturablePointEvent", 
    "DynamicScriptComponent", 
    "DynamicScriptComponentStub", 
    "EVENT_BUS_SCOPE", 
    "EventPriority", 
    "GRINCH_OCCUPANCY_COMPONENT_KEY", 
    "GrinchCapturablePointComponent", 
    "GrinchCapturablePointComponentDescr", 
    "GrinchOccupancyState", 
    "GrinchOwnershipState", 
    "IS_EDITOR", 
    "TYPE_CHECKING", 
    "_ComponentBase", 
    "absolute_import", 
    "capturablePointEventWrapper", 
    "division", 
    "g_eventBus", 
    "makeCallbackWeak", 
    "nextTick", 
    "registerReplicableComponent", 
    "wraps"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.CapturablePointCommonDescr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "capturablePointName", 
    "category", 
    "domain", 
    "maxPoints", 
    "pointsForInvader", 
    "rollbackPoints", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.CapturablePointCommonDescr.capturablePointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.CapturablePointCommonDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.CapturablePointCommonDescr.maxPoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.CapturablePointCommonDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.CapturablePointCommonDescr.pointsForInvader

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.CapturablePointCommonDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.CapturablePointCommonDescr.rollbackPoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.CapturablePointCommonDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.CapturablePointCommonDescr.trigger

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.CapturablePointCommonDescr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.CapturablePointEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CAPTURABLE_POINT_UPDATE", 
    "INIT_CAPTURABLE_POINT", 
    "UPDATE_REQUEST"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### GrinchCapturablePointComponent.DynamicScriptComponent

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

### GrinchCapturablePointComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchCapturablePointComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchCapturablePointComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchCapturablePointComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchCapturablePointComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.DynamicScriptComponentStub

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### GrinchCapturablePointComponent.EventPriority

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "HIGH", 
    "LOW", 
    "VERY_LOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### GrinchCapturablePointComponent.GRINCH_OCCUPANCY_COMPONENT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinchCapturePointOccupancyComponent

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.GrinchCapturablePointComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_onUpdateRequested", 
    "_sendEvent", 
    "calculateEstTimeLeft", 
    "calculatePercentage", 
    "calculatePointsPerSecond", 
    "capturablePointName", 
    "editorTitle", 
    "maxPoints", 
    "onDestroy", 
    "pointsForInvader", 
    "rollbackPoints", 
    "set_capturablePointOwnerTeam", 
    "set_currentPoints", 
    "set_invadersCount", 
    "set_invadingTeam", 
    "set_isContested", 
    "set_ownershipState", 
    "trigger"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent", 
    "GrinchCapturablePointComponent.GrinchCapturablePointComponentDescr"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.GrinchCapturablePointComponent._onUpdateRequested

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### GrinchCapturablePointComponent.GrinchCapturablePointComponent._sendEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.calculateEstTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.calculatePercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.calculatePointsPerSecond

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_capturablePointOwnerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_currentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_invadersCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_invadingTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_isContested

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_ownershipState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.trigger

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.GrinchCapturablePointComponentDescr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "grinch_common.cgf.capturable_point.GrinchCapturablePointComponentDescr"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.GrinchOccupancyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CONTESTED", 
    "EMPTY", 
    "OCCUPIED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.GrinchOccupancyState._member_type_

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
  "owner_class": "GrinchCapturablePointComponent.GrinchOccupancyState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### GrinchCapturablePointComponent.GrinchOwnershipState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CAPTURED", 
    "NEUTRAL", 
    "READY_FOR_RECAPTURING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.GrinchOwnershipState._member_type_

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
  "owner_class": "GrinchCapturablePointComponent.GrinchOwnershipState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### GrinchCapturablePointComponent.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent._ComponentBase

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

### GrinchCapturablePointComponent._ComponentBase._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent._ComponentBase"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent._ComponentBase._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchCapturablePointComponent._ComponentBase"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent._ComponentBase._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchCapturablePointComponent._ComponentBase"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent._ComponentBase._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent._ComponentBase"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent._ComponentBase.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchCapturablePointComponent._ComponentBase"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent._ComponentBase.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent._ComponentBase"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### GrinchCapturablePointComponent._ComponentBase.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturablePointComponent._ComponentBase"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent._ComponentBase.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchCapturablePointComponent._ComponentBase"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.capturablePointEventWrapper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### GrinchCapturablePointComponent.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### GrinchCapturablePointComponent.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### GrinchCapturablePointComponent.registerReplicableComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturablePointComponent.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- GrinchCapturablePointComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchCapturablePointComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchCapturablePointComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchCapturablePointComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchCapturablePointComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchCapturablePointComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchCapturablePointComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchCapturablePointComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchCapturablePointComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchCapturablePointComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchCapturablePointComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchCapturablePointComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchCapturablePointComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchCapturablePointComponent.GrinchOccupancyState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- GrinchCapturablePointComponent.GrinchOccupancyState - **DECLARES_METHOD** -> GrinchCapturablePointComponent.GrinchOccupancyState._member_type_ (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponentDescr - **INHERITS** -> grinch_common.cgf.capturable_point.GrinchCapturablePointComponentDescr (Runtime class __bases__)
- GrinchCapturablePointComponent.EventPriority - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GrinchCapturablePointComponent._ComponentBase - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchCapturablePointComponent._ComponentBase - **DECLARES_METHOD** -> GrinchCapturablePointComponent._ComponentBase._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchCapturablePointComponent._ComponentBase - **DECLARES_METHOD** -> GrinchCapturablePointComponent._ComponentBase._onAvatarReady (Runtime class dictionary)
- GrinchCapturablePointComponent._ComponentBase - **DECLARES_PROPERTY** -> GrinchCapturablePointComponent._ComponentBase._isAvatarReady (Runtime property descriptor)
- GrinchCapturablePointComponent._ComponentBase - **DECLARES_PROPERTY** -> GrinchCapturablePointComponent._ComponentBase.spaceID (Runtime property descriptor)
- GrinchCapturablePointComponent._ComponentBase - **DECLARES_METHOD** -> GrinchCapturablePointComponent._ComponentBase.onDestroy (Runtime class dictionary)
- GrinchCapturablePointComponent._ComponentBase - **DECLARES_PROPERTY** -> GrinchCapturablePointComponent._ComponentBase.keyName (Runtime property descriptor)
- GrinchCapturablePointComponent._ComponentBase - **DECLARES_METHOD** -> GrinchCapturablePointComponent._ComponentBase.onLeaveWorld (Runtime class dictionary)
- GrinchCapturablePointComponent._ComponentBase - **DECLARES_PROPERTY** -> GrinchCapturablePointComponent._ComponentBase._isValid (Runtime property descriptor)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent - **INHERITS** -> GrinchCapturablePointComponent.GrinchCapturablePointComponentDescr (Runtime class __bases__)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_invadersCount (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_currentPoints (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.GrinchCapturablePointComponent._onUpdateRequested (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.GrinchCapturablePointComponent.calculatePointsPerSecond (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_ownershipState (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.GrinchCapturablePointComponent._sendEvent (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_isContested (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.GrinchCapturablePointComponent.onDestroy (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.GrinchCapturablePointComponent.trigger (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_invadingTeam (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_capturablePointOwnerTeam (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.GrinchCapturablePointComponent.calculatePercentage (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent - **DECLARES_METHOD** -> GrinchCapturablePointComponent.GrinchCapturablePointComponent.calculateEstTimeLeft (Runtime class dictionary)
- GrinchCapturablePointComponent.CapturablePointEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- GrinchCapturablePointComponent.CapturablePointCommonDescr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GrinchCapturablePointComponent.CapturablePointCommonDescr - **DECLARES_METHOD** -> GrinchCapturablePointComponent.CapturablePointCommonDescr.pointsForInvader (Runtime class dictionary)
- GrinchCapturablePointComponent.CapturablePointCommonDescr - **DECLARES_METHOD** -> GrinchCapturablePointComponent.CapturablePointCommonDescr.trigger (Runtime class dictionary)
- GrinchCapturablePointComponent.CapturablePointCommonDescr - **DECLARES_METHOD** -> GrinchCapturablePointComponent.CapturablePointCommonDescr.rollbackPoints (Runtime class dictionary)
- GrinchCapturablePointComponent.CapturablePointCommonDescr - **DECLARES_METHOD** -> GrinchCapturablePointComponent.CapturablePointCommonDescr.maxPoints (Runtime class dictionary)
- GrinchCapturablePointComponent.CapturablePointCommonDescr - **DECLARES_METHOD** -> GrinchCapturablePointComponent.CapturablePointCommonDescr.capturablePointName (Runtime class dictionary)
- GrinchCapturablePointComponent.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GrinchCapturablePointComponent.GrinchOwnershipState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- GrinchCapturablePointComponent.GrinchOwnershipState - **DECLARES_METHOD** -> GrinchCapturablePointComponent.GrinchOwnershipState._member_type_ (Runtime class dictionary)
- GrinchCapturablePointComponent.DynamicScriptComponentStub - **INHERITS** -> __builtin__.object (Runtime class __bases__)