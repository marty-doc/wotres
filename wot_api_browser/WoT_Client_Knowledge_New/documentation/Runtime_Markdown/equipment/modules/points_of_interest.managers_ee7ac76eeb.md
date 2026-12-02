# points_of_interest.managers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/points_of_interest.managers
- **Objects:** 42
- **Updated:** 2026-12-02 11:22:29

## Objects

### points_of_interest.managers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/points_of_interest/managers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CGF", 
    "PoiCaptureBlockerStateComponent", 
    "PoiSoundSystem", 
    "PoiStateComponent", 
    "PoiStateCreateSystem", 
    "PoiStateUIListenerComponent", 
    "PoiStateUpdateMask", 
    "PoiStateUpdateSystem", 
    "PoiStatus", 
    "PoiVehicleStateComponent", 
    "PoiViewStateSystem", 
    "PointViewStateUpdater", 
    "SoundGroups", 
    "VehicleViewStateUpdater", 
    "absolute_import", 
    "typing", 
    "viewvalues"
  ]
}

### points_of_interest.managers.PoiCaptureBlockerStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "blockReasons", 
    "id", 
    "poiState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### points_of_interest.managers.PoiSoundSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "Reactions", 
    "StateActivated", 
    "StateDeactivated", 
    "StateIterate", 
    "TransformAccess", 
    "_PoiSoundSystem__POI_AVAILABLE", 
    "_PoiSoundSystem__POI_CAPTURED_BY_ALLY", 
    "_PoiSoundSystem__POI_CAPTURED_BY_ENEMY", 
    "_PoiSoundSystem__POI_NOT_AVAILABLE", 
    "_PoiSoundSystem__POI_START_CAPTURE_BY_ENEMY", 
    "_PoiSoundSystem__POI_STOP_CAPTURE_BY_ENEMY", 
    "_PoiSoundSystem__get3d", 
    "_PoiSoundSystem__getSoundObjName", 
    "_PoiSoundSystem__isAllyCapture", 
    "_PoiSoundSystem__play2d", 
    "_PoiSoundSystem__play3D", 
    "_PoiSoundSystem__stop3D", 
    "_PoiSoundSystem__update", 
    "commonUpdate", 
    "onMappingUnloaded", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__get3d

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundName, soundObjName, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__getSoundObjName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundName, poiID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__isAllyCapture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (invader)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__play2d

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (soundName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__play3D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundName, poiID, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__stop3D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundObjName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiState, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.managers.PoiSoundSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.managers.PoiSoundSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.managers.PoiSoundSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.managers.PoiStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_invader", 
    "_progress", 
    "_status", 
    "_updatedFields", 
    "id", 
    "invader", 
    "progress", 
    "resetUpdatedFields", 
    "status", 
    "type", 
    "updatedFields"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### points_of_interest.managers.PoiStateComponent.invader

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.managers.PoiStateComponent"
}

**Additional Topics:** Entities and Components, User Interface

### points_of_interest.managers.PoiStateComponent.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.managers.PoiStateComponent"
}

**Additional Topics:** Entities and Components, User Interface

### points_of_interest.managers.PoiStateComponent.resetUpdatedFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiStateComponent"
}

**Additional Topics:** Entities and Components, User Interface

### points_of_interest.managers.PoiStateComponent.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.managers.PoiStateComponent"
}

**Additional Topics:** Entities and Components, User Interface

### points_of_interest.managers.PoiStateComponent.updatedFields

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.managers.PoiStateComponent"
}

**Additional Topics:** Entities and Components, User Interface

### points_of_interest.managers.PoiStateCreateSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ListenersIterate", 
    "Reactions", 
    "StateActivated", 
    "StateDeactivated", 
    "StateIterate", 
    "VehicleStateActivated", 
    "VehicleStateDeactivated", 
    "VehicleStateIterate", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### points_of_interest.managers.PoiStateCreateSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiStateCreateSystem"
}

**Additional Topics:** Platform and System Integration

### points_of_interest.managers.PoiStateUIListenerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "listener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### points_of_interest.managers.PoiStateUpdateMask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ALL", 
    "INVADER", 
    "NONE", 
    "PROGRESS", 
    "STATUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### points_of_interest.managers.PoiStateUpdateMask._member_type_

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
  "owner_class": "points_of_interest.managers.PoiStateUpdateMask"
}

**Additional Topics:** Localization and Text

### points_of_interest.managers.PoiStateUpdateSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ListenersIterate", 
    "Reactions", 
    "StateAccess", 
    "StateIterate", 
    "getStateAccess", 
    "getStates", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### points_of_interest.managers.PoiStateUpdateSystem.getStateAccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiStateUpdateSystem"
}

**Additional Topics:** Platform and System Integration

### points_of_interest.managers.PoiStateUpdateSystem.getStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiStateUpdateSystem"
}

**Additional Topics:** Platform and System Integration

### points_of_interest.managers.PoiStateUpdateSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiStateUpdateSystem"
}

**Additional Topics:** Platform and System Integration

### points_of_interest.managers.PoiStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVE", 
    "CAPTURING", 
    "COOLDOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### points_of_interest.managers.PoiStatus._member_type_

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
  "owner_class": "points_of_interest.managers.PoiStatus"
}

**Additional Topics:** Localization and Text

### points_of_interest.managers.PoiVehicleStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "id"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### points_of_interest.managers.PoiViewStateSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BlockerVehicleStatesAccess", 
    "BlockerVehicleStatesActivated", 
    "BlockerVehicleStatesDeactivated", 
    "BlockerVehicleStatesIterate", 
    "PointStateAccess", 
    "PointStateActivated", 
    "PointStateDeactivated", 
    "PointStateIterate", 
    "Reactions", 
    "_PoiViewStateSystem__pointViewStateUpdate", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### points_of_interest.managers.PoiViewStateSystem._PoiViewStateSystem__pointViewStateUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointState, captureBlockerStateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiViewStateSystem"
}

