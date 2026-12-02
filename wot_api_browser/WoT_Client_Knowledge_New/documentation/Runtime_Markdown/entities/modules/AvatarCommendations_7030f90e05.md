# AvatarCommendations

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarCommendations
- **Objects:** 30
- **Updated:** 2026-12-02 10:56:37

## Objects

### AvatarCommendations

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarCommendations.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AccountCommands", 
    "AvatarCommendations", 
    "CommendationsState", 
    "DynamicScriptComponent", 
    "Event", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables

### AvatarCommendations.AvatarCommendations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clearMessageState", 
    "getMessageStateForVehID", 
    "onDestroy", 
    "sendCommendation", 
    "setNested_commendationsState", 
    "set_commendationsState", 
    "updateMessageStateMap"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### AvatarCommendations.AvatarCommendations.clearMessageState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarCommendations.AvatarCommendations"
}

**Additional Topics:** Equipment and Consumables

### AvatarCommendations.AvatarCommendations.getMessageStateForVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarCommendations.AvatarCommendations"
}

**Additional Topics:** Equipment and Consumables

### AvatarCommendations.AvatarCommendations.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarCommendations.AvatarCommendations"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### AvatarCommendations.AvatarCommendations.sendCommendation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, recipientID, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarCommendations.AvatarCommendations"
}

**Additional Topics:** Equipment and Consumables

### AvatarCommendations.AvatarCommendations.setNested_commendationsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path, oldState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarCommendations.AvatarCommendations"
}

**Additional Topics:** Equipment and Consumables

### AvatarCommendations.AvatarCommendations.set_commendationsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarCommendations.AvatarCommendations"
}

**Additional Topics:** Equipment and Consumables

### AvatarCommendations.AvatarCommendations.updateMessageStateMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarCommendations.AvatarCommendations"
}

**Additional Topics:** Equipment and Consumables

### AvatarCommendations.CommendationsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "MUTUAL", 
    "RECEIVED", 
    "SENT", 
    "UNSENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_transitionStateOnReceive", 
    "_transitionStateOnSend", 
    "_value2member_map_", 
    "canSend", 
    "isReceived", 
    "isSent", 
    "transition"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### AvatarCommendations.CommendationsState._member_type_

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
  "owner_class": "AvatarCommendations.CommendationsState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### AvatarCommendations.CommendationsState._transitionStateOnReceive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarCommendations.CommendationsState"
}

**Additional Topics:** Equipment and Consumables

### AvatarCommendations.CommendationsState._transitionStateOnSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarCommendations.CommendationsState"
}

**Additional Topics:** Equipment and Consumables

### AvatarCommendations.CommendationsState.canSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarCommendations.CommendationsState"
}

**Additional Topics:** Equipment and Consumables

### AvatarCommendations.CommendationsState.isReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarCommendations.CommendationsState"
}

**Additional Topics:** Equipment and Consumables

### AvatarCommendations.CommendationsState.isSent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarCommendations.CommendationsState"
}

**Additional Topics:** Equipment and Consumables

### AvatarCommendations.CommendationsState.transition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSender)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarCommendations.CommendationsState"
}

**Additional Topics:** Equipment and Consumables

### AvatarCommendations.DynamicScriptComponent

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

### AvatarCommendations.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarCommendations.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarCommendations.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarCommendations.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarCommendations.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarCommendations.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarCommendations.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarCommendations.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarCommendations.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarCommendations.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarCommendations.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarCommendations.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### AvatarCommendations.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarCommendations.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarCommendations.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarCommendations.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### AvatarCommendations.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### AvatarCommendations.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarCommendations.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### AvatarCommendations.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### AvatarCommendations._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

## Relationships

- AvatarCommendations - **IMPORTS** -> logging (Runtime module namespace reference)
- AvatarCommendations - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AvatarCommendations.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AvatarCommendations.DynamicScriptComponent - **DECLARES_METHOD** -> AvatarCommendations.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- AvatarCommendations.DynamicScriptComponent - **DECLARES_METHOD** -> AvatarCommendations.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- AvatarCommendations.DynamicScriptComponent - **DECLARES_PROPERTY** -> AvatarCommendations.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- AvatarCommendations.DynamicScriptComponent - **DECLARES_PROPERTY** -> AvatarCommendations.DynamicScriptComponent.spaceID (Runtime property descriptor)
- AvatarCommendations.DynamicScriptComponent - **DECLARES_METHOD** -> AvatarCommendations.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- AvatarCommendations.DynamicScriptComponent - **DECLARES_PROPERTY** -> AvatarCommendations.DynamicScriptComponent.keyName (Runtime property descriptor)
- AvatarCommendations.DynamicScriptComponent - **DECLARES_METHOD** -> AvatarCommendations.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- AvatarCommendations.DynamicScriptComponent - **DECLARES_PROPERTY** -> AvatarCommendations.DynamicScriptComponent._isValid (Runtime property descriptor)
- AvatarCommendations.CommendationsState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- AvatarCommendations.CommendationsState - **DECLARES_METHOD** -> AvatarCommendations.CommendationsState._member_type_ (Runtime class dictionary)
- AvatarCommendations.CommendationsState - **DECLARES_METHOD** -> AvatarCommendations.CommendationsState.canSend (Runtime class dictionary)
- AvatarCommendations.CommendationsState - **DECLARES_PROPERTY** -> AvatarCommendations.CommendationsState.isReceived (Runtime property descriptor)
- AvatarCommendations.CommendationsState - **DECLARES_PROPERTY** -> AvatarCommendations.CommendationsState.isSent (Runtime property descriptor)
- AvatarCommendations.CommendationsState - **DECLARES_METHOD** -> AvatarCommendations.CommendationsState._transitionStateOnSend (Runtime class dictionary)
- AvatarCommendations.CommendationsState - **DECLARES_METHOD** -> AvatarCommendations.CommendationsState.transition (Runtime class dictionary)
- AvatarCommendations.CommendationsState - **DECLARES_METHOD** -> AvatarCommendations.CommendationsState._transitionStateOnReceive (Runtime class dictionary)
- AvatarCommendations.AvatarCommendations - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- AvatarCommendations.AvatarCommendations - **DECLARES_METHOD** -> AvatarCommendations.AvatarCommendations.clearMessageState (Runtime class dictionary)
- AvatarCommendations.AvatarCommendations - **DECLARES_METHOD** -> AvatarCommendations.AvatarCommendations.getMessageStateForVehID (Runtime class dictionary)
- AvatarCommendations.AvatarCommendations - **DECLARES_METHOD** -> AvatarCommendations.AvatarCommendations.set_commendationsState (Runtime class dictionary)
- AvatarCommendations.AvatarCommendations - **DECLARES_METHOD** -> AvatarCommendations.AvatarCommendations.setNested_commendationsState (Runtime class dictionary)
- AvatarCommendations.AvatarCommendations - **DECLARES_METHOD** -> AvatarCommendations.AvatarCommendations.onDestroy (Runtime class dictionary)
- AvatarCommendations.AvatarCommendations - **DECLARES_METHOD** -> AvatarCommendations.AvatarCommendations.updateMessageStateMap (Runtime class dictionary)
- AvatarCommendations.AvatarCommendations - **DECLARES_METHOD** -> AvatarCommendations.AvatarCommendations.sendCommendation (Runtime class dictionary)
- AvatarCommendations - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- AvatarCommendations.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- AvatarCommendations.Event - **DECLARES_METHOD** -> AvatarCommendations.Event.clear (Runtime class dictionary)