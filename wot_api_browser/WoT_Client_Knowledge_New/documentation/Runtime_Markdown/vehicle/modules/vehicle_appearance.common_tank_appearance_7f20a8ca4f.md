# vehicle_appearance.common_tank_appearance

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicles
- **Identifier:** REPL://module/vehicle_appearance.common_tank_appearance
- **Objects:** 350
- **Updated:** 2026-12-02 11:23:18

## Objects

### vehicle_appearance.common_tank_appearance

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/vehicle_appearance/common_tank_appearance.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "ActivateContext", 
    "AppearanceState", 
    "BigWorld", 
    "CGF", 
    "CHASSIS_ITEM_TYPE", 
    "CgfTankNodes", 
    "ColliderTypes", 
    "CommonTankAppearance", 
    "CrashedTracksController", 
    "CustomEffectManager", 
    "DEFAULT_STICKERS_ALPHA", 
    "DeactivateContext", 
    "DebrisCrashedTrackComponent", 
    "DestroyContext", 
    "EffectSettings", 
    "EventManager", 
    "ExtraSlotsMapItem", 
    "GenericComponents", 
    "GunAnimators", 
    "Highlighter", 
    "HullAimingController", 
    "IS_EDITOR", 
    "MAIN_TRACK_PAIR_IDX", 
    "MATKIND_COUNT", 
    "MATKIND_COUNT_RANGE", 
    "MAX_DISTANCE", 
    "Math", 
    "ModelStatus", 
    "ModelsSetParams", 
    "NetworkFilters", 
    "Outfit", 
    "PartProperties", 
    "PrefabLoader", 
    "PrefabsMapItem", 
    "SafeEvent", 
    "SiegeEffectsController", 
    "TANK_FRICTION_EVENT", 
    "TankNodeNames", 
    "TankPartIndexes", 
    "TankPartNames", 
    "TankRenderMode", 
    "TankSoundObjectsIndexes", 
    "Triggers", 
    "UNKNOWN_RESPAWN_ID", 
    "UpdateContext", 
    "VEHICLE_PRIORITY_GROUP", 
    "VEHICLE_SIEGE_STATE", 
    "VariableStorageComponent", 
    "VehicleAppearanceComponent", 
    "VehicleDamageState", 
    "VehicleDecal", 
    "VehiclePartsTuple", 
    "VehicleShadowManager", 
    "VehicleSlots", 
    "VehicleStickers", 
    "Vehicular", 
    "WHEELED_CHASSIS_PRIORITY_GROUP", 
    "WoT", 
    "_LOD_DISTANCE_EXHAUST", 
    "_LOD_DISTANCE_TRAIL_PARTICLES", 
    "_logger", 
    "absolute_import", 
    "bound_effects", 
    "calcEffectMaterialIndex", 
    "camouflages", 
    "createVehicleComposition", 
    "gEffectsDisabled", 
    "getExtraSlotMap", 
    "getObjectSlots", 
    "isPlayerAvatar", 
    "isSpawnedBot", 
    "logging", 
    "material_kinds", 
    "math", 
    "model_assembler", 
    "random", 
    "removeComposition", 
    "resolveGunPrefabEffects", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.ActivateContext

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

**Additional Topics:** Vehicle Physics and Movement, Entities and Components, Maps and Environment

### vehicle_appearance.common_tank_appearance.ActivateContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ActivateContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ActivateContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.appearanceComponent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.ActivateContext.collisionObstaclesCollector

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 14

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.collisions

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.crashedTracksController

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 24

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.customEffectManager

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 21

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Visual Effects, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.detailedEngineState

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.dirtComponent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.ActivateContext.engineAudition

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.flyingInfoProvider

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.frictionAudition

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 23

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.ActivateContext.gameTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.gearbox

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.generalWheelsAnimator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Animation, Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.highlighter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 25

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.hullAimingController

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.ActivateContext.leveredSuspension

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 13

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.ActivateContext.lodCalculator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.suspension

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 12

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.ActivateContext.suspensionSound

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 16

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Sound and Audio, Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.tankWheelsAnimator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Animation, Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.terrainMatKindSensor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 22

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text, Maps and Environment

### vehicle_appearance.common_tank_appearance.ActivateContext.tessellationCollisionSensor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 15

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.trackNodesAnimator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 20

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Animation, Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.vehicleTraces

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 19

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.ActivateContext.vehicleTracks

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 18

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.ActivateContext.waterSensor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 17

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ActivateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text, Maps and Environment

### vehicle_appearance.common_tank_appearance.AppearanceState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ACTIVATED", 
    "COMPONENTS_CREATED", 
    "CONSTRUCTED", 
    "CREATED", 
    "DEACTIVATED", 
    "DESTROYED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.AppearanceState._member_type_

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
  "owner_class": "vehicle_appearance.common_tank_appearance.AppearanceState"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.CHASSIS_ITEM_TYPE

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CgfTankNodes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "TANK_ROOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, XML and Game Configuration

