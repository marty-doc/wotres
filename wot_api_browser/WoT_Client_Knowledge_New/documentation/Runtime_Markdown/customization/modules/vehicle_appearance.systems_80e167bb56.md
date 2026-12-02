# vehicle_appearance.systems

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/vehicle_appearance.systems
- **Objects:** 161
- **Updated:** 2026-12-02 11:23:18

## Objects

### vehicle_appearance.systems

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/vehicle_appearance/systems.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ActivateContext", 
    "BigWorld", 
    "CGF", 
    "CommonTankAppearanceActivateSystem", 
    "CommonTankAppearanceUpdateSystem", 
    "CompoundAppearanceDirtUpdateSystem", 
    "CrashedTracksController", 
    "CustomEffectManager", 
    "DeactivateContext", 
    "DestroyContext", 
    "Highlighter", 
    "HullAimingController", 
    "SiegeEffectsController", 
    "UpdateContext", 
    "UpdateDirtContext", 
    "VehicleAppearanceComponent", 
    "VehicleShadowManager", 
    "Vehicular", 
    "_logger", 
    "absolute_import", 
    "appearance_constants", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ActivateContext(gameTime, appearanceComponent, collisions, lodCalculator, generalWheelsAnimator, tankWheelsAnimator, flyingInfoProvider, engineAudition, hullAimingController, detailedEngineState, dirtComponent, gearbox, suspension, leveredSuspension, collisionObstaclesCollector, tessellationCollisionSensor, suspensionSound, waterSensor, vehicleTracks, vehicleTraces, trackNodesAnimator, customEffectManager, terrainMatKindSensor, frictionAudition, crashedTracksController, highlighter)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearanceComponent", 
    "collisionObstaclesCollector", 
    "collisions", 
    "crashedTracksController", 
    "customEffectManager", 
    "detailedEngineState", 
    "dirtComponent", 
    "engineAudition", 
    "flyingInfoProvider", 
    "frictionAudition", 
    "gameTime", 
    "gearbox", 
    "generalWheelsAnimator", 
    "highlighter", 
    "hullAimingController", 
    "leveredSuspension", 
    "lodCalculator", 
    "suspension", 
    "suspensionSound", 
    "tankWheelsAnimator", 
    "terrainMatKindSensor", 
    "tessellationCollisionSensor", 
    "trackNodesAnimator", 
    "vehicleTraces", 
    "vehicleTracks", 
    "waterSensor"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Physics and Movement, Entities and Components, Maps and Environment, Vehicles

### vehicle_appearance.systems.ActivateContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ActivateContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ActivateContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext.appearanceComponent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### vehicle_appearance.systems.ActivateContext.collisionObstaclesCollector

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 14

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext.collisions

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext.crashedTracksController

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 24

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### vehicle_appearance.systems.ActivateContext.customEffectManager

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 21

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Localization and Text, Platform and System Integration

### vehicle_appearance.systems.ActivateContext.detailedEngineState

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext.dirtComponent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### vehicle_appearance.systems.ActivateContext.engineAudition

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext.flyingInfoProvider

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext.frictionAudition

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 23

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext.gameTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext.gearbox

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext.generalWheelsAnimator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Animation, Equipment and Consumables, Localization and Text, Platform and System Integration

### vehicle_appearance.systems.ActivateContext.highlighter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 25

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext.hullAimingController

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Localization and Text

### vehicle_appearance.systems.ActivateContext.leveredSuspension

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 13

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext.lodCalculator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext.suspension

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 12

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext.suspensionSound

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 16

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text, Platform and System Integration

### vehicle_appearance.systems.ActivateContext.tankWheelsAnimator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Vehicles, Animation, Equipment and Consumables, Localization and Text

### vehicle_appearance.systems.ActivateContext.terrainMatKindSensor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 22

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Maps and Environment, Platform and System Integration

### vehicle_appearance.systems.ActivateContext.tessellationCollisionSensor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 15

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext.trackNodesAnimator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 20

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Animation, Equipment and Consumables, Localization and Text, Platform and System Integration

### vehicle_appearance.systems.ActivateContext.vehicleTraces

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 19

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext.vehicleTracks

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 18

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.ActivateContext.waterSensor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 17

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Maps and Environment, Platform and System Integration

