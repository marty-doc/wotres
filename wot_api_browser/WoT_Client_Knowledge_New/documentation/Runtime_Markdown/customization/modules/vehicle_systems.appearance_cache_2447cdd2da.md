# vehicle_systems.appearance_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/vehicle_systems.appearance_cache
- **Objects:** 115
- **Updated:** 2026-12-02 11:23:19

## Objects

### vehicle_systems.appearance_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/appearance_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "AppearanceCache", 
    "BigWorld", 
    "CompoundAppearance", 
    "Event", 
    "IAppearanceCache", 
    "SoftException", 
    "_AssemblerData", 
    "_LoadInfo", 
    "_logger", 
    "absolute_import", 
    "functools", 
    "loadingPriority", 
    "logging", 
    "namedtuple", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.AppearanceCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_AppearanceCache__appearanceCache", 
    "_AppearanceCache__arena", 
    "_AppearanceCache__assemblerCache", 
    "_AppearanceCache__construct", 
    "_AppearanceCache__load", 
    "_AppearanceCache__loadingAssemblerQueue", 
    "_AppearanceCache__makeUniqueKey", 
    "_AppearanceCache__onAppearanceLoaded", 
    "_AppearanceCache__onResourceLoaded", 
    "_AppearanceCache__validateAppearanceCache", 
    "_AppearanceCache__validateResourceCache", 
    "clear", 
    "getAppearance", 
    "loadResources", 
    "removeAppearance", 
    "stopLoading", 
    "unloadResources"
  ], 
  "bases": [
    "skeletons.vehicle_appearance_cache.IAppearanceCache"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, onFinishedCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__makeUniqueKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehID, strCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__onAppearanceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__onResourceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, Vehicles

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__validateAppearanceCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Security and Validation, Vehicles

### vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__validateResourceCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, Security and Validation

### vehicle_systems.appearance_cache.AppearanceCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.AppearanceCache.getAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.AppearanceCache.loadResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.AppearanceCache.removeAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.AppearanceCache.stopLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.AppearanceCache.unloadResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.AppearanceCache"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance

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

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__activateOnModelUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__applyVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__arenaPeriodChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *otherArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__attachTerrainCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__createTerrainCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__destroyEngineAudition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__linkCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__onCrewKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__onModelsRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modelState, resourceList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__prepareSystemsForDamagedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, isTurretDetached, postmrtCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__processPostmortemComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postmrtCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__reparentEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__requestModelsRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__setTurbochargerSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateClanSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Platform and System Integration, Timers and Scheduling

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateInsigniaSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Timers and Scheduling, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Timers and Scheduling, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateTransmissionScroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wheelsAnimator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__vehicleUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._attachStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Timers and Scheduling, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._getWheelsFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._initDirtComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.appearance_cache.CompoundAppearance._initiateRecoil

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunNodeName, gunFireNodeName, gunRecoil)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._mtvm_original_prepareOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfitCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._onEngineStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._periodicUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Timers and Scheduling, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._prepareOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfitCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._startSystems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance._vehicleColliderInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.addCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.appearance_cache.CompoundAppearance.addDamageSticker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Timers and Scheduling

### vehicle_systems.appearance_cache.CompoundAppearance.addSimulatedCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.appearance_cache.CompoundAppearance.addTempGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.burnoutLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.changeDrawPassVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visibilityMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.changeVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modelVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.computeFullVehicleLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayer, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.delCrashedTrack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.appearance_cache.CompoundAppearance.deviceStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.disableCustomEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.getWheelsSteeringMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.hideTerrainCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.highlighter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.isActualVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.isTerrainCircleVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.maxTurretRotationSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Turrets and Guns, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.onActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.onChassisDestroySound

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### vehicle_systems.appearance_cache.CompoundAppearance.onDeactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.onEngineDamageRisk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, risk)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.onFriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherID, frictionPoint, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.appearance_cache.CompoundAppearance.onUnderWaterSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isUnderWater)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.onVehicleHealthChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.onWaterSplash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waterHitPoint, isHeavySplash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.receiveShotImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction, impulse)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.removeDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Timers and Scheduling