### vehicle_appearance.common_tank_appearance.ColliderTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DYNAMIC_COLLIDER", 
    "DYNAMIC_FLAG", 
    "HANGAR_FLAG", 
    "HANGAR_PLAYER_VEHICLE_COLLIDER", 
    "HANGAR_VEHICLE_COLLIDER", 
    "PLATOON_VEHICLE_COLLIDER", 
    "PLAYER_FLAG", 
    "PLAYER_VEHICLE_COLLIDER", 
    "TANK_FLAG", 
    "VEHICLE_COLLIDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 147, 
  "attribute_names": [
    "_CommonTankAppearance__animatorCallback", 
    "_CommonTankAppearance__assembleNonDamagedOnly", 
    "_CommonTankAppearance__onEngineStateGearUp", 
    "_CommonTankAppearance__postSetupFilter", 
    "_CommonTankAppearance__shouldCreatePhysicalDestroyedTracks", 
    "_CommonTankAppearance__shouldUseTrackCrashWithDebris", 
    "_CommonTankAppearance__updateEffectsLOD", 
    "_CommonTankAppearance__updateModelStatus", 
    "_addCrashedTrack", 
    "_attachStickers", 
    "_calcWeaponEnergy", 
    "_connectCollider", 
    "_createStickers", 
    "_delCrashedTrack", 
    "_destroyStickers", 
    "_destroySystems", 
    "_detachStickers", 
    "_getShotEffectCompositionItems", 
    "_getShotEffectSlotName", 
    "_getTrackPairIndicesToDestroy", 
    "_getWheelsFilters", 
    "_initDirtComponent", 
    "_initDrivetrain", 
    "_initEngineAudition", 
    "_initLodLinks", 
    "_initWheelsLinks", 
    "_initiateRecoil", 
    "_onCameraChanged", 
    "_onEngineStart", 
    "_onRequestModelsRefresh", 
    "_periodicUpdate", 
    "_prepareOutfit", 
    "_setFashions", 
    "_setOutfit", 
    "_setupModels", 
    "_setupTracks", 
    "_startSystems", 
    "_stopEffects", 
    "_stopSystems", 
    "_updateAttachments", 
    "_updateCurrTerrainMatKinds", 
    "_vehicleColliderInfo", 
    "activate", 
    "actualize", 
    "attachments", 
    "boundEffects", 
    "burnoutLevel", 
    "changeEngineMode", 
    "changeSiegeState", 
    "collisionObstaclesCollector", 
    "collisions", 
    "compoundModel", 
    "computeFullVehicleLength", 
    "computeVehicleHeight", 
    "construct", 
    "crashedTracksController", 
    "createVehicleComposition", 
    "customEffectManager", 
    "damageState", 
    "deactivate", 
    "destroy", 
    "detailedEngineState", 
    "detailedGunState", 
    "engineAudition", 
    "fashion", 
    "fashions", 
    "filter", 
    "flyingInfoProvider", 
    "frictionAudition", 
    "gearbox", 
    "getCurrentModelsSet", 
    "getTrackStates", 
    "getVehicle", 
    "getWheelsSteeringMax", 
    "gunAnimators", 
    "gunRecoil", 
    "hullAimingController", 
    "id", 
    "isActualVehicle", 
    "isAlive", 
    "isComponentsCreated", 
    "isCompositionReady", 
    "isConstructed", 
    "isCrewActive", 
    "isDestroyed", 
    "isFlying", 
    "isIgnoreEngineStart", 
    "isInWater", 
    "isLeftSideFlying", 
    "isObserver", 
    "isReady", 
    "isRightSideFlying", 
    "isTurretDetached", 
    "isUnderwater", 
    "leveredSuspension", 
    "maxTurretRotationSpeed", 
    "modelsSetParams", 
    "multiGunRecoil", 
    "onActivate", 
    "onComponentsCreate", 
    "onDeactivate", 
    "onDestroy", 
    "onSiegeStateChanged", 
    "onUnderWaterSwitch", 
    "onWaterSplash", 
    "outfit", 
    "playEffect", 
    "playEffectWithStopCallback", 
    "prerequisites", 
    "receiveShotImpulse", 
    "recoil", 
    "renderMode", 
    "resetSwingingAnimator", 
    "setCompositionReady", 
    "setGunRecoil", 
    "setIgnoreEngineStart", 
    "setSwingingAnimator", 
    "setUseEngStartControlIdle", 
    "setVehicleInfo", 
    "setupGunMatrixTargets", 
    "slotPrefabs", 
    "splineTracks", 
    "state", 
    "suspension", 
    "suspensionSound", 
    "swingingAnimator", 
    "terrainEffectMaterialNames", 
    "tessellationCollisionSensor", 
    "trackScrollController", 
    "tracks", 
    "transmissionSlip", 
    "turretDamaged", 
    "typeDescriptor", 
    "update", 
    "vRespawnID", 
    "vStrCD", 
    "vehicleStickers", 
    "vehicleTraces", 
    "waterHeight", 
    "waterSensor", 
    "weaponEnergy", 
    "wheelsAnimator", 
    "wheelsState", 
    "wheelsSteering"
  ], 
  "bases": [
    "cgf_client_common.prefab_loader.PrefabLoader"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__onEngineStateGearUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__shouldUseTrackCrashWithDebris

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pairIndex, shouldCreateDebris)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__updateEffectsLOD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lodCalculator, customEffectManager, waterSensor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Visual Effects, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__updateModelStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._addCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex, isSideFlying, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._destroyStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._getShotEffectSlotName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Visual Effects, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._getWheelsFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._initDirtComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._initDrivetrain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Camera and View, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._onEngineStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._setFashions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._setOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfitCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance._updateAttachments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentUuid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.collisionObstaclesCollector

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.collisions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.compoundModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.computeVehicleHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.crashedTracksController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.createVehicleComposition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.customEffectManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Visual Effects, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.detailedEngineState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.flyingInfoProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.gearbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.getTrackStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.getWheelsSteeringMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.gunRecoil

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isActualVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isComponentsCreated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isCrewActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isDestroyed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isLeftSideFlying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Events and Handlers

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.leveredSuspension

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.onActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.onDeactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.onUnderWaterSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isUnderWater)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Maps and Environment

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.renderMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Graphics and Rendering

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.setSwingingAnimator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Animation, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.setupGunMatrixTargets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.slotPrefabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.suspension

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.typeDescriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### vehicle_appearance.common_tank_appearance.CommonTankAppearance.wheelsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CrashedTracksController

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

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__applyVisibilityMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__getEmptyTrackStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pairsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__hasCrashedTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__isBrokenButDebris

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, side, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__loadModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, trackAssembler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__onModelLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resources)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__resetBrokenTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__setCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex, isBroken, hitPoint, isDebris)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__setupTrackAssembler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__setupTracksHiding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController.addCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController.delCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.CrashedTracksController.getPairsCnt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController.getTrackStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController.hasDebris

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController.isLeftTrackBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController.isRightTrackBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController.receiveShotImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction, impulse)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.CrashedTracksController.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visibilityMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.CrashedTracksController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.DEFAULT_STICKERS_ALPHA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent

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

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.boundEffects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

