# vehicle_systems.components.CrashedTracks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/vehicle_systems.components.CrashedTracks
- **Objects:** 54
- **Updated:** 2026-12-02 11:23:19

## Objects

### vehicle_systems.components.CrashedTracks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/components/CrashedTracks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CHASSIS_ITEM_TYPE", 
    "CrashedTracksController", 
    "CrashedTracksSystem", 
    "DEFAULT_TRACK_HIT_VECTOR", 
    "IS_EDITOR", 
    "MAIN_TRACK_PAIR_IDX", 
    "Math", 
    "ModelsSetParams", 
    "TankPartNames", 
    "TrackState", 
    "Vehicular", 
    "_TRACK_SIDE", 
    "absolute_import", 
    "getPartModelsFromDesc", 
    "loadingPriority", 
    "lrange", 
    "makeCallbackWeak", 
    "math_utils", 
    "model_assembler", 
    "registerComponent", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CHASSIS_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "MONOLITHIC", 
    "SEPARATE", 
    "TRACK_WITHIN_TRACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.CrashedTracks.CrashedTracksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_CrashedTracksController__applyVisibilityMask", 
    "_CrashedTracksController__getEmptyTrackStates", 
    "_CrashedTracksController__hasCrashedTracks", 
    "_CrashedTracksController__isBrokenButDebris", 
    "_CrashedTracksController__loadModel", 
    "_CrashedTracksController__onModelLoaded", 
    "_CrashedTracksController__reset", 
    "_CrashedTracksController__resetBrokenTracks", 
    "_CrashedTracksController__setCrashedTrack", 
    "_CrashedTracksController__setupTrackAssembler", 
    "_CrashedTracksController__setupTracksHiding", 
    "activate", 
    "addCrashedTrack", 
    "deactivate", 
    "delCrashedTrack", 
    "destroy", 
    "domain", 
    "getPairsCnt", 
    "getTrackStates", 
    "hasDebris", 
    "isLeftTrackBroken", 
    "isRightTrackBroken", 
    "receiveShotImpulse", 
    "setVehicle", 
    "setVisible", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__applyVisibilityMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__getEmptyTrackStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pairsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__hasCrashedTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__isBrokenButDebris

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, side, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__loadModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, trackAssembler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__onModelLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resources)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__resetBrokenTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__setCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex, isBroken, hitPoint, isDebris)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__setupTrackAssembler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__setupTracksHiding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController.addCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController.delCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.CrashedTracks.CrashedTracksController.getPairsCnt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController.getTrackStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController.hasDebris

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController.isLeftTrackBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController.isRightTrackBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController.receiveShotImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction, impulse)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksController.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visibilityMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "Activate", 
    "Deactivate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.CrashedTracksSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.MAIN_TRACK_PAIR_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.ModelsSetParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ModelsSetParams(skin, state, attachments)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attachments", 
    "skin", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.CrashedTracks.ModelsSetParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.CrashedTracks.ModelsSetParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ModelsSetParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.CrashedTracks.ModelsSetParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ModelsSetParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.CrashedTracks.ModelsSetParams.attachments

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.CrashedTracks.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.CrashedTracks.ModelsSetParams.skin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.CrashedTracks.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.CrashedTracks.ModelsSetParams.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.CrashedTracks.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.CrashedTracks.TankPartNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.CrashedTracks.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.TankPartNames"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.CrashedTracks.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.TankPartNames"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.CrashedTracks.TrackState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TrackState(isBroken, hitPoint, isDebris)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "hitPoint", 
    "isBroken", 
    "isDebris"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.TrackState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.TrackState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.TrackState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TrackState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.TrackState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.TrackState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TrackState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.CrashedTracks.TrackState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.TrackState.hitPoint

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.CrashedTracks.TrackState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.TrackState.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.CrashedTracks.TrackState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.TrackState.isDebris

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.CrashedTracks.TrackState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks._TRACK_SIDE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LEFT", 
    "RIGHT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.getPartModelsFromDesc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDesc, modelsSetParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.CrashedTracks.loadingPriority

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.CrashedTracks.lrange

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### vehicle_systems.components.CrashedTracks.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### vehicle_systems.components.CrashedTracks.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

## Relationships

- vehicle_systems.components.CrashedTracks.CHASSIS_ITEM_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.CrashedTracks - **IMPORTS** -> Vehicular (Runtime module namespace reference)
- vehicle_systems.components.CrashedTracks - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicle_systems.components.CrashedTracks - **IMPORTS** -> Math (Runtime module namespace reference)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController.activate (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__setCrashedTrack (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController.receiveShotImpulse (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController.getTrackStates (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__reset (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__loadModel (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController.hasDebris (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController.addCrashedTrack (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController.setVehicle (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__setupTrackAssembler (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController.delCrashedTrack (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__hasCrashedTracks (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController.isRightTrackBroken (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController.deactivate (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__resetBrokenTracks (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController.isLeftTrackBroken (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController.getPairsCnt (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__getEmptyTrackStates (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__onModelLoaded (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController.destroy (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController.setVisible (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__setupTracksHiding (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__applyVisibilityMask (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__isBrokenButDebris (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.ModelsSetParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.components.CrashedTracks.ModelsSetParams - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.ModelsSetParams._make (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.ModelsSetParams - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.ModelsSetParams._replace (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.ModelsSetParams - **DECLARES_PROPERTY** -> vehicle_systems.components.CrashedTracks.ModelsSetParams.state (Runtime property descriptor)
- vehicle_systems.components.CrashedTracks.ModelsSetParams - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.ModelsSetParams._asdict (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.ModelsSetParams - **DECLARES_PROPERTY** -> vehicle_systems.components.CrashedTracks.ModelsSetParams.skin (Runtime property descriptor)
- vehicle_systems.components.CrashedTracks.ModelsSetParams - **DECLARES_PROPERTY** -> vehicle_systems.components.CrashedTracks.ModelsSetParams.attachments (Runtime property descriptor)
- vehicle_systems.components.CrashedTracks - **IMPORTS** -> math_utils (Runtime module namespace reference)
- vehicle_systems.components.CrashedTracks - **IMPORTS** -> weakref (Runtime module namespace reference)
- vehicle_systems.components.CrashedTracks.TrackState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.components.CrashedTracks.TrackState - **DECLARES_PROPERTY** -> vehicle_systems.components.CrashedTracks.TrackState.isBroken (Runtime property descriptor)
- vehicle_systems.components.CrashedTracks.TrackState - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.TrackState._make (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.TrackState - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.TrackState._replace (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.TrackState - **DECLARES_PROPERTY** -> vehicle_systems.components.CrashedTracks.TrackState.hitPoint (Runtime property descriptor)
- vehicle_systems.components.CrashedTracks.TrackState - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.TrackState._asdict (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.TrackState - **DECLARES_PROPERTY** -> vehicle_systems.components.CrashedTracks.TrackState.isDebris (Runtime property descriptor)
- vehicle_systems.components.CrashedTracks._TRACK_SIDE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.CrashedTracks.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.CrashedTracks.TankPartNames - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.TankPartNames - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.CrashedTracks.CrashedTracksSystem - **DECLARES_METHOD** -> vehicle_systems.components.CrashedTracks.CrashedTracksSystem.update (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- vehicle_systems.components.CrashedTracks - **IMPORTS** -> vehicle_systems.model_assembler (Runtime module namespace reference)