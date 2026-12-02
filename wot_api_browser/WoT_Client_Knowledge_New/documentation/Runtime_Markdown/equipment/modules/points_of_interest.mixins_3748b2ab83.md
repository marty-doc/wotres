# points_of_interest.mixins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/points_of_interest.mixins
- **Objects:** 22
- **Updated:** 2026-12-02 11:22:29

## Objects

### points_of_interest.mixins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/points_of_interest/mixins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CGF", 
    "PoiStateComponent", 
    "PoiStateCreateSystem", 
    "PoiStateUIListenerComponent", 
    "PointsOfInterestListener", 
    "absolute_import", 
    "avatar_getter", 
    "first", 
    "typing"
  ]
}

### points_of_interest.mixins.PoiStateComponent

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

### points_of_interest.mixins.PoiStateComponent.invader

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.mixins.PoiStateComponent"
}

**Additional Topics:** Entities and Components, User Interface

### points_of_interest.mixins.PoiStateComponent.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.mixins.PoiStateComponent"
}

**Additional Topics:** Entities and Components, User Interface

### points_of_interest.mixins.PoiStateComponent.resetUpdatedFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.mixins.PoiStateComponent"
}

**Additional Topics:** Entities and Components, User Interface

### points_of_interest.mixins.PoiStateComponent.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.mixins.PoiStateComponent"
}

**Additional Topics:** Entities and Components, User Interface

### points_of_interest.mixins.PoiStateComponent.updatedFields

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.mixins.PoiStateComponent"
}

**Additional Topics:** Entities and Components, User Interface

### points_of_interest.mixins.PoiStateCreateSystem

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

### points_of_interest.mixins.PoiStateCreateSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.mixins.PoiStateCreateSystem"
}

**Additional Topics:** Platform and System Integration

### points_of_interest.mixins.PoiStateUIListenerComponent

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

### points_of_interest.mixins.PointsOfInterestListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_poiStateQuery", 
    "_poiStateSystem", 
    "_poiVehicleState", 
    "_registerPoiListener", 
    "_unregisterPoiListener", 
    "onPoiAdded", 
    "onPoiEntered", 
    "onPoiLeft", 
    "onPoiRemoved", 
    "onProcessPoi"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### points_of_interest.mixins.PointsOfInterestListener._poiStateQuery

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

**Additional Topics:** Events and Handlers

### points_of_interest.mixins.PointsOfInterestListener._poiStateSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### points_of_interest.mixins.PointsOfInterestListener._poiVehicleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

**Additional Topics:** Events and Handlers, Vehicles

### points_of_interest.mixins.PointsOfInterestListener._registerPoiListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

**Additional Topics:** Events and Handlers

### points_of_interest.mixins.PointsOfInterestListener._unregisterPoiListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

**Additional Topics:** Events and Handlers

### points_of_interest.mixins.PointsOfInterestListener.onPoiAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

**Additional Topics:** Events and Handlers

### points_of_interest.mixins.PointsOfInterestListener.onPoiEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

**Additional Topics:** Events and Handlers

### points_of_interest.mixins.PointsOfInterestListener.onPoiLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

**Additional Topics:** Events and Handlers

### points_of_interest.mixins.PointsOfInterestListener.onPoiRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

**Additional Topics:** Events and Handlers

### points_of_interest.mixins.PointsOfInterestListener.onProcessPoi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.mixins.PointsOfInterestListener"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### points_of_interest.mixins.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- points_of_interest.mixins.PoiStateComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- points_of_interest.mixins.PoiStateComponent - **DECLARES_PROPERTY** -> points_of_interest.mixins.PoiStateComponent.status (Runtime property descriptor)
- points_of_interest.mixins.PoiStateComponent - **DECLARES_PROPERTY** -> points_of_interest.mixins.PoiStateComponent.invader (Runtime property descriptor)
- points_of_interest.mixins.PoiStateComponent - **DECLARES_METHOD** -> points_of_interest.mixins.PoiStateComponent.resetUpdatedFields (Runtime class dictionary)
- points_of_interest.mixins.PoiStateComponent - **DECLARES_PROPERTY** -> points_of_interest.mixins.PoiStateComponent.updatedFields (Runtime property descriptor)
- points_of_interest.mixins.PoiStateComponent - **DECLARES_PROPERTY** -> points_of_interest.mixins.PoiStateComponent.progress (Runtime property descriptor)
- points_of_interest.mixins - **IMPORTS** -> CGF (Runtime module namespace reference)
- points_of_interest.mixins.PointsOfInterestListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- points_of_interest.mixins.PointsOfInterestListener - **DECLARES_METHOD** -> points_of_interest.mixins.PointsOfInterestListener.onPoiAdded (Runtime class dictionary)
- points_of_interest.mixins.PointsOfInterestListener - **DECLARES_PROPERTY** -> points_of_interest.mixins.PointsOfInterestListener._poiVehicleState (Runtime property descriptor)
- points_of_interest.mixins.PointsOfInterestListener - **DECLARES_METHOD** -> points_of_interest.mixins.PointsOfInterestListener._registerPoiListener (Runtime class dictionary)
- points_of_interest.mixins.PointsOfInterestListener - **DECLARES_METHOD** -> points_of_interest.mixins.PointsOfInterestListener._unregisterPoiListener (Runtime class dictionary)
- points_of_interest.mixins.PointsOfInterestListener - **DECLARES_METHOD** -> points_of_interest.mixins.PointsOfInterestListener.onPoiRemoved (Runtime class dictionary)
- points_of_interest.mixins.PointsOfInterestListener - **DECLARES_METHOD** -> points_of_interest.mixins.PointsOfInterestListener.onPoiEntered (Runtime class dictionary)
- points_of_interest.mixins.PointsOfInterestListener - **DECLARES_PROPERTY** -> points_of_interest.mixins.PointsOfInterestListener._poiStateSystem (Runtime property descriptor)
- points_of_interest.mixins.PointsOfInterestListener - **DECLARES_METHOD** -> points_of_interest.mixins.PointsOfInterestListener.onProcessPoi (Runtime class dictionary)
- points_of_interest.mixins.PointsOfInterestListener - **DECLARES_METHOD** -> points_of_interest.mixins.PointsOfInterestListener.onPoiLeft (Runtime class dictionary)
- points_of_interest.mixins.PointsOfInterestListener - **DECLARES_PROPERTY** -> points_of_interest.mixins.PointsOfInterestListener._poiStateQuery (Runtime property descriptor)
- points_of_interest.mixins.PoiStateCreateSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- points_of_interest.mixins.PoiStateCreateSystem - **DECLARES_METHOD** -> points_of_interest.mixins.PoiStateCreateSystem.update (Runtime class dictionary)
- points_of_interest.mixins - **IMPORTS** -> typing (Runtime module namespace reference)
- points_of_interest.mixins - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- points_of_interest.mixins.PoiStateUIListenerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)