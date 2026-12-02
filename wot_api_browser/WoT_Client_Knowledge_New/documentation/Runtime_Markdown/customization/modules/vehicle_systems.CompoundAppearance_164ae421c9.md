# vehicle_systems.CompoundAppearance

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/vehicle_systems.CompoundAppearance
- **Objects:** 350
- **Updated:** 2026-12-02 11:23:19

## Objects

### vehicle_systems.CompoundAppearance

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/CompoundAppearance.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "AppearanceDeactivatedEvent", 
    "BattleReplay", 
    "BigWorld", 
    "CGF", 
    "CommonTankAppearance", 
    "Compound", 
    "CompoundAppearance", 
    "CompoundHolder", 
    "CrashedTracksController", 
    "CustomEffectManager", 
    "DEFAULT_TRACK_HIT_VECTOR", 
    "DIRT_UPDATE_MIN_TIME", 
    "DamageFromShotDecoder", 
    "EffectSettings", 
    "Event", 
    "GenericComponents", 
    "Highlighter", 
    "HullAimingController", 
    "IntEnum", 
    "LOG_ERROR", 
    "MAIN_TRACK_PAIR_IDX", 
    "Math", 
    "PartsGameObjects", 
    "ReparentToRootOnHierarchyDestroy", 
    "ShakeReason", 
    "SiegeEffectsController", 
    "SoundGroups", 
    "SpecialKeyPointNames", 
    "TankNodeNames", 
    "TankPartIndexes", 
    "TankSoundObjectsIndexes", 
    "TerrainCircleComponent", 
    "UpdateDirtContext", 
    "VehicleAppearanceComponent", 
    "VehiclePartsTuple", 
    "VehicleShadowManager", 
    "Vehicular", 
    "_ActivationState", 
    "_CAMOUFLAGE_MIN_INTENSITY", 
    "_DIRT_ALPHA", 
    "_GUN_RECOIL_NODE_NAME", 
    "_MIN_DEPTH_FOR_HEAVY_SPLASH", 
    "_MOVE_THROUGH_WATER_SOUND", 
    "_PERIODIC_TIME_DIRT", 
    "_PITCH_SWINGING_MODIFIERS", 
    "_PostmortemContext", 
    "_ROOT_NODE_NAME", 
    "_logger", 
    "absolute_import", 
    "camouflages", 
    "constants", 
    "division", 
    "engine_state", 
    "findFirst", 
    "items", 
    "loadingPriority", 
    "logging", 
    "makeCallbackWeak", 
    "math", 
    "model_assembler", 
    "partial", 
    "range", 
    "removeComposition", 
    "tan", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.AppearanceDeactivatedEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CommonTankAppearance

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

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__animatorCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Animation, Client-Server Communication, Equipment and Consumables

### vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__assembleNonDamagedOnly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceRefs, isPlayer, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__onEngineStateGearUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__postSetupFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, suspension, leveredSuspension)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__shouldCreatePhysicalDestroyedTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__shouldUseTrackCrashWithDebris

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pairIndex, shouldCreateDebris)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Vehicle Physics and Movement

### vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__updateEffectsLOD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lodCalculator, customEffectManager, waterSensor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Visual Effects, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__updateModelStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._addCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex, isSideFlying, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Vehicle Physics and Movement

### vehicle_systems.CompoundAppearance.CommonTankAppearance._attachStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Timers and Scheduling

### vehicle_systems.CompoundAppearance.CommonTankAppearance._calcWeaponEnergy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._connectCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._createStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Timers and Scheduling

### vehicle_systems.CompoundAppearance.CommonTankAppearance._delCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Vehicle Physics and Movement

### vehicle_systems.CompoundAppearance.CommonTankAppearance._destroyStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._destroySystems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._detachStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Timers and Scheduling

### vehicle_systems.CompoundAppearance.CommonTankAppearance._getShotEffectCompositionItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Visual Effects, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._getShotEffectSlotName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Visual Effects, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._getTrackPairIndicesToDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pairIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._getWheelsFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._initDirtComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.CompoundAppearance.CommonTankAppearance._initDrivetrain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._initEngineAudition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._initLodLinks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._initWheelsLinks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, generalWheelsAnimator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._initiateRecoil

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunNodeName, gunFireNodeName, gunRecoil)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Camera and View, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._onEngineStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._onRequestModelsRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### vehicle_systems.CompoundAppearance.CommonTankAppearance._periodicUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Timers and Scheduling

### vehicle_systems.CompoundAppearance.CommonTankAppearance._prepareOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfitCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._setFashions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._setOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfitCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._setupModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._setupTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceRefs, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Vehicle Physics and Movement