### vehicle_systems.appearance_cache.CompoundAppearance.removeTempGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.removeTempGameObjectIfExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.appearance_cache.CompoundAppearance.setupGunMatrixTargets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.showStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Timers and Scheduling, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.showTerrainCircle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.stopSwinging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.turretDamaged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Turrets and Guns

### vehicle_systems.appearance_cache.CompoundAppearance.updateDirt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.updateTracksScroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftScroll, rightScroll)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.appearance_cache.CompoundAppearance.updateTurretVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Platform and System Integration, Turrets and Guns

### vehicle_systems.appearance_cache.CompoundAppearance.wheelsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.CompoundAppearance.wheelsSteering

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache.CompoundAppearance"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.IAppearanceCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "getAppearance", 
    "loadResources", 
    "removeAppearance", 
    "stopLoading", 
    "unloadResources"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.IAppearanceCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.IAppearanceCache.getAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.IAppearanceCache.loadResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.IAppearanceCache.removeAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.IAppearanceCache.stopLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.IAppearanceCache.unloadResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache.IAppearanceCache"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache._AssemblerData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_AssemblerData(appearance, typeDescr, prereqsNames)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearance", 
    "prereqsNames", 
    "typeDescr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache._AssemblerData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache._AssemblerData"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache._AssemblerData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _AssemblerData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache._AssemblerData"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache._AssemblerData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _AssemblerData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache._AssemblerData"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache._AssemblerData.appearance

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache._AssemblerData"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache._AssemblerData.prereqsNames

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache._AssemblerData"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache._AssemblerData.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.appearance_cache._AssemblerData"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache._LoadInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "appearance", 
    "destroy", 
    "onConstructed", 
    "taskId", 
    "typeDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache._LoadInfo.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.appearance_cache._LoadInfo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache._logger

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

### vehicle_systems.appearance_cache.loadingPriority

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.appearance_cache.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

## Relationships