### vehicle_appearance.systems.CommonTankAppearanceActivateSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "Activate", 
    "Create", 
    "Deactivate", 
    "Reactions", 
    "Remove", 
    "_CommonTankAppearanceActivateSystem__activateAppearance", 
    "_CommonTankAppearanceActivateSystem__deactivateAppearance", 
    "_CommonTankAppearanceActivateSystem__destroyAppearance", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__activateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reactions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CommonTankAppearanceActivateSystem"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__deactivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reactions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CommonTankAppearanceActivateSystem"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__destroyAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reactions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CommonTankAppearanceActivateSystem"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.CommonTankAppearanceActivateSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CommonTankAppearanceActivateSystem"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.CommonTankAppearanceUpdateSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Reactions", 
    "UpdateIterate", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.CommonTankAppearanceUpdateSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CommonTankAppearanceUpdateSystem"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.CompoundAppearanceDirtUpdateSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Reactions", 
    "UpdateIterate", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CompoundAppearanceDirtUpdateSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CompoundAppearanceDirtUpdateSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__applyVisibilityMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__getEmptyTrackStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pairsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__hasCrashedTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__isBrokenButDebris

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, side, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__loadModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, trackAssembler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__onModelLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resources)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__resetBrokenTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__setCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex, isBroken, hitPoint, isDebris)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__setupTrackAssembler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__setupTracksHiding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController.addCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController.delCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.CrashedTracksController.getPairsCnt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController.getTrackStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController.hasDebris

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController.isLeftTrackBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController.isRightTrackBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController.receiveShotImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction, impulse)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CrashedTracksController.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visibilityMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CustomEffectManager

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

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CustomEffectManager._CustomEffectManager__correctWaterNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waterSensor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Maps and Environment, Platform and System Integration

### vehicle_appearance.systems.CustomEffectManager._CustomEffectManager__createChassisCenterNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CustomEffectManager._CustomEffectManager__getScrollParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (trackScrolldelta, hasContact, matKindsUnderTrack, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CustomEffectManager.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CustomEffectManager.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CustomEffectManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.CustomEffectManager.disableDefaultSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, disableChassis, disableHull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CustomEffectManager.disableSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CustomEffectManager.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CustomEffectManager.enableSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CustomEffectManager.getParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CustomEffectManager.onGearUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CustomEffectManager.remapNode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CustomEffectManager.scheduleResetForEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, varName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Timers and Scheduling

### vehicle_appearance.systems.CustomEffectManager.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CustomEffectManager.setWheelsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor, wheelsAnimator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CustomEffectManager.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wheelsAnimator, engineState, waterSensor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.CustomEffectManager.variables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.DeactivateContext

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DeactivateContext(appearanceComponent, collisions, shadowManager, flyingInfoProvider)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearanceComponent", 
    "collisions", 
    "flyingInfoProvider", 
    "shadowManager"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### vehicle_appearance.systems.DeactivateContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.DeactivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.DeactivateContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DeactivateContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.DeactivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.DeactivateContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DeactivateContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.DeactivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.DeactivateContext.appearanceComponent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.DeactivateContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### vehicle_appearance.systems.DeactivateContext.collisions

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.DeactivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.DeactivateContext.flyingInfoProvider

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.DeactivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.DeactivateContext.shadowManager

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.DeactivateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.DestroyContext

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DestroyContext(appearanceComponent, vehicleTracks)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearanceComponent", 
    "vehicleTracks"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.systems.DestroyContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.DestroyContext"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Platform and System Integration

### vehicle_appearance.systems.DestroyContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DestroyContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.DestroyContext"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Platform and System Integration

### vehicle_appearance.systems.DestroyContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DestroyContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.DestroyContext"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Platform and System Integration

### vehicle_appearance.systems.DestroyContext.appearanceComponent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.DestroyContext"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.systems.DestroyContext.vehicleTracks

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.DestroyContext"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Platform and System Integration

### vehicle_appearance.systems.Highlighter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "HIGHLIGHT_DISABLED", 
    "HIGHLIGHT_OFF", 
    "HIGHLIGHT_ON", 
    "HIGHLIGHT_SIMPLE", 
    "HIGHLIGHT_SUSPENDED", 
    "_Highlighter__doHighlightOperation", 
    "_Highlighter__getVehicle", 
    "_Highlighter__removeHighlightComponent", 
    "_Highlighter__updateHighlightComponent", 
    "activate", 
    "deactivate", 
    "destroy", 
    "domain", 
    "highlight", 
    "isDisabled", 
    "isOn", 
    "isSimpleEdge", 
    "removeHighlight", 
    "resumeHighlight", 
    "sessionProvider", 
    "setVehicle", 
    "setVehicleOwnership", 
    "status", 
    "suspendHighlight", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.Highlighter._Highlighter__doHighlightOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, status, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration, Vehicles