### vehicle_systems.CompoundAppearance.CommonTankAppearance._startSystems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._stopEffects

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Visual Effects, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._stopSystems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._updateAttachments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._updateCurrTerrainMatKinds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, terrainMatKindSensor, vehicleTraces)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Maps and Environment, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance._vehicleColliderInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentUuid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.actualize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.attachments

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.boundEffects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Visual Effects, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.burnoutLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.changeEngineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.changeSiegeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.collisionObstaclesCollector

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.collisions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.compoundModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.computeFullVehicleLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.computeVehicleHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayer, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.crashedTracksController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.createVehicleComposition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.customEffectManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Visual Effects, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.damageState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.detailedEngineState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.detailedGunState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.engineAudition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.fashion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.fashions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.flyingInfoProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.frictionAudition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Vehicle Physics and Movement

### vehicle_systems.CompoundAppearance.CommonTankAppearance.gearbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.getCurrentModelsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.getTrackStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Vehicle Physics and Movement

### vehicle_systems.CompoundAppearance.CommonTankAppearance.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.getWheelsSteeringMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.gunAnimators

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Animation, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.gunRecoil

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.hullAimingController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Entities and Components, Equipment and Consumables

### vehicle_systems.CompoundAppearance.CommonTankAppearance.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isActualVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isComponentsCreated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isCompositionReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isConstructed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isCrewActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isDestroyed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isFlying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isIgnoreEngineStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isInWater

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Maps and Environment, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isLeftSideFlying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Client-Server Communication, Equipment and Consumables, Events and Handlers

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isRightSideFlying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Turrets and Guns

### vehicle_systems.CompoundAppearance.CommonTankAppearance.isUnderwater

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Maps and Environment, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.leveredSuspension

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Vehicle Physics and Movement

### vehicle_systems.CompoundAppearance.CommonTankAppearance.maxTurretRotationSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Turrets and Guns

### vehicle_systems.CompoundAppearance.CommonTankAppearance.modelsSetParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.multiGunRecoil

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.onActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.onComponentsCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.CompoundAppearance.CommonTankAppearance.onDeactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.onUnderWaterSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isUnderWater)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Maps and Environment, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.onWaterSplash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waterHitPoint, isHeavySplash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Maps and Environment, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.outfit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.playEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kind, *modifs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Visual Effects, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.playEffectWithStopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Client-Server Communication, Visual Effects, Equipment and Consumables

### vehicle_systems.CompoundAppearance.CommonTankAppearance.prerequisites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.receiveShotImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction, impulse)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.recoil

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.renderMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.resetSwingingAnimator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Animation, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.setCompositionReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ready)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.setGunRecoil

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.setIgnoreEngineStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.setSwingingAnimator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Animation, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.setUseEngStartControlIdle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles

### vehicle_systems.CompoundAppearance.CommonTankAppearance.setupGunMatrixTargets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.slotPrefabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.splineTracks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Vehicle Physics and Movement

### vehicle_systems.CompoundAppearance.CommonTankAppearance.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.suspension

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Vehicle Physics and Movement

### vehicle_systems.CompoundAppearance.CommonTankAppearance.suspensionSound

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Sound and Audio, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.swingingAnimator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Animation, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.terrainEffectMaterialNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Visual Effects, Equipment and Consumables, Maps and Environment

### vehicle_systems.CompoundAppearance.CommonTankAppearance.tessellationCollisionSensor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.trackScrollController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.tracks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Vehicle Physics and Movement

### vehicle_systems.CompoundAppearance.CommonTankAppearance.transmissionSlip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Missions and Objectives, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.turretDamaged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.typeDescriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Python API and Object Model

### vehicle_systems.CompoundAppearance.CommonTankAppearance.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.vRespawnID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.vStrCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.vehicleStickers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Timers and Scheduling