- vehicle_systems.appearance_cache - **IMPORTS** -> functools (Runtime module namespace reference)
- vehicle_systems.appearance_cache - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicle_systems.appearance_cache._AssemblerData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.appearance_cache._AssemblerData - **DECLARES_METHOD** -> vehicle_systems.appearance_cache._AssemblerData._replace (Runtime class dictionary)
- vehicle_systems.appearance_cache._AssemblerData - **DECLARES_METHOD** -> vehicle_systems.appearance_cache._AssemblerData._make (Runtime class dictionary)
- vehicle_systems.appearance_cache._AssemblerData - **DECLARES_PROPERTY** -> vehicle_systems.appearance_cache._AssemblerData.appearance (Runtime property descriptor)
- vehicle_systems.appearance_cache._AssemblerData - **DECLARES_PROPERTY** -> vehicle_systems.appearance_cache._AssemblerData.typeDescr (Runtime property descriptor)
- vehicle_systems.appearance_cache._AssemblerData - **DECLARES_PROPERTY** -> vehicle_systems.appearance_cache._AssemblerData.prereqsNames (Runtime property descriptor)
- vehicle_systems.appearance_cache._AssemblerData - **DECLARES_METHOD** -> vehicle_systems.appearance_cache._AssemblerData._asdict (Runtime class dictionary)
- vehicle_systems.appearance_cache - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.appearance_cache.IAppearanceCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.appearance_cache.IAppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.IAppearanceCache.unloadResources (Runtime class dictionary)
- vehicle_systems.appearance_cache.IAppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.IAppearanceCache.loadResources (Runtime class dictionary)
- vehicle_systems.appearance_cache.IAppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.IAppearanceCache.stopLoading (Runtime class dictionary)
- vehicle_systems.appearance_cache.IAppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.IAppearanceCache.clear (Runtime class dictionary)
- vehicle_systems.appearance_cache.IAppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.IAppearanceCache.removeAppearance (Runtime class dictionary)
- vehicle_systems.appearance_cache.IAppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.IAppearanceCache.getAppearance (Runtime class dictionary)
- vehicle_systems.appearance_cache.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- vehicle_systems.appearance_cache._LoadInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.appearance_cache._LoadInfo - **DECLARES_METHOD** -> vehicle_systems.appearance_cache._LoadInfo.destroy (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache - **INHERITS** -> skeletons.vehicle_appearance_cache.IAppearanceCache (Runtime class __bases__)
- vehicle_systems.appearance_cache.AppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__load (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.AppearanceCache.unloadResources (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__validateAppearanceCache (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.AppearanceCache.stopLoading (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__makeUniqueKey (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__construct (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.AppearanceCache.clear (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.AppearanceCache.removeAppearance (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.AppearanceCache.getAppearance (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__onAppearanceLoaded (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__onResourceLoaded (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.AppearanceCache._AppearanceCache__validateResourceCache (Runtime class dictionary)
- vehicle_systems.appearance_cache.AppearanceCache - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.AppearanceCache.loadResources (Runtime class dictionary)
- vehicle_systems.appearance_cache - **IMPORTS** -> Event (Runtime module namespace reference)
- vehicle_systems.appearance_cache - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- vehicle_systems.appearance_cache.CompoundAppearance - **INHERITS** -> vehicle_appearance.common_tank_appearance.CommonTankAppearance (Runtime class __bases__)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_PROPERTY** -> vehicle_systems.appearance_cache.CompoundAppearance.burnoutLevel (Runtime property descriptor)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__reparentEffects (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._initiateRecoil (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__applyVehicleOutfit (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._onEngineStart (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.changeVisibility (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateInsigniaSticker (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__createTerrainCircle (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_PROPERTY** -> vehicle_systems.appearance_cache.CompoundAppearance.isTerrainCircleVisible (Runtime property descriptor)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_PROPERTY** -> vehicle_systems.appearance_cache.CompoundAppearance.wheelsState (Runtime property descriptor)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.setVehicleInfo (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.addTempGameObject (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__onModelsRefresh (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.isActualVehicle (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__linkCompound (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._getWheelsFilters (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.construct (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.removeCameraCollider (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._periodicUpdate (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._mtvm_original_prepareOutfit (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.delCrashedTrack (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.deviceStateChanged (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.onDeactivate (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.removeTempGameObjectIfExists (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateTransmissionScroll (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__setTurbochargerSound (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__destroyEngineAudition (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.onUnderWaterSwitch (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.onActivate (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._onCameraChanged (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__vehicleUpdated (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__processPostmortemComponents (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__activateOnModelUpdate (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.addDamageSticker (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_PROPERTY** -> vehicle_systems.appearance_cache.CompoundAppearance._vehicleColliderInfo (Runtime property descriptor)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.onChassisDestroySound (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__prepareSystemsForDamagedVehicle (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.stopSwinging (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.updateTurretVisibility (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.showTerrainCircle (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.addSimulatedCrashedTrack (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.hideTerrainCircle (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.onEngineDamageRisk (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.addCrashedTrack (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._initDirtComponent (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.onVehicleHealthChanged (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.addCameraCollider (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__attachTerrainCircle (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.getWheelsSteeringMax (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.setVehicle (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.setupGunMatrixTargets (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__onCrewKilled (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__arenaPeriodChanged (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_PROPERTY** -> vehicle_systems.appearance_cache.CompoundAppearance.highlighter (Runtime property descriptor)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.showStickers (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.deactivate (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.onDestroy (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.onWaterSplash (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.removeTempGameObject (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_PROPERTY** -> vehicle_systems.appearance_cache.CompoundAppearance.wheelsSteering (Runtime property descriptor)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__requestModelsRefresh (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.computeFullVehicleLength (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.showAmmoBayEffect (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.turretDamaged (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._prepareOutfit (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.receiveShotImpulse (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.changeDrawPassVisibility (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.updateTracksScroll (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.getBounds (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.removeDamageSticker (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateStickers (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.updateDirt (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.disableCustomEffects (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._attachStickers (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._startSystems (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.onFriction (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance._CompoundAppearance__updateClanSticker (Runtime class dictionary)
- vehicle_systems.appearance_cache.CompoundAppearance - **DECLARES_METHOD** -> vehicle_systems.appearance_cache.CompoundAppearance.maxTurretRotationSpeed (Runtime class dictionary)