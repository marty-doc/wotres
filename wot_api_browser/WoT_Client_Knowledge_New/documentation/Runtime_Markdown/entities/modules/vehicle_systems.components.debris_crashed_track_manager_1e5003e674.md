# vehicle_systems.components.debris_crashed_track_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/vehicle_systems.components.debris_crashed_track_manager
- **Objects:** 93
- **Updated:** 2026-12-02 11:23:20

## Objects

### vehicle_systems.components.debris_crashed_track_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/components/debris_crashed_track_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "CGF", 
    "CHASSIS_ITEM_TYPE", 
    "CrashedTracksController", 
    "CustomEffectManager", 
    "DebrisCrashedTrackComponent", 
    "DebrisCrashedTrackSystem", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "MAIN_TRACK_PAIR_IDX", 
    "NodeRemapperComponent", 
    "TankSoundObjectsIndexes", 
    "VehiclePickupComponent", 
    "Vehicular", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "math_utils", 
    "partial", 
    "random", 
    "range", 
    "tankStructure", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CHASSIS_ITEM_TYPE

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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController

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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__applyVisibilityMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__getEmptyTrackStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pairsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__hasCrashedTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__isBrokenButDebris

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, side, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__loadModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, trackAssembler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__onModelLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resources)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__resetBrokenTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__setCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex, isBroken, hitPoint, isDebris)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__setupTrackAssembler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__setupTracksHiding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.addCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.delCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.getPairsCnt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.getTrackStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.hasDebris

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.isLeftTrackBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.isRightTrackBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.receiveShotImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction, impulse)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visibilityMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_CustomEffectManager__correctWaterNodes", 
    "_CustomEffectManager__createChassisCenterNodes", 
    "_CustomEffectManager__getScrollParams", 
    "_DRAW_ORDER_IDX", 
    "_LEFT_TRACK", 
    "_RIGHT_TRACK", 
    "activate", 
    "deactivate", 
    "destroy", 
    "disableDefaultSelectors", 
    "disableSelectors", 
    "domain", 
    "enable", 
    "enableSelectors", 
    "getParameter", 
    "onGearUp", 
    "remapNode", 
    "scheduleResetForEffect", 
    "setVehicle", 
    "setWheelsData", 
    "update", 
    "userVisible", 
    "variables", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager._CustomEffectManager__correctWaterNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waterSensor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Maps and Environment

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager._CustomEffectManager__createChassisCenterNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Vehicle Physics and Movement, Visual Effects, Equipment and Consumables, User Interface

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager._CustomEffectManager__getScrollParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (trackScrolldelta, hasContact, matKindsUnderTrack, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, User Interface

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.disableDefaultSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, disableChassis, disableHull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.disableSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.enableSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.getParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.onGearUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.remapNode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.scheduleResetForEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, varName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.setWheelsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor, wheelsAnimator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wheelsAnimator, engineState, waterSensor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.variables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "CURRENT_DEBRIS_COUNT", 
    "MAX_DEBRIS_COUNT", 
    "boundEffects", 
    "createDebrisGameObject", 
    "debrisDesc", 
    "debrisGameObject", 
    "domain", 
    "hitPoint", 
    "isLeft", 
    "isPlayer", 
    "modelsSet", 
    "pairIndex", 
    "removeDebrisGameObject", 
    "shouldCreateDebris", 
    "trackPairDesc", 
    "userVisible", 
    "vehicleDescriptor", 
    "vehicleFilter", 
    "vseVisible", 
    "wheelsGameObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.boundEffects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.createDebrisGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.debrisDesc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.debrisGameObject

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.hitPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.isLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.isPlayer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.modelsSet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.pairIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.removeDebrisGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.shouldCreateDebris

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.trackPairDesc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.vehicleDescriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.vehicleFilter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.wheelsGameObject

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "Activated", 
    "AuditionAccess", 
    "CompositeTrackAccess", 
    "CrashedTracksControllerAccess", 
    "DEBRIS_MAX_LIFETIME", 
    "Deactivated", 
    "EffectActivated", 
    "EffectDeactivated", 
    "NodeAccess", 
    "PickupActivated", 
    "PickupDeactivated", 
    "RTPC_OUTER_TRACK_STATE", 
    "Reactions", 
    "SuspensionAccess", 
    "TrackAccess", 
    "TrackDebrisAccess", 
    "WheelsAccess", 
    "_DebrisCrashedTrackSystem__adjustTrackAudition", 
    "_DebrisCrashedTrackSystem__createDebris", 
    "_DebrisCrashedTrackSystem__forEachValidTrackGameObject", 
    "_DebrisCrashedTrackSystem__generateDestructionEffect", 
    "_DebrisCrashedTrackSystem__recreatePhysicalDestroyedTrack", 
    "_DebrisCrashedTrackSystem__recreatePhysicalDestroyedTracks", 
    "_DebrisCrashedTrackSystem__remapNodes", 
    "_DebrisCrashedTrackSystem__removePhysicalDestroyedTrack", 
    "_DebrisCrashedTrackSystem__removePhysicalDestroyedTracks", 
    "_DebrisCrashedTrackSystem__switchVehicleTrackVisibility", 
    "_DebrisCrashedTrackSystem__unmapNodes", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__adjustTrackAudition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amountOfBrokenTracks, appearanceGo, auditionAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__createDebris

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, track, debrisComponent, queue, tracksAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__forEachValidTrackGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance, predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__generateDestructionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debris)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, User Interface

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__recreatePhysicalDestroyedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queue, compositeTrackAccess, debrisTrackAccess, tracksAccess, trackGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__recreatePhysicalDestroyedTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance, queue, compositeTrackAccess, debrisTrackAccess, tracksAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__remapNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debris, queue, remapperAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__removePhysicalDestroyedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debrisTrackAccess, trackGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__removePhysicalDestroyedTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance, debrisTrackAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__switchVehicleTrackVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, track, debris, isVisible, wheelsAccess, tracksAccess, compositeTrackAccess, debrisTrackAccess, suspensionAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__unmapNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debris, queue, remapperAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.IS_CGF_DUMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.MAIN_TRACK_PAIR_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.NodeRemapperComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "nodes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.NodeRemapperComponent.nodes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.NodeRemapperComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.TankSoundObjectsIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHASSIS", 
    "COUNT", 
    "ENGINE", 
    "GUN", 
    "HIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Sound and Audio, Equipment and Consumables, User Interface