### vehicle_systems.CompoundAppearance.CommonTankAppearance.vehicleTraces

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.waterHeight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Maps and Environment, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.waterSensor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Maps and Environment, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.weaponEnergy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.wheelsAnimator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Animation, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.wheelsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CommonTankAppearance.wheelsSteering

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CommonTankAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CompoundAppearance

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 81, 
  "attribute_names": [
    "_CompoundAppearance__activateOnModelUpdate", 
    "_CompoundAppearance__applyVehicleOutfit", 
    "_CompoundAppearance__arenaPeriodChanged", 
    "_CompoundAppearance__attachTerrainCircle", 
    "_CompoundAppearance__createTerrainCircle", 
    "_CompoundAppearance__destroyEngineAudition", 
    "_CompoundAppearance__linkCompound", 
    "_CompoundAppearance__onCrewKilled", 
    "_CompoundAppearance__onModelsRefresh", 
    "_CompoundAppearance__prepareSystemsForDamagedVehicle", 
    "_CompoundAppearance__processPostmortemComponents", 
    "_CompoundAppearance__reparentEffects", 
    "_CompoundAppearance__requestModelsRefresh", 
    "_CompoundAppearance__setTurbochargerSound", 
    "_CompoundAppearance__updateClanSticker", 
    "_CompoundAppearance__updateInsigniaSticker", 
    "_CompoundAppearance__updateStickers", 
    "_CompoundAppearance__updateTransmissionScroll", 
    "_CompoundAppearance__vehicleUpdated", 
    "_attachStickers", 
    "_getWheelsFilters", 
    "_initDirtComponent", 
    "_initiateRecoil", 
    "_mtvm_original_prepareOutfit", 
    "_onCameraChanged", 
    "_onEngineStart", 
    "_periodicUpdate", 
    "_prepareOutfit", 
    "_startSystems", 
    "_vehicleColliderInfo", 
    "addCameraCollider", 
    "addCrashedTrack", 
    "addDamageSticker", 
    "addSimulatedCrashedTrack", 
    "addTempGameObject", 
    "burnoutLevel", 
    "changeDrawPassVisibility", 
    "changeVisibility", 
    "computeFullVehicleLength", 
    "construct", 
    "deactivate", 
    "delCrashedTrack", 
    "deviceStateChanged", 
    "disableCustomEffects", 
    "getBounds", 
    "getWheelsSteeringMax", 
    "hideTerrainCircle", 
    "highlighter", 
    "isActualVehicle", 
    "isTerrainCircleVisible", 
    "maxTurretRotationSpeed", 
    "onActivate", 
    "onChassisDestroySound", 
    "onDeactivate", 
    "onDestroy", 
    "onEngineDamageRisk", 
    "onFriction", 
    "onUnderWaterSwitch", 
    "onVehicleHealthChanged", 
    "onWaterSplash", 
    "receiveShotImpulse", 
    "removeCameraCollider", 
    "removeDamageSticker", 
    "removeTempGameObject", 
    "removeTempGameObjectIfExists", 
    "setVehicle", 
    "setVehicleInfo", 
    "setupGunMatrixTargets", 
    "showAmmoBayEffect", 
    "showStickers", 
    "showTerrainCircle", 
    "stopSwinging", 
    "turretDamaged", 
    "updateDirt", 
    "updateTracksScroll", 
    "updateTurretVisibility", 
    "wheelsState", 
    "wheelsSteering"
  ], 
  "bases": [
    "vehicle_appearance.common_tank_appearance.CommonTankAppearance"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__activateOnModelUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__applyVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__createTerrainCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__destroyEngineAudition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__linkCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__onModelsRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modelState, resourceList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__prepareSystemsForDamagedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, isTurretDetached, postmrtCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__processPostmortemComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postmrtCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__reparentEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__setTurbochargerSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__updateInsigniaSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Timers and Scheduling, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__updateTransmissionScroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wheelsAnimator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__vehicleUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._getWheelsFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._initiateRecoil

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunNodeName, gunFireNodeName, gunRecoil)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._mtvm_original_prepareOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfitCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._onEngineStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._periodicUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Timers and Scheduling, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance._vehicleColliderInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance.addDamageSticker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Timers and Scheduling

### vehicle_systems.CompoundAppearance.CompoundAppearance.addTempGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance.burnoutLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance.changeVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modelVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayer, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance.delCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.CompoundAppearance.CompoundAppearance.deviceStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance.isActualVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance.isTerrainCircleVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance.onActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance.onChassisDestroySound

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CompoundAppearance.onDeactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance.onUnderWaterSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isUnderWater)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance.removeTempGameObjectIfExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance.setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CompoundAppearance.stopSwinging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundAppearance.wheelsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CompoundHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController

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

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__applyVisibilityMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__getEmptyTrackStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pairsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__hasCrashedTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__isBrokenButDebris

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, side, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__loadModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, trackAssembler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__onModelLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resources)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__resetBrokenTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__setCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex, isBroken, hitPoint, isDebris)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__setupTrackAssembler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__setupTracksHiding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController.addCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController.delCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CrashedTracksController.getPairsCnt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController.getTrackStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController.hasDebris

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeft, pairIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController.isLeftTrackBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController.isRightTrackBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController.receiveShotImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction, impulse)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CrashedTracksController.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visibilityMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CrashedTracksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CustomEffectManager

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