**Additional Topics:** Vehicle Customization, Visual Effects, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.createDebrisGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.debrisDesc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.debrisGameObject

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.hitPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.isLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.isPlayer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.modelsSet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.pairIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.removeDebrisGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.shouldCreateDebris

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.trackPairDesc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.vehicleDescriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.vehicleFilter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.wheelsGameObject

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.DestroyContext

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

**Additional Topics:** Vehicle Customization, Damage and Destruction, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.DestroyContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.DestroyContext"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.DestroyContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DestroyContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.DestroyContext"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.DestroyContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DestroyContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.DestroyContext"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.DestroyContext.appearanceComponent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DestroyContext"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.DestroyContext.vehicleTracks

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.DestroyContext"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.EffectSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "SETTINGS_NO", 
    "SETTING_DUST", 
    "SETTING_EXHAUST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Visual Effects, Equipment and Consumables, Resources and Configuration

### vehicle_appearance.common_tank_appearance.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers

### vehicle_appearance.common_tank_appearance.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.EventManager"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers

### vehicle_appearance.common_tank_appearance.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.EventManager"
}

**Additional Topics:** Events and Handlers, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.EventManager"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers

### vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "parentSlotName", 
    "slotName", 
    "transform"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem.parentSlotName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem.slotName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem.transform

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Highlighter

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Highlighter._Highlighter__doHighlightOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, status, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Missions and Objectives

### vehicle_appearance.common_tank_appearance.Highlighter._Highlighter__getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Highlighter._Highlighter__removeHighlightComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.Highlighter._Highlighter__updateHighlightComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, status, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.Highlighter.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Highlighter.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Highlighter.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Highlighter.highlight

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Highlighter.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Highlighter.isOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Highlighter.isSimpleEdge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Highlighter.removeHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Highlighter.resumeHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Highlighter.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Highlighter.setVehicleOwnership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Highlighter.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Highlighter.suspendHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Highlighter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.HullAimingController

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

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.HullAimingController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.HullAimingController"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.HullAimingController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.HullAimingController"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Damage and Destruction, Entities and Components

### vehicle_appearance.common_tank_appearance.HullAimingController.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.HullAimingController"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.HullAimingController.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleFilter, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.HullAimingController"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.MAIN_TRACK_PAIR_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.MATKIND_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.ModelStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "CRASHED", 
    "NORMAL"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.ModelsSetParams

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

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.ModelsSetParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.ModelsSetParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ModelsSetParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.ModelsSetParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ModelsSetParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.ModelsSetParams.attachments

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.ModelsSetParams.skin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.ModelsSetParams.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "_Outfit__getTypeRegions", 
    "_Outfit__itemsCounter", 
    "_Outfit__styleProgressionLevel", 
    "_Outfit__styleSerialNumber", 
    "_construct", 
    "_containers", 
    "_id", 
    "_originalCDT", 
    "_styleDescr", 
    "_validateVehicle", 
    "_vehicleCD", 
    "adjust", 
    "chassis", 
    "clear", 
    "containers", 
    "copy", 
    "customizationDisplayType", 
    "diff", 
    "discard", 
    "getContainer", 
    "gun", 
    "has", 
    "hull", 
    "id", 
    "invalidate", 
    "invalidateItemsCounter", 
    "isEmpty", 
    "isEqual", 
    "items", 
    "itemsCounter", 
    "itemsFull", 
    "misc", 
    "modelsSet", 
    "originalCustomizationDisplayType", 
    "pack", 
    "patch", 
    "progressionLevel", 
    "removePreview", 
    "removeStyle", 
    "serialNumber", 
    "setContainer", 
    "setProgressionLevel", 
    "setSerialNumber", 
    "slots", 
    "slotsData", 
    "style", 
    "turret", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.HasStrCD"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit._Outfit__getTypeRegions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit._construct

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit._validateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Security and Validation