### vehicle_systems.components.debris_crashed_track_manager.VehiclePickupComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "MAX_ANGLE_DEVIATION", 
    "MAX_LIFETIME", 
    "appearance"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.VehiclePickupComponent.appearance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.VehiclePickupComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Platform and System Integration

### vehicle_systems.components.debris_crashed_track_manager.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.range"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.range"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.range"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.range"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.range"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.range"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.debris_crashed_track_manager.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Vehicles

## Relationships

- vehicle_systems.components.debris_crashed_track_manager.CHASSIS_ITEM_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.TankSoundObjectsIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager - **IMPORTS** -> random (Runtime module namespace reference)
- vehicle_systems.components.debris_crashed_track_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.components.debris_crashed_track_manager - **IMPORTS** -> Vehicular (Runtime module namespace reference)
- vehicle_systems.components.debris_crashed_track_manager - **IMPORTS** -> vehicle_systems.tankStructure (Runtime module namespace reference)
- vehicle_systems.components.debris_crashed_track_manager.VehiclePickupComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.VehiclePickupComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.VehiclePickupComponent.appearance (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.activate (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__setCrashedTrack (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.receiveShotImpulse (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.getTrackStates (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__reset (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__loadModel (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.hasDebris (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.addCrashedTrack (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.setVehicle (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__setupTrackAssembler (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.delCrashedTrack (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__hasCrashedTracks (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.isRightTrackBroken (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.deactivate (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__resetBrokenTracks (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.isLeftTrackBroken (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.getPairsCnt (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__getEmptyTrackStates (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__onModelLoaded (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.destroy (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.setVisible (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__setupTracksHiding (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__applyVisibilityMask (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__isBrokenButDebris (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__removePhysicalDestroyedTracks (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__recreatePhysicalDestroyedTrack (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__createDebris (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__adjustTrackAudition (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__generateDestructionEffect (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__switchVehicleTrackVisibility (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem.update (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__forEachValidTrackGameObject (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__unmapNodes (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__recreatePhysicalDestroyedTracks (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__removePhysicalDestroyedTrack (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__remapNodes (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicle_systems.components.debris_crashed_track_manager.NodeRemapperComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.NodeRemapperComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.NodeRemapperComponent.nodes (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.variables (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.enable (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager._CustomEffectManager__getScrollParams (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.enableSelectors (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.setWheelsData (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.setVehicle (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.disableSelectors (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.update (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.deactivate (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.getParameter (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.onGearUp (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.scheduleResetForEffect (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager._CustomEffectManager__createChassisCenterNodes (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager._CustomEffectManager__correctWaterNodes (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.remapNode (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.destroy (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.activate (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.disableDefaultSelectors (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager - **IMPORTS** -> math_utils (Runtime module namespace reference)
- vehicle_systems.components.debris_crashed_track_manager - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.isPlayer (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.debrisDesc (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.boundEffects (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.vehicleFilter (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.shouldCreateDebris (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.modelsSet (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.trackPairDesc (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.hitPoint (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.pairIndex (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.createDebrisGameObject (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.debrisGameObject (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.removeDebrisGameObject (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.isLeft (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.vehicleDescriptor (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.wheelsGameObject (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.range - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.range.count (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.range - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.range.index (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.range - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.range.stop (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.range - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.range.start (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.range - **DECLARES_PROPERTY** -> vehicle_systems.components.debris_crashed_track_manager.range.step (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.range - **DECLARES_METHOD** -> vehicle_systems.components.debris_crashed_track_manager.range._newrange__getitem_slice (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)