### vehicle_appearance.systems.Highlighter._Highlighter__getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.Highlighter._Highlighter__removeHighlightComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_appearance.systems.Highlighter._Highlighter__updateHighlightComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, status, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_appearance.systems.Highlighter.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.Highlighter.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.Highlighter.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.Highlighter.highlight

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.Highlighter.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.Highlighter.isOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.Highlighter.isSimpleEdge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.Highlighter.removeHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.Highlighter.resumeHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.Highlighter.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.Highlighter.setVehicleOwnership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.Highlighter.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.Highlighter.suspendHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.HullAimingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "deactivate", 
    "destroy", 
    "domain", 
    "onSiegeStateChanged", 
    "setData", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.HullAimingController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.HullAimingController"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.HullAimingController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.HullAimingController"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Entities and Components, Equipment and Consumables

### vehicle_appearance.systems.HullAimingController.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.HullAimingController"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.HullAimingController.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleFilter, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.HullAimingController"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.SiegeEffectsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "SIEGE_IMPULSE", 
    "SIEGE_PROGRESS_NAME", 
    "SIEGE_START_NAME", 
    "_SiegeEffectsController__shake", 
    "destroy", 
    "domain", 
    "onSiegeStateChanged", 
    "tick", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.SiegeEffectsController._SiegeEffectsController__shake

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.SiegeEffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.SiegeEffectsController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.SiegeEffectsController"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### vehicle_appearance.systems.SiegeEffectsController.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.SiegeEffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.SiegeEffectsController.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.SiegeEffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.UpdateContext

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

UpdateContext(appearanceComponent, lodCalculator, collisions, waterSensor, generalWheelsAnimator, tankWheelsAnimator, customEffectManager, detailedEngineState, vehicleTraces, terrainMatKindSensor, siegeEffects)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearanceComponent", 
    "collisions", 
    "customEffectManager", 
    "detailedEngineState", 
    "generalWheelsAnimator", 
    "lodCalculator", 
    "siegeEffects", 
    "tankWheelsAnimator", 
    "terrainMatKindSensor", 
    "vehicleTraces", 
    "waterSensor"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Maps and Environment, Vehicles, Animation, Visual Effects

### vehicle_appearance.systems.UpdateContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.UpdateContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new UpdateContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.UpdateContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new UpdateContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.UpdateContext.appearanceComponent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### vehicle_appearance.systems.UpdateContext.collisions

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.UpdateContext.customEffectManager

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Localization and Text, Platform and System Integration

### vehicle_appearance.systems.UpdateContext.detailedEngineState

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.UpdateContext.generalWheelsAnimator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

**Additional Topics:** Animation, Equipment and Consumables, Localization and Text, Platform and System Integration

### vehicle_appearance.systems.UpdateContext.lodCalculator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.UpdateContext.siegeEffects

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Localization and Text, Platform and System Integration

### vehicle_appearance.systems.UpdateContext.tankWheelsAnimator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

**Additional Topics:** Vehicles, Animation, Equipment and Consumables, Localization and Text

### vehicle_appearance.systems.UpdateContext.terrainMatKindSensor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Maps and Environment, Platform and System Integration

### vehicle_appearance.systems.UpdateContext.vehicleTraces

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.UpdateContext.waterSensor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Maps and Environment, Platform and System Integration

### vehicle_appearance.systems.UpdateDirtContext

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

UpdateDirtContext(gameTime, appearanceComponent, lodCalculator, dirtComponent, waterSensor)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearanceComponent", 
    "dirtComponent", 
    "gameTime", 
    "lodCalculator", 
    "waterSensor"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### vehicle_appearance.systems.UpdateDirtContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.UpdateDirtContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.UpdateDirtContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new UpdateDirtContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.UpdateDirtContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.UpdateDirtContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new UpdateDirtContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.UpdateDirtContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.UpdateDirtContext.appearanceComponent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateDirtContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### vehicle_appearance.systems.UpdateDirtContext.dirtComponent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateDirtContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### vehicle_appearance.systems.UpdateDirtContext.gameTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateDirtContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.UpdateDirtContext.lodCalculator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateDirtContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_appearance.systems.UpdateDirtContext.waterSensor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateDirtContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Maps and Environment, Platform and System Integration

