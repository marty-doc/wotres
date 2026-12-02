# battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl
- **Objects:** 123
- **Updated:** 2026-12-02 10:57:34

## Objects

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/battle_royale_appearance_cache_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BattleRoyaleAppearanceCacheController", 
    "BigWorld", 
    "DefaultAppearanceCacheController", 
    "VehicleDescriptor", 
    "absolute_import", 
    "getWholeVehModels"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EQUIPMENT_VEHICLES", 
    "FORCED_CACHED_VEHICLES", 
    "_precacheExtraResources", 
    "arenaLoadCompleted"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController._precacheExtraResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_DefaultAppearanceCacheController__cacheVehicle", 
    "_addListeners", 
    "_appearanceCache", 
    "_cacheAllVehicles", 
    "_cachePlayerGroupVehicles", 
    "_onPlayerGroupsUpdated", 
    "_precache", 
    "_removeListeners", 
    "_setCacheAppearanceFunc", 
    "addVehicleInfo", 
    "arenaLoadCompleted", 
    "getAppearance", 
    "getControllerID", 
    "invalidateVehiclesInfo", 
    "reloadAppearance", 
    "startControl", 
    "stopControl", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IAppearanceCacheController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._DefaultAppearanceCacheController__cacheVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vId, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._cacheAllVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._cachePlayerGroupVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._onPlayerGroupsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._precache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._setCacheAppearanceFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.getAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.reloadAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 143, 
  "attribute_names": [
    "_VehicleDescriptor__activeGunShotIdx", 
    "_VehicleDescriptor__activeGunShotPosition", 
    "_VehicleDescriptor__activeTurretPos", 
    "_VehicleDescriptor__applyExternalData", 
    "_VehicleDescriptor__boundingRadius", 
    "_VehicleDescriptor__checkCompatibilityWithOptDevices", 
    "_VehicleDescriptor__computeWeight", 
    "_VehicleDescriptor__getChassisEffectNames", 
    "_VehicleDescriptor__getExtDataValue", 
    "_VehicleDescriptor__getIsHullAimingAvailable", 
    "_VehicleDescriptor__get_boundingRadius", 
    "_VehicleDescriptor__initFromCompactDescr", 
    "_VehicleDescriptor__installGun", 
    "_VehicleDescriptor__recoveryOriginalComponents", 
    "_VehicleDescriptor__selectBestHull", 
    "_VehicleDescriptor__selectTurretForGun", 
    "_VehicleDescriptor__setHullAndCall", 
    "_VehicleDescriptor__set_activeGunShotIndex", 
    "_VehicleDescriptor__set_activeGunShotPosition", 
    "_VehicleDescriptor__set_activeTurretPos", 
    "_VehicleDescriptor__updateAttributes", 
    "_customRoleSlotTypeId", 
    "_defaultMaxHealth", 
    "_maxHealth", 
    "_modifications", 
    "_optDevSlotsMap", 
    "_rebuildOptDevSlotsMap", 
    "_updateSupplySlots", 
    "activeGunShotIndex", 
    "activeGunShotPosition", 
    "activeTurretPosition", 
    "applyDescrModifyAttrs", 
    "applyModificationsAttrs", 
    "applyOptDevFactorsForAspect", 
    "applyOptionalDevicesMiscAttrs", 
    "battleModifiers", 
    "boundingRadius", 
    "camouflages", 
    "chassis", 
    "chassisCfg", 
    "clipReloadExtraName", 
    "computeBaseInvisibility", 
    "customRoleSlotTypeId", 
    "defaultMaxHealth", 
    "descrModifyAttrsApplied", 
    "engine", 
    "enhancements", 
    "extras", 
    "extrasDict", 
    "fuelTank", 
    "getComponentsByType", 
    "getCost", 
    "getDevices", 
    "getHitTesterManagers", 
    "getMaxRepairCost", 
    "getModificationsFilter", 
    "getOptDevSupplySlot", 
    "getPostProgressionDynAttrs", 
    "getPostProgressionModifications", 
    "getShot", 
    "getSlotPrefabs", 
    "gun", 
    "gunInstallations", 
    "gunReloadExtraName", 
    "hasAutoSiegeMode", 
    "hasBurnout", 
    "hasBurst", 
    "hasCharge", 
    "hasDualAccuracy", 
    "hasHydraulicChassis", 
    "hasRocketAcceleration", 
    "hasSiegeMode", 
    "hasSpeedometer", 
    "hasStagedJetBoosters", 
    "hasTag", 
    "hasTurboshaftEngine", 
    "hasWheeledDash", 
    "hull", 
    "installComponent", 
    "installCustomRoleSlot", 
    "installEnhancements", 
    "installModifications", 
    "installOptDevsSequence", 
    "installOptionalDevice", 
    "installTurret", 
    "isAutoShootGunVehicle", 
    "isDualgunVehicle", 
    "isHullAimingAvailable", 
    "isPitchHullAimingAvailable", 
    "isTrackWithinTrack", 
    "isTwinGunVehicle", 
    "isUnlimitedClipVehicle", 
    "isWheeledOnMoveRotation", 
    "isWheeledOnSpotRotation", 
    "isWheeledVehicle", 
    "isYawHullAimingAvailable", 
    "iterOptDevsWithSlots", 
    "keepPrereqs", 
    "level", 
    "makeCompactDescr", 
    "maxHealth", 
    "maxHullAimingPitch", 
    "mayInstallComponent", 
    "mayInstallOptDevsSequence", 
    "mayInstallOptionalDevice", 
    "mayInstallTurret", 
    "maySwapOptionalDevice", 
    "mechanicsParams", 
    "minHullAimingPitch", 
    "miscAttrs", 
    "modifications", 
    "name", 
    "objectSlots", 
    "observerPosOnChassis", 
    "observerPosOnTurret", 
    "onSiegeStateChanged", 
    "optionalDevices", 
    "physics", 
    "playerEmblems", 
    "playerInscriptions", 
    "prerequisites", 
    "radio", 
    "rebuildAttrs", 
    "removeOptionalDevice", 
    "role", 
    "rollingFriction", 
    "setCamouflage", 
    "setPlayerEmblem", 
    "setPlayerInscription", 
    "shootExtraName", 
    "shot", 
    "supplySlots", 
    "swapOptionalDevice", 
    "turret", 
    "turrets", 
    "type", 
    "visibilityCheckPoints", 
    "xphysics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__applyExternalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevicesLayouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Battle Logic, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__computeWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Visual Effects, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getExtDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Battle Logic, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__get_boundingRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__installGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Battle Logic

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__selectBestHull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turrets, chassis)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__selectTurretForGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__setHullAndCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hullDescr, callable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Client-Server Communication, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunShotPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__updateAttributes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, XML and Game Configuration, Battle Logic, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._rebuildOptDevSlotsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._updateSupplySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.activeGunShotIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.activeGunShotPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.activeTurretPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.applyDescrModifyAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.applyModificationsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.applyOptDevFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factors, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.applyOptionalDevicesMiscAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.boundingRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.chassisCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.clipReloadExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.computeBaseInvisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewFactor, camouflageId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Detection and Visibility, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.customRoleSlotTypeId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.defaultMaxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Damage and Destruction, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getComponentsByType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Battle Logic

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Battle Logic, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getHitTesterManagers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getMaxRepairCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getModificationsFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getOptDevSupplySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getPostProgressionDynAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getPostProgressionModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getSlotPrefabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.gunReloadExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasAutoSiegeMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasBurnout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasBurst

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasDualAccuracy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Battle Logic, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasHydraulicChassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasRocketAcceleration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasSiegeMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasStagedJetBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Battle Logic, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasTurboshaftEngine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasWheeledDash

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Battle Logic

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installCustomRoleSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installEnhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installModifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isAutoShootGunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isDualgunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Battle Logic, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isPitchHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Battle Logic, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isTwinGunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isUnlimitedClipVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isWheeledOnMoveRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isWheeledOnSpotRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isWheeledVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isYawHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Battle Logic, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.iterOptDevsWithSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.keepPrereqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.makeCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Damage and Destruction, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.maxHullAimingPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Battle Logic, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.mayInstallComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Battle Logic

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.mayInstallOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.mayInstallOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.mayInstallTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.maySwapOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.minHullAimingPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Battle Logic, Entities and Components

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.modifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.objectSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, siegeMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.prerequisites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.rebuildAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.removeOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.rollingFriction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.setCamouflage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, camouflageID, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.setPlayerEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, emblemID, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.setPlayerInscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, inscriptionID, startTime, durationDays, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.shootExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.swapOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.getWholeVehModels

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