**Additional Topics:** User Interface, Platform and System Integration

### points_of_interest.managers.PoiViewStateSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiViewStateSystem"
}

**Additional Topics:** User Interface, Platform and System Integration

### points_of_interest.managers.PoiViewStateSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PoiViewStateSystem"
}

**Additional Topics:** User Interface, Platform and System Integration

### points_of_interest.managers.PointViewStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getViewState", 
    "_getViewStateID"
  ], 
  "bases": [
    "points_of_interest.poi_view_states._ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface

### points_of_interest.managers.PointViewStateUpdater._getViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PointViewStateUpdater"
}

**Additional Topics:** User Interface

### points_of_interest.managers.PointViewStateUpdater._getViewStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.PointViewStateUpdater"
}

**Additional Topics:** User Interface

### points_of_interest.managers.VehicleViewStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getViewState", 
    "_getViewStateID"
  ], 
  "bases": [
    "points_of_interest.poi_view_states._ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface, Vehicles

### points_of_interest.managers.VehicleViewStateUpdater._getViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.VehicleViewStateUpdater"
}

**Additional Topics:** User Interface, Vehicles

### points_of_interest.managers.VehicleViewStateUpdater._getViewStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.managers.VehicleViewStateUpdater"
}

**Additional Topics:** User Interface, Vehicles

### points_of_interest.managers.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- points_of_interest.managers.VehicleViewStateUpdater - **INHERITS** -> points_of_interest.poi_view_states._ViewStateUpdater (Runtime class __bases__)
- points_of_interest.managers.VehicleViewStateUpdater - **DECLARES_METHOD** -> points_of_interest.managers.VehicleViewStateUpdater._getViewState (Runtime class dictionary)
- points_of_interest.managers.VehicleViewStateUpdater - **DECLARES_METHOD** -> points_of_interest.managers.VehicleViewStateUpdater._getViewStateID (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- points_of_interest.managers.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiSoundSystem.commonUpdate (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__play3D (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiSoundSystem.periodUpdate (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__stop3D (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__isAllyCapture (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__play2d (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__update (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiSoundSystem.onMappingUnloaded (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__getSoundObjName (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__get3d (Runtime class dictionary)
- points_of_interest.managers.PoiStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- points_of_interest.managers.PoiStatus - **DECLARES_METHOD** -> points_of_interest.managers.PoiStatus._member_type_ (Runtime class dictionary)
- points_of_interest.managers.PoiVehicleStateComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- points_of_interest.managers.PoiStateUIListenerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- points_of_interest.managers.PoiStateUpdateMask - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- points_of_interest.managers.PoiStateUpdateMask - **DECLARES_METHOD** -> points_of_interest.managers.PoiStateUpdateMask._member_type_ (Runtime class dictionary)
- points_of_interest.managers.PoiStateUpdateSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- points_of_interest.managers.PoiStateUpdateSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiStateUpdateSystem.periodUpdate (Runtime class dictionary)
- points_of_interest.managers.PoiStateUpdateSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiStateUpdateSystem.getStateAccess (Runtime class dictionary)
- points_of_interest.managers.PoiStateUpdateSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiStateUpdateSystem.getStates (Runtime class dictionary)
- points_of_interest.managers.PoiCaptureBlockerStateComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- points_of_interest.managers - **IMPORTS** -> CGF (Runtime module namespace reference)
- points_of_interest.managers.PoiStateCreateSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- points_of_interest.managers.PoiStateCreateSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiStateCreateSystem.update (Runtime class dictionary)
- points_of_interest.managers.PointViewStateUpdater - **INHERITS** -> points_of_interest.poi_view_states._ViewStateUpdater (Runtime class __bases__)
- points_of_interest.managers.PointViewStateUpdater - **DECLARES_METHOD** -> points_of_interest.managers.PointViewStateUpdater._getViewState (Runtime class dictionary)
- points_of_interest.managers.PointViewStateUpdater - **DECLARES_METHOD** -> points_of_interest.managers.PointViewStateUpdater._getViewStateID (Runtime class dictionary)
- points_of_interest.managers - **IMPORTS** -> typing (Runtime module namespace reference)
- points_of_interest.managers.PoiViewStateSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- points_of_interest.managers.PoiViewStateSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiViewStateSystem.commonUpdate (Runtime class dictionary)
- points_of_interest.managers.PoiViewStateSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiViewStateSystem.periodUpdate (Runtime class dictionary)
- points_of_interest.managers.PoiViewStateSystem - **DECLARES_METHOD** -> points_of_interest.managers.PoiViewStateSystem._PoiViewStateSystem__pointViewStateUpdate (Runtime class dictionary)
- points_of_interest.managers - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- points_of_interest.managers.PoiStateComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- points_of_interest.managers.PoiStateComponent - **DECLARES_PROPERTY** -> points_of_interest.managers.PoiStateComponent.status (Runtime property descriptor)
- points_of_interest.managers.PoiStateComponent - **DECLARES_PROPERTY** -> points_of_interest.managers.PoiStateComponent.invader (Runtime property descriptor)
- points_of_interest.managers.PoiStateComponent - **DECLARES_METHOD** -> points_of_interest.managers.PoiStateComponent.resetUpdatedFields (Runtime class dictionary)
- points_of_interest.managers.PoiStateComponent - **DECLARES_PROPERTY** -> points_of_interest.managers.PoiStateComponent.updatedFields (Runtime property descriptor)
- points_of_interest.managers.PoiStateComponent - **DECLARES_PROPERTY** -> points_of_interest.managers.PoiStateComponent.progress (Runtime property descriptor)