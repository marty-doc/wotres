# points_of_interest.registrars

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/points_of_interest.registrars
- **Objects:** 25
- **Updated:** 2026-12-02 11:22:29

## Objects

### points_of_interest.registrars

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/points_of_interest/registrars.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CGF", 
    "PoiSoundSystem", 
    "PoiStateCreateSystem", 
    "PoiStateUpdateSystem", 
    "PoiViewStateSystem", 
    "PointsOfInterestModule", 
    "_UPDATE_PERIOD", 
    "absolute_import", 
    "registerModule"
  ]
}

### points_of_interest.registrars.PoiSoundSystem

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

### points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__get3d

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundName, soundObjName, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__getSoundObjName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundName, poiID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__isAllyCapture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (invader)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__play2d

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (soundName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__play3D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundName, poiID, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__stop3D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundObjName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiState, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.registrars.PoiSoundSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.registrars.PoiSoundSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.registrars.PoiSoundSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### points_of_interest.registrars.PoiStateCreateSystem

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

### points_of_interest.registrars.PoiStateCreateSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiStateCreateSystem"
}

**Additional Topics:** Platform and System Integration

### points_of_interest.registrars.PoiStateUpdateSystem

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

### points_of_interest.registrars.PoiStateUpdateSystem.getStateAccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiStateUpdateSystem"
}

**Additional Topics:** Platform and System Integration

### points_of_interest.registrars.PoiStateUpdateSystem.getStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiStateUpdateSystem"
}

**Additional Topics:** Platform and System Integration

### points_of_interest.registrars.PoiStateUpdateSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiStateUpdateSystem"
}

**Additional Topics:** Platform and System Integration

### points_of_interest.registrars.PoiViewStateSystem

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

### points_of_interest.registrars.PoiViewStateSystem._PoiViewStateSystem__pointViewStateUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointState, captureBlockerStateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiViewStateSystem"
}

**Additional Topics:** User Interface, Platform and System Integration

### points_of_interest.registrars.PoiViewStateSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiViewStateSystem"
}

**Additional Topics:** User Interface, Platform and System Integration

### points_of_interest.registrars.PoiViewStateSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.registrars.PoiViewStateSystem"
}

**Additional Topics:** User Interface, Platform and System Integration

### points_of_interest.registrars.PointsOfInterestModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### points_of_interest.registrars._UPDATE_PERIOD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### points_of_interest.registrars.registerModule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- points_of_interest.registrars.PoiSoundSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- points_of_interest.registrars.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiSoundSystem.commonUpdate (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__play3D (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiSoundSystem.periodUpdate (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__stop3D (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__isAllyCapture (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__play2d (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__update (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiSoundSystem.onMappingUnloaded (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__getSoundObjName (Runtime class dictionary)
- points_of_interest.registrars.PoiSoundSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiSoundSystem._PoiSoundSystem__get3d (Runtime class dictionary)
- points_of_interest.registrars - **IMPORTS** -> CGF (Runtime module namespace reference)
- points_of_interest.registrars.PoiStateUpdateSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- points_of_interest.registrars.PoiStateUpdateSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiStateUpdateSystem.periodUpdate (Runtime class dictionary)
- points_of_interest.registrars.PoiStateUpdateSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiStateUpdateSystem.getStateAccess (Runtime class dictionary)
- points_of_interest.registrars.PoiStateUpdateSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiStateUpdateSystem.getStates (Runtime class dictionary)
- points_of_interest.registrars.PoiStateCreateSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- points_of_interest.registrars.PoiStateCreateSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiStateCreateSystem.update (Runtime class dictionary)
- points_of_interest.registrars.PointsOfInterestModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- points_of_interest.registrars.PoiViewStateSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- points_of_interest.registrars.PoiViewStateSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiViewStateSystem.commonUpdate (Runtime class dictionary)
- points_of_interest.registrars.PoiViewStateSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiViewStateSystem.periodUpdate (Runtime class dictionary)
- points_of_interest.registrars.PoiViewStateSystem - **DECLARES_METHOD** -> points_of_interest.registrars.PoiViewStateSystem._PoiViewStateSystem__pointViewStateUpdate (Runtime class dictionary)