### vehicle_systems.CompoundAppearance.CustomEffectManager._CustomEffectManager__correctWaterNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waterSensor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Maps and Environment, Platform and System Integration

### vehicle_systems.CompoundAppearance.CustomEffectManager._CustomEffectManager__createChassisCenterNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CustomEffectManager._CustomEffectManager__getScrollParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (trackScrolldelta, hasContact, matKindsUnderTrack, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CustomEffectManager.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CustomEffectManager.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CustomEffectManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.CustomEffectManager.disableDefaultSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, disableChassis, disableHull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CustomEffectManager.disableSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CustomEffectManager.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CustomEffectManager.enableSelectors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CustomEffectManager.getParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CustomEffectManager.onGearUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CustomEffectManager.remapNode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CustomEffectManager.scheduleResetForEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, varName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Timers and Scheduling

### vehicle_systems.CompoundAppearance.CustomEffectManager.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CustomEffectManager.setWheelsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor, wheelsAnimator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CustomEffectManager.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wheelsAnimator, engineState, waterSensor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.CustomEffectManager.variables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.CustomEffectManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.DIRT_UPDATE_MIN_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.05

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ShotPoint", 
    "_ENCODED_SEGMENT_BITS", 
    "_PRIMARY_COLLISION_INDEX", 
    "collideHitPoint", 
    "convertComponentIndex", 
    "convertDynCollisionToParentCtx", 
    "encodeHitPoint", 
    "getNetworkIDFromEncodedHitPoint", 
    "getPartIndexByNetworkID", 
    "getPartName", 
    "hasDamaged", 
    "parseDamageStickerHitPoint", 
    "parseHitPoint", 
    "parseHitPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.ShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