### vehicle_appearance.systems.VehicleAppearanceComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.systems.VehicleShadowManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "activate", 
    "changeCameraMode", 
    "changePlayerTarget", 
    "deactivate", 
    "domain", 
    "reattachCompoundModel", 
    "registerCompoundModel", 
    "unregisterCompoundModel", 
    "updatePlayerTarget", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.VehicleShadowManager.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.VehicleShadowManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.VehicleShadowManager.changeCameraMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.systems.VehicleShadowManager.changePlayerTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStatic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.VehicleShadowManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.VehicleShadowManager.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.VehicleShadowManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.VehicleShadowManager.reattachCompoundModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, oldCompoundModel, newCompoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.VehicleShadowManager.registerCompoundModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.VehicleShadowManager.unregisterCompoundModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems.VehicleShadowManager.updatePlayerTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.systems.VehicleShadowManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_appearance.systems._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Platform and System Integration, Vehicles

## Relationships

- vehicle_appearance.systems.VehicleAppearanceComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.systems.Highlighter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.systems.Highlighter - **DECLARES_PROPERTY** -> vehicle_appearance.systems.Highlighter.status (Runtime property descriptor)
- vehicle_appearance.systems.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.systems.Highlighter.activate (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.systems.Highlighter.suspendHighlight (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.systems.Highlighter.highlight (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.systems.Highlighter._Highlighter__doHighlightOperation (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.systems.Highlighter._Highlighter__updateHighlightComponent (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter - **DECLARES_PROPERTY** -> vehicle_appearance.systems.Highlighter.isOn (Runtime property descriptor)
- vehicle_appearance.systems.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.systems.Highlighter.setVehicle (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter - **DECLARES_PROPERTY** -> vehicle_appearance.systems.Highlighter.isSimpleEdge (Runtime property descriptor)
- vehicle_appearance.systems.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.systems.Highlighter.removeHighlight (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.systems.Highlighter.deactivate (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.systems.Highlighter.resumeHighlight (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter - **DECLARES_PROPERTY** -> vehicle_appearance.systems.Highlighter.isDisabled (Runtime property descriptor)
- vehicle_appearance.systems.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.systems.Highlighter._Highlighter__getVehicle (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.systems.Highlighter.destroy (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.systems.Highlighter.setVehicleOwnership (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.systems.Highlighter._Highlighter__removeHighlightComponent (Runtime class dictionary)
- vehicle_appearance.systems - **IMPORTS** -> Vehicular (Runtime module namespace reference)
- vehicle_appearance.systems.CompoundAppearanceDirtUpdateSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_appearance.systems.CompoundAppearanceDirtUpdateSystem - **DECLARES_METHOD** -> vehicle_appearance.systems.CompoundAppearanceDirtUpdateSystem.update (Runtime class dictionary)
- vehicle_appearance.systems.DestroyContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.systems.DestroyContext - **DECLARES_METHOD** -> vehicle_appearance.systems.DestroyContext._make (Runtime class dictionary)
- vehicle_appearance.systems.DestroyContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.DestroyContext.vehicleTracks (Runtime property descriptor)
- vehicle_appearance.systems.DestroyContext - **DECLARES_METHOD** -> vehicle_appearance.systems.DestroyContext._replace (Runtime class dictionary)
- vehicle_appearance.systems.DestroyContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.DestroyContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.systems.DestroyContext - **DECLARES_METHOD** -> vehicle_appearance.systems.DestroyContext._asdict (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController.activate (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__setCrashedTrack (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController.receiveShotImpulse (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController.getTrackStates (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__reset (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__loadModel (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController.hasDebris (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController.addCrashedTrack (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController.setVehicle (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__setupTrackAssembler (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController.delCrashedTrack (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__hasCrashedTracks (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController.isRightTrackBroken (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController.deactivate (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__resetBrokenTracks (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController.isLeftTrackBroken (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController.getPairsCnt (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__getEmptyTrackStates (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__onModelLoaded (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController.destroy (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController.setVisible (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__setupTracksHiding (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__applyVisibilityMask (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__isBrokenButDebris (Runtime class dictionary)
- vehicle_appearance.systems.CommonTankAppearanceUpdateSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_appearance.systems.CommonTankAppearanceUpdateSystem - **DECLARES_METHOD** -> vehicle_appearance.systems.CommonTankAppearanceUpdateSystem.update (Runtime class dictionary)
- vehicle_appearance.systems - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicle_appearance.systems.UpdateContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.systems.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.UpdateContext.waterSensor (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.UpdateContext.tankWheelsAnimator (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.UpdateContext.lodCalculator (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.UpdateContext.detailedEngineState (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext - **DECLARES_METHOD** -> vehicle_appearance.systems.UpdateContext._make (Runtime class dictionary)
- vehicle_appearance.systems.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.UpdateContext.customEffectManager (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.UpdateContext.generalWheelsAnimator (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext - **DECLARES_METHOD** -> vehicle_appearance.systems.UpdateContext._replace (Runtime class dictionary)
- vehicle_appearance.systems.UpdateContext - **DECLARES_METHOD** -> vehicle_appearance.systems.UpdateContext._asdict (Runtime class dictionary)
- vehicle_appearance.systems.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.UpdateContext.vehicleTraces (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.UpdateContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.UpdateContext.siegeEffects (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.UpdateContext.collisions (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.UpdateContext.terrainMatKindSensor (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.waterSensor (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.tankWheelsAnimator (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.crashedTracksController (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_METHOD** -> vehicle_appearance.systems.ActivateContext._make (Runtime class dictionary)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.customEffectManager (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_METHOD** -> vehicle_appearance.systems.ActivateContext._asdict (Runtime class dictionary)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.frictionAudition (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.gearbox (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.highlighter (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.gameTime (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.collisions (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.vehicleTracks (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.suspension (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.detailedEngineState (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.engineAudition (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.generalWheelsAnimator (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_METHOD** -> vehicle_appearance.systems.ActivateContext._replace (Runtime class dictionary)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.hullAimingController (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.trackNodesAnimator (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.flyingInfoProvider (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.vehicleTraces (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.lodCalculator (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.tessellationCollisionSensor (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.dirtComponent (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.leveredSuspension (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.collisionObstaclesCollector (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.terrainMatKindSensor (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.ActivateContext.suspensionSound (Runtime property descriptor)
- vehicle_appearance.systems.UpdateDirtContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.systems.UpdateDirtContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.UpdateDirtContext.waterSensor (Runtime property descriptor)
- vehicle_appearance.systems.UpdateDirtContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.UpdateDirtContext.lodCalculator (Runtime property descriptor)
- vehicle_appearance.systems.UpdateDirtContext - **DECLARES_METHOD** -> vehicle_appearance.systems.UpdateDirtContext._make (Runtime class dictionary)
- vehicle_appearance.systems.UpdateDirtContext - **DECLARES_METHOD** -> vehicle_appearance.systems.UpdateDirtContext._replace (Runtime class dictionary)
- vehicle_appearance.systems.UpdateDirtContext - **DECLARES_METHOD** -> vehicle_appearance.systems.UpdateDirtContext._asdict (Runtime class dictionary)
- vehicle_appearance.systems.UpdateDirtContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.UpdateDirtContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.systems.UpdateDirtContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.UpdateDirtContext.gameTime (Runtime property descriptor)
- vehicle_appearance.systems.UpdateDirtContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.UpdateDirtContext.dirtComponent (Runtime property descriptor)
- vehicle_appearance.systems.DeactivateContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.systems.DeactivateContext - **DECLARES_METHOD** -> vehicle_appearance.systems.DeactivateContext._make (Runtime class dictionary)
- vehicle_appearance.systems.DeactivateContext - **DECLARES_METHOD** -> vehicle_appearance.systems.DeactivateContext._replace (Runtime class dictionary)
- vehicle_appearance.systems.DeactivateContext - **DECLARES_METHOD** -> vehicle_appearance.systems.DeactivateContext._asdict (Runtime class dictionary)
- vehicle_appearance.systems.DeactivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.DeactivateContext.flyingInfoProvider (Runtime property descriptor)
- vehicle_appearance.systems.DeactivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.DeactivateContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.systems.DeactivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.DeactivateContext.collisions (Runtime property descriptor)
- vehicle_appearance.systems.DeactivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.systems.DeactivateContext.shadowManager (Runtime property descriptor)
- vehicle_appearance.systems.CommonTankAppearanceActivateSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_appearance.systems.CommonTankAppearanceActivateSystem - **DECLARES_METHOD** -> vehicle_appearance.systems.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__deactivateAppearance (Runtime class dictionary)
- vehicle_appearance.systems.CommonTankAppearanceActivateSystem - **DECLARES_METHOD** -> vehicle_appearance.systems.CommonTankAppearanceActivateSystem.update (Runtime class dictionary)
- vehicle_appearance.systems.CommonTankAppearanceActivateSystem - **DECLARES_METHOD** -> vehicle_appearance.systems.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__destroyAppearance (Runtime class dictionary)
- vehicle_appearance.systems.CommonTankAppearanceActivateSystem - **DECLARES_METHOD** -> vehicle_appearance.systems.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__activateAppearance (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_PROPERTY** -> vehicle_appearance.systems.CustomEffectManager.variables (Runtime property descriptor)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager.enable (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager._CustomEffectManager__getScrollParams (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager.enableSelectors (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager.setWheelsData (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager.setVehicle (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager.disableSelectors (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager.update (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager.deactivate (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager.getParameter (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager.onGearUp (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager.scheduleResetForEffect (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager._CustomEffectManager__createChassisCenterNodes (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager._CustomEffectManager__correctWaterNodes (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager.remapNode (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager.destroy (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager.activate (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.systems.CustomEffectManager.disableDefaultSelectors (Runtime class dictionary)
- vehicle_appearance.systems - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicle_appearance.systems - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_appearance.systems.SiegeEffectsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.systems.SiegeEffectsController - **DECLARES_METHOD** -> vehicle_appearance.systems.SiegeEffectsController._SiegeEffectsController__shake (Runtime class dictionary)
- vehicle_appearance.systems.SiegeEffectsController - **DECLARES_METHOD** -> vehicle_appearance.systems.SiegeEffectsController.destroy (Runtime class dictionary)
- vehicle_appearance.systems.SiegeEffectsController - **DECLARES_METHOD** -> vehicle_appearance.systems.SiegeEffectsController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_appearance.systems.SiegeEffectsController - **DECLARES_METHOD** -> vehicle_appearance.systems.SiegeEffectsController.tick (Runtime class dictionary)
- vehicle_appearance.systems - **IMPORTS** -> vehicle_appearance.constants (Runtime module namespace reference)
- vehicle_appearance.systems - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicle_appearance.systems.HullAimingController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.systems.HullAimingController - **DECLARES_METHOD** -> vehicle_appearance.systems.HullAimingController.deactivate (Runtime class dictionary)
- vehicle_appearance.systems.HullAimingController - **DECLARES_METHOD** -> vehicle_appearance.systems.HullAimingController.destroy (Runtime class dictionary)
- vehicle_appearance.systems.HullAimingController - **DECLARES_METHOD** -> vehicle_appearance.systems.HullAimingController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_appearance.systems.HullAimingController - **DECLARES_METHOD** -> vehicle_appearance.systems.HullAimingController.setData (Runtime class dictionary)
- vehicle_appearance.systems.VehicleShadowManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.systems.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_appearance.systems.VehicleShadowManager.changeCameraMode (Runtime class dictionary)
- vehicle_appearance.systems.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_appearance.systems.VehicleShadowManager.activate (Runtime class dictionary)
- vehicle_appearance.systems.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_appearance.systems.VehicleShadowManager.updatePlayerTarget (Runtime class dictionary)
- vehicle_appearance.systems.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_appearance.systems.VehicleShadowManager.deactivate (Runtime class dictionary)
- vehicle_appearance.systems.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_appearance.systems.VehicleShadowManager.changePlayerTarget (Runtime class dictionary)
- vehicle_appearance.systems.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_appearance.systems.VehicleShadowManager.registerCompoundModel (Runtime class dictionary)
- vehicle_appearance.systems.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_appearance.systems.VehicleShadowManager.reattachCompoundModel (Runtime class dictionary)
- vehicle_appearance.systems.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_appearance.systems.VehicleShadowManager.unregisterCompoundModel (Runtime class dictionary)
- vehicle_appearance.systems - **IMPORTS** -> BigWorld (Runtime module namespace reference)