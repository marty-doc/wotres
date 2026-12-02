# SMDetectionDelayObservableComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Detection and Visibility
- **Identifier:** REPL://module/SMDetectionDelayObservableComponent
- **Objects:** 19
- **Updated:** 2026-12-02 10:57:03

## Objects

### SMDetectionDelayObservableComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/SMDetectionDelayObservableComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AwarenessState", 
    "DynamicScriptComponent", 
    "Event", 
    "SMDetectionDelayObservableComponent", 
    "absolute_import", 
    "viewitems"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### SMDetectionDelayObservableComponent.AwarenessState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "NOT_SPOTTED", 
    "SPOTTED", 
    "SPOTTING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### SMDetectionDelayObservableComponent.AwarenessState._member_type_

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
  "owner_class": "SMDetectionDelayObservableComponent.AwarenessState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### SMDetectionDelayObservableComponent.DynamicScriptComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### SMDetectionDelayObservableComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMDetectionDelayObservableComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### SMDetectionDelayObservableComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDetectionDelayObservableComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### SMDetectionDelayObservableComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDetectionDelayObservableComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### SMDetectionDelayObservableComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMDetectionDelayObservableComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### SMDetectionDelayObservableComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDetectionDelayObservableComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### SMDetectionDelayObservableComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMDetectionDelayObservableComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### SMDetectionDelayObservableComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMDetectionDelayObservableComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### SMDetectionDelayObservableComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDetectionDelayObservableComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### SMDetectionDelayObservableComponent.Event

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### SMDetectionDelayObservableComponent.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMDetectionDelayObservableComponent.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onAwarenessStateChanged", 
    "onTimersChange", 
    "set_timers"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent.onAwarenessStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent.onTimersChange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent"
}

**Additional Topics:** Timers and Scheduling, Entities and Components, Equipment and Consumables, User Interface

### SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent.set_timers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevValues)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent"
}

**Additional Topics:** Timers and Scheduling, Entities and Components, Equipment and Consumables, User Interface

### SMDetectionDelayObservableComponent.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Timers and Scheduling

## Relationships

- SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent - **DECLARES_METHOD** -> SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent.set_timers (Runtime class dictionary)
- SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent - **DECLARES_METHOD** -> SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent.onTimersChange (Runtime class dictionary)
- SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent - **DECLARES_METHOD** -> SMDetectionDelayObservableComponent.SMDetectionDelayObservableComponent.onAwarenessStateChanged (Runtime class dictionary)
- SMDetectionDelayObservableComponent.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- SMDetectionDelayObservableComponent.Event - **DECLARES_METHOD** -> SMDetectionDelayObservableComponent.Event.clear (Runtime class dictionary)
- SMDetectionDelayObservableComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMDetectionDelayObservableComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMDetectionDelayObservableComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMDetectionDelayObservableComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMDetectionDelayObservableComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMDetectionDelayObservableComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMDetectionDelayObservableComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMDetectionDelayObservableComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMDetectionDelayObservableComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMDetectionDelayObservableComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMDetectionDelayObservableComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMDetectionDelayObservableComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMDetectionDelayObservableComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMDetectionDelayObservableComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMDetectionDelayObservableComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMDetectionDelayObservableComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMDetectionDelayObservableComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- SMDetectionDelayObservableComponent.AwarenessState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- SMDetectionDelayObservableComponent.AwarenessState - **DECLARES_METHOD** -> SMDetectionDelayObservableComponent.AwarenessState._member_type_ (Runtime class dictionary)