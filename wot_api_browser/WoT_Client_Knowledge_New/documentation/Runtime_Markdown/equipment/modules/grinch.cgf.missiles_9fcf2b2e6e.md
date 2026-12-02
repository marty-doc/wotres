# grinch.cgf.missiles

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.cgf.missiles
- **Objects:** 26
- **Updated:** 2026-12-02 11:00:10

## Objects

### grinch.cgf.missiles

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/cgf/missiles.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CGF", 
    "CallbackDelayer", 
    "Dict", 
    "GrinchMissileLauncherComponent", 
    "LAUNCHER_CONTROLLER_COMPONENT_NAME", 
    "LOG_DEBUG", 
    "MissileLauncherStatuses", 
    "MissileLauncherSystem", 
    "Optional", 
    "absolute_import", 
    "getVehicleFromGO"
  ]
}

### grinch.cgf.missiles.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### grinch.cgf.missiles.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.missiles.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### grinch.cgf.missiles.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.missiles.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### grinch.cgf.missiles.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.missiles.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### grinch.cgf.missiles.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.missiles.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers, Timers and Scheduling

### grinch.cgf.missiles.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.missiles.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### grinch.cgf.missiles.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.missiles.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### grinch.cgf.missiles.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### grinch.cgf.missiles.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.missiles.Dict"
}

### grinch.cgf.missiles.GrinchMissileLauncherComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "currentState", 
    "domain", 
    "editorTitle", 
    "setState", 
    "updateVisual"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.missiles.GrinchMissileLauncherComponent.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.missiles.GrinchMissileLauncherComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.missiles.GrinchMissileLauncherComponent.updateVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, targetingComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.missiles.GrinchMissileLauncherComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.missiles.LAUNCHER_CONTROLLER_COMPONENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

launcher_controller

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.missiles.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### grinch.cgf.missiles.MissileLauncherStatuses

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CANCEL_PREPARING", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "SHOT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch.cgf.missiles.MissileLauncherStatuses._member_type_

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
  "owner_class": "grinch.cgf.missiles.MissileLauncherStatuses"
}

**Additional Topics:** Localization and Text

### grinch.cgf.missiles.MissileLauncherSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Created", 
    "LauncherAccess", 
    "Reactions", 
    "Removed", 
    "_UPDATE_PERIOD", 
    "_getMissileLauncherCache", 
    "_onStateChanged", 
    "_processVehicleGOs", 
    "_removeFromMap", 
    "_unsubscribe", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.missiles.MissileLauncherSystem._getMissileLauncherCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.missiles.MissileLauncherSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.missiles.MissileLauncherSystem._onStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.missiles.MissileLauncherSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.missiles.MissileLauncherSystem._processVehicleGOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.missiles.MissileLauncherSystem"
}

**Additional Topics:** Platform and System Integration, Vehicles

### grinch.cgf.missiles.MissileLauncherSystem._removeFromMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.missiles.MissileLauncherSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.missiles.MissileLauncherSystem._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.missiles.MissileLauncherSystem"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### grinch.cgf.missiles.MissileLauncherSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.missiles.MissileLauncherSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.missiles.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.cgf.missiles.getVehicleFromGO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, gameObject)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

## Relationships

- grinch.cgf.missiles - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch.cgf.missiles.GrinchMissileLauncherComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.missiles.GrinchMissileLauncherComponent - **DECLARES_METHOD** -> grinch.cgf.missiles.GrinchMissileLauncherComponent.updateVisual (Runtime class dictionary)
- grinch.cgf.missiles.GrinchMissileLauncherComponent - **DECLARES_METHOD** -> grinch.cgf.missiles.GrinchMissileLauncherComponent.setState (Runtime class dictionary)
- grinch.cgf.missiles.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- grinch.cgf.missiles.CallbackDelayer - **DECLARES_METHOD** -> grinch.cgf.missiles.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- grinch.cgf.missiles.CallbackDelayer - **DECLARES_METHOD** -> grinch.cgf.missiles.CallbackDelayer.delayCallback (Runtime class dictionary)
- grinch.cgf.missiles.CallbackDelayer - **DECLARES_METHOD** -> grinch.cgf.missiles.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- grinch.cgf.missiles.CallbackDelayer - **DECLARES_METHOD** -> grinch.cgf.missiles.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- grinch.cgf.missiles.CallbackDelayer - **DECLARES_METHOD** -> grinch.cgf.missiles.CallbackDelayer.destroy (Runtime class dictionary)
- grinch.cgf.missiles.CallbackDelayer - **DECLARES_METHOD** -> grinch.cgf.missiles.CallbackDelayer.stopCallback (Runtime class dictionary)
- grinch.cgf.missiles.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- grinch.cgf.missiles.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- grinch.cgf.missiles.Dict - **DECLARES_METHOD** -> grinch.cgf.missiles.Dict._gorg (Runtime class dictionary)
- grinch.cgf.missiles.MissileLauncherSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.missiles.MissileLauncherSystem - **DECLARES_METHOD** -> grinch.cgf.missiles.MissileLauncherSystem._unsubscribe (Runtime class dictionary)
- grinch.cgf.missiles.MissileLauncherSystem - **DECLARES_METHOD** -> grinch.cgf.missiles.MissileLauncherSystem._getMissileLauncherCache (Runtime class dictionary)
- grinch.cgf.missiles.MissileLauncherSystem - **DECLARES_METHOD** -> grinch.cgf.missiles.MissileLauncherSystem.update (Runtime class dictionary)
- grinch.cgf.missiles.MissileLauncherSystem - **DECLARES_METHOD** -> grinch.cgf.missiles.MissileLauncherSystem._onStateChanged (Runtime class dictionary)
- grinch.cgf.missiles.MissileLauncherSystem - **DECLARES_METHOD** -> grinch.cgf.missiles.MissileLauncherSystem._processVehicleGOs (Runtime class dictionary)
- grinch.cgf.missiles.MissileLauncherSystem - **DECLARES_METHOD** -> grinch.cgf.missiles.MissileLauncherSystem._removeFromMap (Runtime class dictionary)
- grinch.cgf.missiles.MissileLauncherStatuses - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- grinch.cgf.missiles.MissileLauncherStatuses - **DECLARES_METHOD** -> grinch.cgf.missiles.MissileLauncherStatuses._member_type_ (Runtime class dictionary)