### vehicle_appearance.common_tank_appearance.Outfit.adjust

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.Outfit.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.containers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.customizationDisplayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### vehicle_appearance.common_tank_appearance.Outfit.diff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Turrets and Guns

### vehicle_appearance.common_tank_appearance.Outfit.has

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.hull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Security and Validation

### vehicle_appearance.common_tank_appearance.Outfit.invalidateItemsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Statistics and Analytics, Vehicle Customization, Equipment and Consumables, Security and Validation

### vehicle_appearance.common_tank_appearance.Outfit.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.isEqual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.itemsCounter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Statistics and Analytics, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.itemsFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.misc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.modelsSet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.originalCustomizationDisplayType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### vehicle_appearance.common_tank_appearance.Outfit.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.patch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.progressionLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Progression and Economy

### vehicle_appearance.common_tank_appearance.Outfit.removePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.Outfit.removeStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.serialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.setContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.setProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Progression and Economy

### vehicle_appearance.common_tank_appearance.Outfit.setSerialNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.slots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.slotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.style

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.Outfit.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Turrets and Guns

### vehicle_appearance.common_tank_appearance.Outfit.vehicleCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.Outfit"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.PrefabLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_PrefabLoader__startPrefabLoad", 
    "_cancelPrefabLoadRequests", 
    "_clearLoadingQueue", 
    "_destroy", 
    "_flushLoadingQueue", 
    "isReady", 
    "loadPrefab"
  ], 
  "bases": [
    "cgf_client_common.game_object_holder.GameObjectHolder"
  ]
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.PrefabLoader._PrefabLoader__startPrefabLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefab, go, vector, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.PrefabLoader._cancelPrefabLoadRequests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.PrefabLoader._clearLoadingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Matchmaker and Matchmaking

### vehicle_appearance.common_tank_appearance.PrefabLoader._destroy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.PrefabLoader._flushLoadingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Matchmaker and Matchmaking

### vehicle_appearance.common_tank_appearance.PrefabLoader.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.PrefabLoader.loadPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefab, go, vector, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.PrefabsMapItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "path", 
    "slot"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.PrefabsMapItem.path

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabsMapItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, File System and Packages

### vehicle_appearance.common_tank_appearance.PrefabsMapItem.slot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_appearance.common_tank_appearance.PrefabsMapItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.SafeEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers

### vehicle_appearance.common_tank_appearance.SiegeEffectsController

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

**Additional Topics:** Vehicle Customization, Visual Effects, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.SiegeEffectsController._SiegeEffectsController__shake

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.SiegeEffectsController"
}

**Additional Topics:** Vehicle Customization, Visual Effects, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.SiegeEffectsController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.SiegeEffectsController"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Visual Effects, Entities and Components

### vehicle_appearance.common_tank_appearance.SiegeEffectsController.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.SiegeEffectsController"
}

**Additional Topics:** Vehicle Customization, Visual Effects, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.SiegeEffectsController.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.SiegeEffectsController"
}

**Additional Topics:** Vehicle Customization, Visual Effects, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.TankNodeNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, XML and Game Configuration

### vehicle_appearance.common_tank_appearance.TankPartIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.TankPartIndexes"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.TankPartNames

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.TankPartNames"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, XML and Game Configuration

### vehicle_appearance.common_tank_appearance.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.TankPartNames"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.TankSoundObjectsIndexes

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

**Additional Topics:** Sound and Audio, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.UNKNOWN_RESPAWN_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.UpdateContext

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

**Additional Topics:** Maps and Environment, Animation, Vehicle Customization, Visual Effects

### vehicle_appearance.common_tank_appearance.UpdateContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.UpdateContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new UpdateContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.UpdateContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new UpdateContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.UpdateContext.appearanceComponent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.UpdateContext.collisions

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.UpdateContext.customEffectManager

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

**Additional Topics:** Vehicle Customization, Visual Effects, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.UpdateContext.detailedEngineState

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.UpdateContext.generalWheelsAnimator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

**Additional Topics:** Animation, Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.UpdateContext.lodCalculator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.UpdateContext.siegeEffects

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

**Additional Topics:** Vehicle Customization, Visual Effects, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.UpdateContext.tankWheelsAnimator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

**Additional Topics:** Animation, Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.UpdateContext.terrainMatKindSensor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text, Maps and Environment

### vehicle_appearance.common_tank_appearance.UpdateContext.vehicleTraces

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.UpdateContext.waterSensor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.UpdateContext"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text, Maps and Environment

### vehicle_appearance.common_tank_appearance.VEHICLE_PRIORITY_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE.getMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VariableStorageComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getVarVal", 
    "modify"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.VariableStorageComponent.getVarVal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVarVal(self: cgf_modules.variable_components.VariableStorageComponent, arg0: BW::variables::VariableName) -> rttr::variant

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VariableStorageComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.VariableStorageComponent.modify

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

modify(self: cgf_modules.variable_components.VariableStorageComponent, arg0: cgf::GameObject, arg1: BW::variables::VariableName, arg2: BW::variables::VarValue) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VariableStorageComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.VehicleAppearanceComponent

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