## Relationships

- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IAppearanceCacheController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._removeListeners (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.updateVehiclesInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.stopControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._setCacheAppearanceFunc (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._addListeners (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.getControllerID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._onPlayerGroupsUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._precache (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._cachePlayerGroupVehicles (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.reloadAppearance (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.arenaLoadCompleted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.getAppearance (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.invalidateVehiclesInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._cacheAllVehicles (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.startControl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController._DefaultAppearanceCacheController__cacheVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.DefaultAppearanceCacheController.addVehicleInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installTurret (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.setCamouflage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.mayInstallTurret (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.iterOptDevsWithSlots (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.computeBaseInvisibility (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.mayInstallOptionalDevice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasSpeedometer (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.rollingFriction (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.defaultMaxHealth (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasBurst (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getShot (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasRocketAcceleration (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.gunReloadExtraName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.maxHealth (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getSlotPrefabs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.swapOptionalDevice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.setPlayerInscription (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasSiegeMode (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isYawHullAimingAvailable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.activeGunShotPosition (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.applyOptDevFactorsForAspect (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.mayInstallComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isWheeledOnMoveRotation (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.shootExtraName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__computeWeight (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getPostProgressionModifications (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasDualAccuracy (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.applyDescrModifyAttrs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.modifications (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.objectSlots (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__selectTurretForGun (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.activeTurretPosition (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getCost (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getHitTesterManagers (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getModificationsFilter (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__updateAttributes (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installModifications (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasHydraulicChassis (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__selectBestHull (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isDualgunVehicle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isAutoShootGunVehicle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__getExtDataValue (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isTwinGunVehicle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getPostProgressionDynAttrs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isUnlimitedClipVehicle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getOptDevSupplySlot (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getComponentsByType (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__installGun (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isWheeledVehicle (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.customRoleSlotTypeId (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isPitchHullAimingAvailable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.mayInstallOptDevsSequence (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.maxHullAimingPitch (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasBurnout (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installCustomRoleSlot (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isTrackWithinTrack (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getMaxRepairCost (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.boundingRadius (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._rebuildOptDevSlotsMap (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__setHullAndCall (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.role (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.activeGunShotIndex (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.setPlayerEmblem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__applyExternalData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasAutoSiegeMode (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isWheeledOnSpotRotation (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasTurboshaftEngine (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.isHullAimingAvailable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.maySwapOptionalDevice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.keepPrereqs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.installEnhancements (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.clipReloadExtraName (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasTag (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.prerequisites (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.chassisCfg (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.applyModificationsAttrs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._updateSupplySlots (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.getDevices (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.minHullAimingPitch (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasWheeledDash (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.makeCompactDescr (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor._VehicleDescriptor__get_boundingRadius (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasStagedJetBoosters (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.applyOptionalDevicesMiscAttrs (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.VehicleDescriptor.hasCharge (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController - **INHERITS** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController.arenaLoadCompleted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl.BattleRoyaleAppearanceCacheController._precacheExtraResources (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.battle_royale_appearance_cache_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)