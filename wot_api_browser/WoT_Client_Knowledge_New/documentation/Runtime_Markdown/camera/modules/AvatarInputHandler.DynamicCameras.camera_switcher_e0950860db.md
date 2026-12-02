# AvatarInputHandler.DynamicCameras.camera_switcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/AvatarInputHandler.DynamicCameras.camera_switcher
- **Objects:** 24
- **Updated:** 2026-12-02 10:56:39

## Objects

### AvatarInputHandler.DynamicCameras.camera_switcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/DynamicCameras/camera_switcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "CameraSwitcher", 
    "CameraSwitcherCollection", 
    "Enum", 
    "SwitchToPlaces", 
    "SwitchTypes", 
    "TRANSITION_DIST_HYSTERESIS", 
    "absolute_import", 
    "math_utils", 
    "time", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_CameraSwitcher__clearTimeout", 
    "_CameraSwitcher__hasTimeout", 
    "_CameraSwitcher__intervalToSwitch", 
    "_CameraSwitcher__lastDist", 
    "_CameraSwitcher__lastScrollTime", 
    "_CameraSwitcher__setTimeout", 
    "_CameraSwitcher__switchFromDist", 
    "_CameraSwitcher__switchToName", 
    "_CameraSwitcher__switchToPlaceType", 
    "_CameraSwitcher__switchToPos", 
    "_CameraSwitcher__switchType", 
    "_CameraSwitcher__timeoutCallback", 
    "_CameraSwitcher__timeoutTime", 
    "_CameraSwitcher__transitionValue", 
    "_INTERVAL_TO_SWITCH", 
    "_TIMEOUT_TIME", 
    "clear", 
    "getDistLimitationForSwitch", 
    "getSwitchParams", 
    "needToSwitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher._CameraSwitcher__clearTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher._CameraSwitcher__setTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher._CameraSwitcher__switchFromDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zValue, dist, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher.getDistLimitationForSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minValue, maxValue, transitionValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher.getSwitchParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher.needToSwitch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "getDistLimitationForSwitch", 
    "getSwitchParams", 
    "isEnabled", 
    "needToSwitch", 
    "setIsEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.getDistLimitationForSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minValue, maxValue, transitionValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.getSwitchParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.needToSwitch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.Enum"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.Enum"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.SwitchToPlaces

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "TO_NEAR_POS", 
    "TO_RELATIVE_POS", 
    "TO_TRANSITION_DIST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.SwitchToPlaces._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.SwitchToPlaces"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.SwitchTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FROM_MAX_DIST", 
    "FROM_MIN_DIST", 
    "FROM_TRANSITION_DIST_AS_MAX", 
    "FROM_TRANSITION_DIST_AS_MIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.SwitchTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.SwitchTypes"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.camera_switcher.TRANSITION_DIST_HYSTERESIS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.01

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher._CameraSwitcher__clearTimeout (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher.needToSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher.getDistLimitationForSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher.getSwitchParams (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher._CameraSwitcher__switchFromDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher._CameraSwitcher__setTimeout (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.camera_switcher.Enum - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.Enum._member_type_ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.Enum - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.Enum._convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.SwitchTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.camera_switcher.SwitchTypes - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.SwitchTypes._member_type_ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.setIsEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.getDistLimitationForSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.getSwitchParams (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.needToSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.isEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.SwitchToPlaces - **INHERITS** -> enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.camera_switcher.SwitchToPlaces - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.camera_switcher.SwitchToPlaces._member_type_ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher - **IMPORTS** -> time (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.camera_switcher - **IMPORTS** -> typing (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.camera_switcher - **IMPORTS** -> BigWorld (Runtime module namespace reference)