### vehicle_appearance.common_tank_appearance.VehicleDamageState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "MODEL_STATE_NAMES", 
    "_VehicleDamageState__healthToStateMap", 
    "_VehicleDamageState__stateToModelEffectsMap", 
    "effect", 
    "getState", 
    "getStateParams", 
    "isAlive", 
    "isCrewActive", 
    "isCrewDeath", 
    "isCurrentModelDamaged", 
    "isCurrentModelExploded", 
    "isCurrentModelUndamaged", 
    "isDamagedModel", 
    "isExplodedModel", 
    "isSubmersionDeath", 
    "isUndamagedModel", 
    "modelState", 
    "state", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleDamageState.effect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Visual Effects, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleDamageState.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (health, isCrewActive, isUnderWater)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleDamageState.getStateParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isCrewActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isCrewDeath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isCurrentModelDamaged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isCurrentModelExploded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isCurrentModelUndamaged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isDamagedModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isExplodedModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isSubmersionDeath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleDamageState.isUndamagedModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleDamageState.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleDamageState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleDamageState.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health, isCrewActive, isUnderWater)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleDamageState"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehiclePartsTuple

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehiclePartsTuple(chassis, hull, turret, gun)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chassis", 
    "gun", 
    "hull", 
    "turret"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Turrets and Guns, Vehicle Customization, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.VehiclePartsTuple._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehiclePartsTuple"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehiclePartsTuple._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehiclePartsTuple object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehiclePartsTuple"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehiclePartsTuple._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehiclePartsTuple object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehiclePartsTuple"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehiclePartsTuple.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehiclePartsTuple"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicle Physics and Movement

### vehicle_appearance.common_tank_appearance.VehiclePartsTuple.gun

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehiclePartsTuple"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Turrets and Guns

### vehicle_appearance.common_tank_appearance.VehiclePartsTuple.hull

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehiclePartsTuple"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehiclePartsTuple.turret

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehiclePartsTuple"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Turrets and Guns

### vehicle_appearance.common_tank_appearance.VehicleShadowManager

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleShadowManager.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleShadowManager"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleShadowManager.changeCameraMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleShadowManager.changePlayerTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStatic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleShadowManager"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleShadowManager.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleShadowManager"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleShadowManager.reattachCompoundModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, oldCompoundModel, newCompoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleShadowManager.registerCompoundModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleShadowManager.unregisterCompoundModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleShadowManager.updatePlayerTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleShadowManager"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleSlots

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CHASSIS", 
    "GUN", 
    "GUN_COLLISION", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL", 
    "TURRET", 
    "TURRET_COLLISION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleSlots._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleSlots"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleStickers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_VehicleStickers__addChildPartDamageSticker", 
    "_VehicleStickers__addDamageStickerGO", 
    "_VehicleStickers__addParametrizedDamageSticker", 
    "_VehicleStickers__delParametrizedDamageSticker", 
    "_VehicleStickers__getDamageStickerGoByNetworkId", 
    "_VehicleStickers__getInsigniaAttachNode", 
    "_VehicleStickers__getSlotGoByComponentIdx", 
    "_VehicleStickers__setAlpha", 
    "_VehicleStickers__setShow", 
    "_createComponentSlots", 
    "_createDebugStickerPacks", 
    "_createGunSlots", 
    "_createStickerPacks", 
    "_filterClanEmblems", 
    "_hasModelsSetClanSlots", 
    "_mtvm_original_createStickerPacks", 
    "addDamageSticker", 
    "alpha", 
    "attach", 
    "attachInsigniaReceiverStickers", 
    "bindReceiver", 
    "delDamageSticker", 
    "detach", 
    "getCurrentInsigniaRank", 
    "getStickerPack", 
    "processPendingDamageStickers", 
    "setClanID", 
    "setInsigniaRank", 
    "show", 
    "unbindReceiver"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__addChildPartDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, stickerID, data, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__addDamageStickerGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (code, stickerID, data, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__addParametrizedDamageSticker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__delParametrizedDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__getDamageStickerGoByNetworkId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (code, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Networking and Protocols

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__getInsigniaAttachNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, insigniaType, isDamaged, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling, XML and Game Configuration

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__getSlotGoByComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__setAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alpha)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__setShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers._createComponentSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicleDesc, showEmblemsOnGun, modelsSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.VehicleStickers._createDebugStickerPacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDesc, outfit, insigniaRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Logging and Diagnostics, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers._createGunSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicleDesc, modelsSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers._createStickerPacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDesc, outfit, insigniaRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers._filterClanEmblems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Clans and Team Play, Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers._hasModelsSetClanSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicleDesc, modelsSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.VehicleStickers._mtvm_original_createStickerPacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDesc, outfit, insigniaRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers.addDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, stickerID, prefabEffIndex, data, collisionComponent, isCompositionReady, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers.alpha

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers.attach

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers.attachInsigniaReceiverStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclePart, modelLink, offsetToRootMatrix, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers.bindReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx, receiverId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers.delDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers.detach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers.getCurrentInsigniaRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers.getStickerPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers.processPendingDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisionComponent, isCompositionReady)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### vehicle_appearance.common_tank_appearance.VehicleStickers.setClanID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Clans and Team Play, Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers.setInsigniaRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, insigniaRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers.show

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance.VehicleStickers.unbindReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_appearance.common_tank_appearance.VehicleStickers"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Timers and Scheduling

### vehicle_appearance.common_tank_appearance._LOD_DISTANCE_EXHAUST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