ShotPoint(componentName, componentIdx, matrix, hitEffectCode, hitEffectGroup, isDynCollision, hitType, shellType, caliber, normal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Visual Effects, Entities and Components

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.collideHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.convertComponentIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collisionRes, compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.encodeHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Networking and Protocols, Platform and System Integration

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.getPartIndexByNetworkID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, spaceID, networkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Networking and Protocols, Platform and System Integration

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.getPartName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (partIndex, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.hasDamaged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleHitEffectCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.parseDamageStickerHitPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Timers and Scheduling

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.parseHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.DamageFromShotDecoder.parseHitPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoints, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.EffectSettings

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

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### vehicle_systems.CompoundAppearance.Highlighter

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

### vehicle_systems.CompoundAppearance.Highlighter._Highlighter__doHighlightOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, status, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.Highlighter._Highlighter__getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.Highlighter._Highlighter__removeHighlightComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.CompoundAppearance.Highlighter._Highlighter__updateHighlightComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, status, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.CompoundAppearance.Highlighter.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.Highlighter.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.Highlighter.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.Highlighter.highlight

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.Highlighter.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.Highlighter.isOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.Highlighter.isSimpleEdge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.Highlighter.removeHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.Highlighter.resumeHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.Highlighter.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.Highlighter.setVehicleOwnership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.Highlighter.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.Highlighter.suspendHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.Highlighter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.HullAimingController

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

### vehicle_systems.CompoundAppearance.HullAimingController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.HullAimingController"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.HullAimingController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.HullAimingController"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Entities and Components, Equipment and Consumables

### vehicle_systems.CompoundAppearance.HullAimingController.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.HullAimingController"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.HullAimingController.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleFilter, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.HullAimingController"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.IntEnum._member_type_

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
  "owner_class": "vehicle_systems.CompoundAppearance.IntEnum"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.MAIN_TRACK_PAIR_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.CompoundAppearance.PartsGameObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "getExistingGameObject", 
    "getPartGameObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.PartsGameObjects.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.PartsGameObjects"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.PartsGameObjects.getExistingGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.PartsGameObjects"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.PartsGameObjects.getPartGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partName, spaceID, parentGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.PartsGameObjects"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.ReparentToRootOnHierarchyDestroy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.ShakeReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "HIT", 
    "HIT_NO_DAMAGE", 
    "OWN_SHOT", 
    "OWN_SHOT_DELAYED", 
    "SPLASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.SiegeEffectsController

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

### vehicle_systems.CompoundAppearance.SiegeEffectsController._SiegeEffectsController__shake

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.SiegeEffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.SiegeEffectsController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.SiegeEffectsController"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### vehicle_systems.CompoundAppearance.SiegeEffectsController.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.SiegeEffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.SiegeEffectsController.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.SiegeEffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.SpecialKeyPointNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "END", 
    "START", 
    "STATIC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.TankNodeNames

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

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, XML and Game Configuration

### vehicle_systems.CompoundAppearance.TankPartIndexes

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

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.TankPartIndexes"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.TankSoundObjectsIndexes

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

**Additional Topics:** Vehicles, Sound and Audio, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.TerrainCircleComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CUT_OFF_ANGLE", 
    "_TerrainCircleComponent__attachAreaVisualToModel", 
    "_TerrainCircleComponent__create", 
    "_TerrainCircleComponent__detachAreaVisualFromModel", 
    "_TerrainCircleComponent__getUpdateInterval", 
    "_TerrainCircleComponent__removeMotor", 
    "_TerrainCircleComponent__setMotor", 
    "_TerrainCircleComponent__update", 
    "attach", 
    "configure", 
    "destroy", 
    "detach", 
    "isAttached", 
    "isVisible", 
    "setVisible"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__attachAreaVisualToModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__detachAreaVisualFromModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__getUpdateInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__removeMotor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__setMotor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicle_systems.CompoundAppearance.TerrainCircleComponent.attach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicle_systems.CompoundAppearance.TerrainCircleComponent.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, radius, terrainCircleSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicle_systems.CompoundAppearance.TerrainCircleComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.CompoundAppearance.TerrainCircleComponent.detach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicle_systems.CompoundAppearance.TerrainCircleComponent.isAttached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicle_systems.CompoundAppearance.TerrainCircleComponent.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicle_systems.CompoundAppearance.TerrainCircleComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.TerrainCircleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicle_systems.CompoundAppearance.VehicleAppearanceComponent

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

### vehicle_systems.CompoundAppearance.VehiclePartsTuple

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

**Additional Topics:** Turrets and Guns, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.VehiclePartsTuple._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.VehiclePartsTuple._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehiclePartsTuple object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.VehiclePartsTuple._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehiclePartsTuple object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.VehiclePartsTuple.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.CompoundAppearance.VehiclePartsTuple.gun

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Turrets and Guns, Vehicles

### vehicle_systems.CompoundAppearance.VehiclePartsTuple.hull

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.VehiclePartsTuple.turret

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Turrets and Guns, Vehicles

### vehicle_systems.CompoundAppearance.VehicleShadowManager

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

### vehicle_systems.CompoundAppearance.VehicleShadowManager.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.VehicleShadowManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.VehicleShadowManager.changeCameraMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, Platform and System Integration

### vehicle_systems.CompoundAppearance.VehicleShadowManager.changePlayerTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStatic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.VehicleShadowManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.VehicleShadowManager.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.VehicleShadowManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.VehicleShadowManager.reattachCompoundModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, oldCompoundModel, newCompoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.VehicleShadowManager.registerCompoundModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.VehicleShadowManager.unregisterCompoundModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.VehicleShadowManager.updatePlayerTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.VehicleShadowManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance._ActivationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ACTIVATED", 
    "DEACTIVATED", 
    "MODEL_UPDATED", 
    "MODEL_UPDATING", 
    "NOT_ACTIVATED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance._ActivationState._member_type_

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
  "owner_class": "vehicle_systems.CompoundAppearance._ActivationState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance._CAMOUFLAGE_MIN_INTENSITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### vehicle_systems.CompoundAppearance._DIRT_ALPHA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.000512820557775

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance._GUN_RECOIL_NODE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

G

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, XML and Game Configuration

### vehicle_systems.CompoundAppearance._MIN_DEPTH_FOR_HEAVY_SPLASH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance._MOVE_THROUGH_WATER_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

/vehicles/tanks/water

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Maps and Environment, Platform and System Integration

### vehicle_systems.CompoundAppearance._PostmortemContext

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_PostmortemContext(collisionObstaclesCollector, tessellationCollisionSensor)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "collisionObstaclesCollector", 
    "tessellationCollisionSensor"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance._PostmortemContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance._PostmortemContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance._PostmortemContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _PostmortemContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance._PostmortemContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance._PostmortemContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _PostmortemContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance._PostmortemContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance._PostmortemContext.collisionObstaclesCollector

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance._PostmortemContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance._PostmortemContext.tessellationCollisionSensor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance._PostmortemContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance._ROOT_NODE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

V

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, XML and Game Configuration

### vehicle_systems.CompoundAppearance._logger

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

### vehicle_systems.CompoundAppearance.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.loadingPriority

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### vehicle_systems.CompoundAppearance.partial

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.range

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.range"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.range"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.CompoundAppearance.range"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.range"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.range"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.CompoundAppearance.range"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.removeComposition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.CompoundAppearance.tan

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

tan(x)

Return the tangent of x (measured in radians).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

## Relationships

- vehicle_systems.CompoundAppearance.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.TerrainCircleComponent.attach (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.TerrainCircleComponent.configure (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__removeMotor (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.TerrainCircleComponent.detach (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__getUpdateInterval (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__detachAreaVisualFromModel (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__setMotor (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__attachAreaVisualToModel (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__update (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.TerrainCircleComponent.isAttached (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.TerrainCircleComponent.isVisible (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.TerrainCircleComponent.destroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.TerrainCircleComponent.setVisible (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.TerrainCircleComponent._TerrainCircleComponent__create (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.Highlighter.status (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.Highlighter.activate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.Highlighter.suspendHighlight (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.Highlighter.highlight (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.Highlighter._Highlighter__doHighlightOperation (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.Highlighter._Highlighter__updateHighlightComponent (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.Highlighter.isOn (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.Highlighter.setVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.Highlighter.isSimpleEdge (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.Highlighter.removeHighlight (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.Highlighter.deactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.Highlighter.resumeHighlight (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.Highlighter.isDisabled (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.Highlighter._Highlighter__getVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.Highlighter.destroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.Highlighter.setVehicleOwnership (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.Highlighter - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.Highlighter._Highlighter__removeHighlightComponent (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.EffectSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.IntEnum - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.IntEnum._member_type_ (Runtime class dictionary)
- vehicle_systems.CompoundAppearance - **IMPORTS** -> vehicle_systems.camouflages (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance._PostmortemContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.CompoundAppearance._PostmortemContext - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance._PostmortemContext._make (Runtime class dictionary)
- vehicle_systems.CompoundAppearance._PostmortemContext - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance._PostmortemContext.tessellationCollisionSensor (Runtime property descriptor)
- vehicle_systems.CompoundAppearance._PostmortemContext - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance._PostmortemContext._replace (Runtime class dictionary)
- vehicle_systems.CompoundAppearance._PostmortemContext - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance._PostmortemContext._asdict (Runtime class dictionary)
- vehicle_systems.CompoundAppearance._PostmortemContext - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance._PostmortemContext.collisionObstaclesCollector (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.TankNodeNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.DamageFromShotDecoder.ShotPoint (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.DamageFromShotDecoder - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehiclePartsTuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.VehiclePartsTuple - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.VehiclePartsTuple._make (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehiclePartsTuple - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.VehiclePartsTuple.hull (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.VehiclePartsTuple - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.VehiclePartsTuple._replace (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehiclePartsTuple - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.VehiclePartsTuple.chassis (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.VehiclePartsTuple - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.VehiclePartsTuple._asdict (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehiclePartsTuple - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.VehiclePartsTuple.turret (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.VehiclePartsTuple - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.VehiclePartsTuple.gun (Runtime property descriptor)
- vehicle_systems.CompoundAppearance - **IMPORTS** -> Math (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance.CompoundHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.ReparentToRootOnHierarchyDestroy - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.ShakeReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.VehicleAppearanceComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.SiegeEffectsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.SiegeEffectsController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.SiegeEffectsController._SiegeEffectsController__shake (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.SiegeEffectsController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.SiegeEffectsController.destroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.SiegeEffectsController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.SiegeEffectsController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.SiegeEffectsController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.SiegeEffectsController.tick (Runtime class dictionary)
- vehicle_systems.CompoundAppearance - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance.AppearanceDeactivatedEvent - **INHERITS** -> CGF.IEvent (Runtime class __bases__)
- vehicle_systems.CompoundAppearance - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance.HullAimingController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.HullAimingController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.HullAimingController.deactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.HullAimingController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.HullAimingController.destroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.HullAimingController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.HullAimingController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.HullAimingController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.HullAimingController.setData (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.PartsGameObjects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.PartsGameObjects - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.PartsGameObjects.getExistingGameObject (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.PartsGameObjects - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.PartsGameObjects.getPartGameObject (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.PartsGameObjects - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.PartsGameObjects.destroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehicleShadowManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.VehicleShadowManager.changeCameraMode (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.VehicleShadowManager.activate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.VehicleShadowManager.updatePlayerTarget (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.VehicleShadowManager.deactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.VehicleShadowManager.changePlayerTarget (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.VehicleShadowManager.registerCompoundModel (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.VehicleShadowManager.reattachCompoundModel (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.VehicleShadowManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.VehicleShadowManager.unregisterCompoundModel (Runtime class dictionary)
- vehicle_systems.CompoundAppearance - **IMPORTS** -> math (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance - **IMPORTS** -> vehicle_systems.model_assembler (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance.TankSoundObjectsIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance._ActivationState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- vehicle_systems.CompoundAppearance._ActivationState - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance._ActivationState._member_type_ (Runtime class dictionary)
- vehicle_systems.CompoundAppearance - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.CompoundAppearance - **IMPORTS** -> Vehicular (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.TankPartIndexes - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_systems.CompoundAppearance - **IMPORTS** -> constants (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController.activate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__setCrashedTrack (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController.receiveShotImpulse (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController.getTrackStates (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__reset (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__loadModel (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController.hasDebris (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController.addCrashedTrack (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController.setVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__setupTrackAssembler (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController.delCrashedTrack (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__hasCrashedTracks (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController.isRightTrackBroken (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController.deactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__resetBrokenTracks (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController.isLeftTrackBroken (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController.getPairsCnt (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__getEmptyTrackStates (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__onModelLoaded (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController.destroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController.setVisible (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__setupTracksHiding (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__applyVisibilityMask (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CrashedTracksController - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CrashedTracksController._CrashedTracksController__isBrokenButDebris (Runtime class dictionary)
- vehicle_systems.CompoundAppearance - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance - **IMPORTS** -> items (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CustomEffectManager.variables (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager.enable (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager._CustomEffectManager__getScrollParams (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager.enableSelectors (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager.setWheelsData (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager.setVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager.disableSelectors (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager.update (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager.deactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager.getParameter (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager.onGearUp (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager.scheduleResetForEffect (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager._CustomEffectManager__createChassisCenterNodes (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager._CustomEffectManager__correctWaterNodes (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager.remapNode (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager.destroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager.activate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CustomEffectManager - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CustomEffectManager.disableDefaultSelectors (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.range - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.range.count (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.range - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.range.index (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.range - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.range.stop (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.range - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.range.start (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.range - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.range.step (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.range - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.range._newrange__getitem_slice (Runtime class dictionary)
- vehicle_systems.CompoundAppearance - **IMPORTS** -> vehicle_systems.components.engine_state (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance.SpecialKeyPointNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **INHERITS** -> cgf_client_common.prefab_loader.PrefabLoader (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.isReady (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.crashedTracksController (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._onEngineStart (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._onCameraChanged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.isObserver (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__onEngineStateGearUp (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.getVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.wheelsState (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.renderMode (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._destroyStickers (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._updateAttachments (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.isActualVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.createVehicleComposition (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._getWheelsFilters (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__updateModelStatus (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.onDestroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.suspension (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.isDestroyed (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._setFashions (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.isCrewActive (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.onDeactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.detailedEngineState (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.computeVehicleHeight (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.compoundModel (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.onUnderWaterSwitch (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.onActivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.destroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.gearbox (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.flyingInfoProvider (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__shouldUseTrackCrashWithDebris (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__updateEffectsLOD (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.leveredSuspension (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.collisionObstaclesCollector (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.setSwingingAnimator (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.isLeftSideFlying (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._initDirtComponent (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.activate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.gunRecoil (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.customEffectManager (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._setOutfit (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._addCrashedTrack (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.getWheelsSteeringMax (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.setupGunMatrixTargets (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.typeDescriptor (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.deactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._initDrivetrain (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.collisions (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.state (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.slotPrefabs (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.getTrackStates (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._getShotEffectSlotName (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.isComponentsCreated (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__animatorCallback (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._updateCurrTerrainMatKinds (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._prepareOutfit (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__shouldCreatePhysicalDestroyedTracks (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.boundEffects (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.vRespawnID (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.engineAudition (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.changeEngineMode (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.getCurrentModelsSet (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.detailedGunState (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.outfit (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.tracks (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.terrainEffectMaterialNames (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__postSetupFilter (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._stopSystems (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.trackScrollController (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.vehicleTraces (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._destroySystems (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.tessellationCollisionSensor (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.changeSiegeState (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._stopEffects (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.gunAnimators (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.actualize (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.onComponentsCreate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.waterSensor (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.burnoutLevel (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._initiateRecoil (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._periodicUpdate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.setUseEngStartControlIdle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._getTrackPairIndicesToDestroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.isUnderwater (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.setCompositionReady (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.multiGunRecoil (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.isTurretDetached (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.setVehicleInfo (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.wheelsAnimator (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.attachments (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.weaponEnergy (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._onRequestModelsRefresh (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._calcWeaponEnergy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.construct (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.playEffectWithStopCallback (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._initLodLinks (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._initEngineAudition (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.onSiegeStateChanged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.vStrCD (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.isConstructed (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.isAlive (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.recoil (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.hullAimingController (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._connectCollider (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._vehicleColliderInfo (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._getShotEffectCompositionItems (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.splineTracks (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.modelsSetParams (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.damageState (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.prerequisites (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._setupTracks (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.setIgnoreEngineStart (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.isCompositionReady (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.isFlying (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.fashion (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.waterHeight (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._delCrashedTrack (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.frictionAudition (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.id (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.setGunRecoil (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.filter (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.vehicleStickers (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._createStickers (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.onWaterSplash (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._CommonTankAppearance__assembleNonDamagedOnly (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.wheelsSteering (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._detachStickers (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.computeFullVehicleLength (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.turretDamaged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.resetSwingingAnimator (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.receiveShotImpulse (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.update (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.playEffect (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.isRightSideFlying (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.swingingAnimator (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.isIgnoreEngineStart (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.isInWater (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._setupModels (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._attachStickers (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._startSystems (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.transmissionSlip (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.fashions (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance._initWheelsLinks (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.maxTurretRotationSpeed (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CommonTankAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CommonTankAppearance.suspensionSound (Runtime property descriptor)
- vehicle_systems.CompoundAppearance - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **INHERITS** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CompoundAppearance.burnoutLevel (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__reparentEffects (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._initiateRecoil (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__applyVehicleOutfit (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._onEngineStart (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.changeVisibility (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__updateInsigniaSticker (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__createTerrainCircle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CompoundAppearance.isTerrainCircleVisible (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CompoundAppearance.wheelsState (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.setVehicleInfo (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.addTempGameObject (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__onModelsRefresh (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.isActualVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__linkCompound (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._getWheelsFilters (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.construct (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.removeCameraCollider (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._periodicUpdate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._mtvm_original_prepareOutfit (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.delCrashedTrack (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.deviceStateChanged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.onDeactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.removeTempGameObjectIfExists (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__updateTransmissionScroll (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__setTurbochargerSound (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__destroyEngineAudition (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.onUnderWaterSwitch (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.onActivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._onCameraChanged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__vehicleUpdated (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__processPostmortemComponents (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__activateOnModelUpdate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.addDamageSticker (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CompoundAppearance._vehicleColliderInfo (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.onChassisDestroySound (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__prepareSystemsForDamagedVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.stopSwinging (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.updateTurretVisibility (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.showTerrainCircle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.addSimulatedCrashedTrack (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.hideTerrainCircle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.onEngineDamageRisk (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.addCrashedTrack (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._initDirtComponent (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.onVehicleHealthChanged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.addCameraCollider (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__attachTerrainCircle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.getWheelsSteeringMax (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.setVehicle (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.setupGunMatrixTargets (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__onCrewKilled (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__arenaPeriodChanged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CompoundAppearance.highlighter (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.showStickers (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.deactivate (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.onDestroy (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.onWaterSplash (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.removeTempGameObject (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.CompoundAppearance.wheelsSteering (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__requestModelsRefresh (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.computeFullVehicleLength (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.showAmmoBayEffect (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.turretDamaged (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._prepareOutfit (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.receiveShotImpulse (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.changeDrawPassVisibility (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.updateTracksScroll (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.getBounds (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.removeDamageSticker (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__updateStickers (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.updateDirt (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.disableCustomEffects (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._attachStickers (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._startSystems (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.onFriction (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance._CompoundAppearance__updateClanSticker (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.CompoundAppearance.maxTurretRotationSpeed (Runtime class dictionary)
- vehicle_systems.CompoundAppearance - **IMPORTS** -> Compound (Runtime module namespace reference)
- vehicle_systems.CompoundAppearance.UpdateDirtContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.UpdateDirtContext - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.UpdateDirtContext.waterSensor (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.UpdateDirtContext - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.UpdateDirtContext.lodCalculator (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.UpdateDirtContext - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.UpdateDirtContext._make (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.UpdateDirtContext - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.UpdateDirtContext._replace (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.UpdateDirtContext - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.UpdateDirtContext._asdict (Runtime class dictionary)
- vehicle_systems.CompoundAppearance.UpdateDirtContext - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.UpdateDirtContext.appearanceComponent (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.UpdateDirtContext - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.UpdateDirtContext.gameTime (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.UpdateDirtContext - **DECLARES_PROPERTY** -> vehicle_systems.CompoundAppearance.UpdateDirtContext.dirtComponent (Runtime property descriptor)
- vehicle_systems.CompoundAppearance.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- vehicle_systems.CompoundAppearance.Event - **DECLARES_METHOD** -> vehicle_systems.CompoundAppearance.Event.clear (Runtime class dictionary)