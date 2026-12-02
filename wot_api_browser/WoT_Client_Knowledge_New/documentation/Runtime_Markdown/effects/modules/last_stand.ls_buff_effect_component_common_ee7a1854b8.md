# last_stand.ls_buff_effect_component_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/last_stand.ls_buff_effect_component_common
- **Objects:** 29
- **Updated:** 2026-12-02 11:21:37

## Objects

### last_stand.ls_buff_effect_component_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/ls_buff_effect_component_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "DynamicScriptComponent", 
    "LSBuffEffectComponentCommon", 
    "LSBuffSequenceVisibilityMode", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.CTRL_MODE_NAME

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.ls_buff_effect_component_common.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.ls_buff_effect_component_common.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.ls_buff_effect_component_common.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.ls_buff_effect_component_common.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.ls_buff_effect_component_common.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.ls_buff_effect_component_common.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.ls_buff_effect_component_common.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.ls_buff_effect_component_common.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_LSBuffEffectComponentCommon__checkSniperModeAvailable", 
    "_LSBuffEffectComponentCommon__onCameraChanged", 
    "_SNIPER_MODES", 
    "_activateEffects", 
    "_componentConfigs", 
    "_deactivateEffects", 
    "_isActive", 
    "_isInSniperMode", 
    "_isVehicleObservedByAvatar", 
    "_isVisible", 
    "_needsListenToSniperMode", 
    "_onAvatarReady", 
    "_onAvatarVehicleChanged", 
    "_onSniperModeChanged", 
    "_updateEffectsStatus", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__checkSniperModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._activateEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._componentConfigs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._deactivateEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._isInSniperMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._isVehicleObservedByAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._needsListenToSniperMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visibleTo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._onAvatarVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._onSniperModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._updateEffectsStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### last_stand.ls_buff_effect_component_common.LSBuffSequenceVisibilityMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ALL", 
    "NONE", 
    "OTHERS", 
    "SELF", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Detection and Visibility, Entities and Components, Equipment and Consumables

### last_stand.ls_buff_effect_component_common.LSBuffSequenceVisibilityMode._member_type_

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
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffSequenceVisibilityMode"
}

**Additional Topics:** Battle Modes and Scenarios, Detection and Visibility, Entities and Components, Equipment and Consumables

## Relationships

- last_stand.ls_buff_effect_component_common.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.ls_buff_effect_component_common.LSBuffSequenceVisibilityMode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- last_stand.ls_buff_effect_component_common.LSBuffSequenceVisibilityMode - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.LSBuffSequenceVisibilityMode._member_type_ (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon - **DECLARES_PROPERTY** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._componentConfigs (Runtime property descriptor)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._needsListenToSniperMode (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__onCameraChanged (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__checkSniperModeAvailable (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon - **DECLARES_PROPERTY** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._isActive (Runtime property descriptor)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._activateEffects (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._updateEffectsStatus (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._isVehicleObservedByAvatar (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._onAvatarReady (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._onSniperModeChanged (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon - **DECLARES_PROPERTY** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._isInSniperMode (Runtime property descriptor)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon.onDestroy (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._onAvatarVehicleChanged (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._isVisible (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._deactivateEffects (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent - **DECLARES_PROPERTY** -> last_stand.ls_buff_effect_component_common.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent - **DECLARES_PROPERTY** -> last_stand.ls_buff_effect_component_common.DynamicScriptComponent.spaceID (Runtime property descriptor)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent - **DECLARES_PROPERTY** -> last_stand.ls_buff_effect_component_common.DynamicScriptComponent.keyName (Runtime property descriptor)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent - **DECLARES_METHOD** -> last_stand.ls_buff_effect_component_common.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent - **DECLARES_PROPERTY** -> last_stand.ls_buff_effect_component_common.DynamicScriptComponent._isValid (Runtime property descriptor)
- last_stand.ls_buff_effect_component_common - **IMPORTS** -> BigWorld (Runtime module namespace reference)