200.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance._LOD_DISTANCE_TRAIL_PARTICLES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Customization, Visual Effects, Equipment and Consumables

### vehicle_appearance.common_tank_appearance._logger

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Logging and Diagnostics

### vehicle_appearance.common_tank_appearance.createVehicleComposition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.gEffectsDisabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Visual Effects, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.getExtraSlotMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDesc, appearance)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### vehicle_appearance.common_tank_appearance.getObjectSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.isSpawnedBot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.removeComposition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.resolveGunPrefabEffects

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gunPrefabEffects)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Visual Effects, Equipment and Consumables

### vehicle_appearance.common_tank_appearance.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### vehicle_appearance.common_tank_appearance.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

## Relationships

- vehicle_appearance.common_tank_appearance.AppearanceState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.AppearanceState - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.AppearanceState._member_type_ (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleShadowManager.changeCameraMode (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleShadowManager.activate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleShadowManager.updatePlayerTarget (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleShadowManager.deactivate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleShadowManager.changePlayerTarget (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleShadowManager.registerCompoundModel (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleShadowManager.reattachCompoundModel (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleShadowManager.unregisterCompoundModel (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Highlighter.status (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Highlighter.activate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Highlighter.suspendHighlight (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Highlighter.highlight (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Highlighter._Highlighter__doHighlightOperation (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Highlighter._Highlighter__updateHighlightComponent (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Highlighter.isOn (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Highlighter.setVehicle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Highlighter.isSimpleEdge (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Highlighter.removeHighlight (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Highlighter.deactivate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Highlighter.resumeHighlight (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Highlighter.isDisabled (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Highlighter._Highlighter__getVehicle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Highlighter.destroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Highlighter.setVehicleOwnership (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Highlighter - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Highlighter._Highlighter__removeHighlightComponent (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.EffectSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance - **IMPORTS** -> random (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance - **IMPORTS** -> NetworkFilters (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance.VehicleSlots - **INHERITS** -> enum.Enum (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.VehicleSlots - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleSlots._member_type_ (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance - **IMPORTS** -> vehicle_systems.camouflages (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance.ActivateContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.waterSensor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.tankWheelsAnimator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.crashedTracksController (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.ActivateContext._make (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.customEffectManager (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.ActivateContext._asdict (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.frictionAudition (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.gearbox (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.highlighter (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.gameTime (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.collisions (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.vehicleTracks (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.suspension (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.detailedEngineState (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.engineAudition (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.generalWheelsAnimator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.ActivateContext._replace (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.hullAimingController (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.trackNodesAnimator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.flyingInfoProvider (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.vehicleTraces (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.lodCalculator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.tessellationCollisionSensor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.dirtComponent (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.leveredSuspension (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.collisionObstaclesCollector (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.terrainMatKindSensor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ActivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ActivateContext.suspensionSound (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.VehicleDamageState.modelState (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleDamageState.getState (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.VehicleDamageState.isAlive (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleDamageState.isDamagedModel (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleDamageState.update (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.VehicleDamageState.effect (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.VehicleDamageState.isCurrentModelUndamaged (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleDamageState.getStateParams (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.VehicleDamageState.isSubmersionDeath (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.VehicleDamageState.isCurrentModelExploded (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleDamageState.isUndamagedModel (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.VehicleDamageState.isCrewDeath (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.VehicleDamageState.state (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.VehicleDamageState.isCrewActive (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleDamageState.isExplodedModel (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.VehicleDamageState.isCurrentModelDamaged (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehiclePartsTuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.VehiclePartsTuple - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehiclePartsTuple._make (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehiclePartsTuple - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.VehiclePartsTuple.hull (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehiclePartsTuple - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehiclePartsTuple._replace (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehiclePartsTuple - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.VehiclePartsTuple.chassis (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehiclePartsTuple - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehiclePartsTuple._asdict (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehiclePartsTuple - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.VehiclePartsTuple.turret (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehiclePartsTuple - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.VehiclePartsTuple.gun (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance - **IMPORTS** -> Math (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance.UpdateContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.UpdateContext.waterSensor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.UpdateContext.tankWheelsAnimator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.UpdateContext.lodCalculator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.UpdateContext.detailedEngineState (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.UpdateContext._make (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.UpdateContext.customEffectManager (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.UpdateContext.generalWheelsAnimator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.UpdateContext._replace (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.UpdateContext - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.UpdateContext._asdict (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.UpdateContext.vehicleTraces (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.UpdateContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.UpdateContext.siegeEffects (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.UpdateContext.collisions (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.UpdateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.UpdateContext.terrainMatKindSensor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.EventManager - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.EventManager.hasAnyListener (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.EventManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.EventManager.clear (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.EventManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.EventManager.register (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.TankNodeNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance - **IMPORTS** -> WoT (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance.ModelsSetParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.ModelsSetParams - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.ModelsSetParams._make (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.ModelsSetParams - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.ModelsSetParams._replace (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.ModelsSetParams - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ModelsSetParams.state (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ModelsSetParams - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.ModelsSetParams._asdict (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.ModelsSetParams - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ModelsSetParams.skin (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ModelsSetParams - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ModelsSetParams.attachments (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem.parentSlotName (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem.slotName (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.ExtraSlotsMapItem.transform (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.isPlayer (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.debrisDesc (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.boundEffects (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.vehicleFilter (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.shouldCreateDebris (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.modelsSet (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.trackPairDesc (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.hitPoint (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.pairIndex (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.createDebrisGameObject (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.debrisGameObject (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.removeDebrisGameObject (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.isLeft (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.vehicleDescriptor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DebrisCrashedTrackComponent.wheelsGameObject (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleAppearanceComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.ColliderTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.SiegeEffectsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.SiegeEffectsController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.SiegeEffectsController._SiegeEffectsController__shake (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.SiegeEffectsController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.SiegeEffectsController.destroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.SiegeEffectsController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.SiegeEffectsController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.SiegeEffectsController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.SiegeEffectsController.tick (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.TankPartNames - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.TankPartNames - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VariableStorageComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.VariableStorageComponent - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VariableStorageComponent.modify (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VariableStorageComponent - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VariableStorageComponent.getVarVal (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance - **IMPORTS** -> math (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance - **IMPORTS** -> vehicle_systems.model_assembler (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance.PrefabsMapItem - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.PrefabsMapItem - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.PrefabsMapItem.slot (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.PrefabsMapItem - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.PrefabsMapItem.path (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.PrefabLoader - **INHERITS** -> cgf_client_common.game_object_holder.GameObjectHolder (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.PrefabLoader - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.PrefabLoader._cancelPrefabLoadRequests (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.PrefabLoader - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.PrefabLoader.isReady (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.PrefabLoader - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.PrefabLoader.loadPrefab (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.PrefabLoader - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.PrefabLoader._clearLoadingQueue (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.PrefabLoader - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.PrefabLoader._destroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.PrefabLoader - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.PrefabLoader._flushLoadingQueue (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.PrefabLoader - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.PrefabLoader._PrefabLoader__startPrefabLoad (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CHASSIS_ITEM_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.TankSoundObjectsIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance - **IMPORTS** -> Triggers (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__addChildPartDamageSticker (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers.setClanID (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers.processPendingDamageStickers (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers._mtvm_original_createStickerPacks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.VehicleStickers.show (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__getInsigniaAttachNode (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__addParametrizedDamageSticker (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__getDamageStickerGoByNetworkId (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers.delDamageSticker (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers._createGunSlots (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__setAlpha (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.VehicleStickers.alpha (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers.detach (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers.getStickerPack (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__addDamageStickerGO (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers.addDamageSticker (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers._filterClanEmblems (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers.bindReceiver (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers._createDebugStickerPacks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers._createComponentSlots (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__getSlotGoByComponentIdx (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers.unbindReceiver (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers.getCurrentInsigniaRank (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers.attach (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__delParametrizedDamageSticker (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers._createStickerPacks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers.attachInsigniaReceiverStickers (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers.setInsigniaRank (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers._hasModelsSetClanSlots (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleStickers - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleStickers._VehicleStickers__setShow (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.DestroyContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.DestroyContext - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.DestroyContext._make (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.DestroyContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DestroyContext.vehicleTracks (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DestroyContext - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.DestroyContext._replace (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.DestroyContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DestroyContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DestroyContext - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.DestroyContext._asdict (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CgfTankNodes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_appearance.common_tank_appearance.HullAimingController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.HullAimingController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.HullAimingController.deactivate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.HullAimingController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.HullAimingController.destroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.HullAimingController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.HullAimingController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.HullAimingController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.HullAimingController.setData (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance - **IMPORTS** -> Vehicular (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance.SafeEvent - **INHERITS** -> Event.Event (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.TankPartIndexes - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance - **IMPORTS** -> material_kinds (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController.activate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__setCrashedTrack (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController.receiveShotImpulse (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController.getTrackStates (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__reset (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__loadModel (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController.hasDebris (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController.addCrashedTrack (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController.setVehicle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__setupTrackAssembler (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController.delCrashedTrack (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__hasCrashedTracks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController.isRightTrackBroken (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController.deactivate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__resetBrokenTracks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController.isLeftTrackBroken (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController.getPairsCnt (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__getEmptyTrackStates (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__onModelLoaded (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController.destroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController.setVisible (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__setupTracksHiding (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__applyVisibilityMask (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CrashedTracksController._CrashedTracksController__isBrokenButDebris (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **INHERITS** -> gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.setContainer (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.invalidate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.setSerialNumber (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.invalidateItemsCounter (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Outfit.misc (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.diff (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.slots (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Outfit.id (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Outfit.style (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit._validateVehicle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit._construct (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Outfit.turret (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.getContainer (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.isEmpty (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.removePreview (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Outfit.vehicleCD (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.has (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.containers (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.customizationDisplayType (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Outfit.itemsCounter (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Outfit.hull (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Outfit.chassis (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Outfit.modelsSet (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.copy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Outfit.progressionLevel (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.items (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.clear (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Outfit.serialNumber (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Outfit.gun (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.patch (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.adjust (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.removeStyle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.setProgressionLevel (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.slotsData (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.isEqual (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.discard (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.itemsFull (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.Outfit - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.Outfit.pack (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **INHERITS** -> cgf_client_common.prefab_loader.PrefabLoader (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.isReady (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.crashedTracksController (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._onEngineStart (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._onCameraChanged (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.isObserver (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__onEngineStateGearUp (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.getVehicle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.wheelsState (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.renderMode (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._destroyStickers (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._updateAttachments (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.isActualVehicle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.createVehicleComposition (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._getWheelsFilters (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__updateModelStatus (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.onDestroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.suspension (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.isDestroyed (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._setFashions (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.isCrewActive (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.onDeactivate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.detailedEngineState (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.computeVehicleHeight (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.compoundModel (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.onUnderWaterSwitch (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.onActivate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.destroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.gearbox (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.flyingInfoProvider (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__shouldUseTrackCrashWithDebris (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__updateEffectsLOD (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.leveredSuspension (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.collisionObstaclesCollector (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.setSwingingAnimator (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.isLeftSideFlying (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._initDirtComponent (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.activate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.gunRecoil (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.customEffectManager (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._setOutfit (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._addCrashedTrack (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.getWheelsSteeringMax (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.setupGunMatrixTargets (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.typeDescriptor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.deactivate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._initDrivetrain (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.collisions (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.state (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.slotPrefabs (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.getTrackStates (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._getShotEffectSlotName (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.isComponentsCreated (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__animatorCallback (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._updateCurrTerrainMatKinds (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._prepareOutfit (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__shouldCreatePhysicalDestroyedTracks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.boundEffects (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.vRespawnID (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.engineAudition (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.changeEngineMode (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.getCurrentModelsSet (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.detailedGunState (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.outfit (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.tracks (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.terrainEffectMaterialNames (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__postSetupFilter (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._stopSystems (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.trackScrollController (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.vehicleTraces (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._destroySystems (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.tessellationCollisionSensor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.changeSiegeState (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._stopEffects (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.gunAnimators (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.actualize (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.onComponentsCreate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.waterSensor (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.burnoutLevel (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._initiateRecoil (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._periodicUpdate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.setUseEngStartControlIdle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._getTrackPairIndicesToDestroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.isUnderwater (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.setCompositionReady (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.multiGunRecoil (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.isTurretDetached (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.setVehicleInfo (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.wheelsAnimator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.attachments (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.weaponEnergy (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._onRequestModelsRefresh (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._calcWeaponEnergy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.construct (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.playEffectWithStopCallback (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._initLodLinks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._initEngineAudition (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.onSiegeStateChanged (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.vStrCD (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.isConstructed (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.isAlive (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.recoil (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.hullAimingController (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._connectCollider (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._vehicleColliderInfo (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._getShotEffectCompositionItems (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.splineTracks (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.modelsSetParams (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.damageState (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.prerequisites (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._setupTracks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.setIgnoreEngineStart (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.isCompositionReady (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.isFlying (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.fashion (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.waterHeight (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._delCrashedTrack (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.frictionAudition (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.id (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.setGunRecoil (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.filter (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.vehicleStickers (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._createStickers (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.onWaterSplash (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._CommonTankAppearance__assembleNonDamagedOnly (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.wheelsSteering (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._detachStickers (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.computeFullVehicleLength (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.turretDamaged (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.resetSwingingAnimator (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.receiveShotImpulse (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.update (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.playEffect (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.isRightSideFlying (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.swingingAnimator (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.isIgnoreEngineStart (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.isInWater (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._setupModels (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._attachStickers (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._startSystems (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.transmissionSlip (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.fashions (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance._initWheelsLinks (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.maxTurretRotationSpeed (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance.suspensionSound (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.VehicleDecal - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.VehicleDecal - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleDecal.onSettingsChanged (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleDecal._VehicleDecal__reattach (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleDecal.create (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleDecal._VehicleDecal__createDecal (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleDecal._VehicleDecal__attach (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleDecal.attach (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleDecal._VehicleDecal__createDecals (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleDecal.destroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleDecal.detach (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.VehicleDecal - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.VehicleDecal.getDecalType (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.CustomEffectManager.variables (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager.enable (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager._CustomEffectManager__getScrollParams (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager.enableSelectors (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager.setWheelsData (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager.setVehicle (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager.disableSelectors (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager.update (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager.deactivate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager.getParameter (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager.onGearUp (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager.scheduleResetForEffect (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager._CustomEffectManager__createChassisCenterNodes (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager._CustomEffectManager__correctWaterNodes (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager.remapNode (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager.destroy (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager.activate (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.CustomEffectManager.disableDefaultSelectors (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.PartProperties - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance.GunAnimators - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.GunAnimators - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.GunAnimators.set (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.GunAnimators - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.GunAnimators.get (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.GunAnimators - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.GunAnimators.setup (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- vehicle_appearance.common_tank_appearance.TankRenderMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.DeactivateContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.common_tank_appearance.DeactivateContext - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.DeactivateContext._make (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.DeactivateContext - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.DeactivateContext._replace (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.DeactivateContext - **DECLARES_METHOD** -> vehicle_appearance.common_tank_appearance.DeactivateContext._asdict (Runtime class dictionary)
- vehicle_appearance.common_tank_appearance.DeactivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DeactivateContext.flyingInfoProvider (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DeactivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DeactivateContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DeactivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DeactivateContext.collisions (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance.DeactivateContext - **DECLARES_PROPERTY** -> vehicle_appearance.common_tank_appearance.DeactivateContext.shadowManager (Runtime property descriptor)
- vehicle_appearance.common_tank_appearance - **IMPORTS** -> helpers.bound_effects (Runtime module namespace reference)