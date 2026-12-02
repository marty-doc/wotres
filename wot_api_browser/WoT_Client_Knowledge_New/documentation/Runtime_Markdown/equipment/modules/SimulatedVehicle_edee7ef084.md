# SimulatedVehicle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/SimulatedVehicle
- **Objects:** 108
- **Updated:** 2026-12-02 10:57:05

## Objects

### SimulatedVehicle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/SimulatedVehicle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "C_INVALID_NETWORK_OBJECT_ID", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "DamageFromShotDecoder", 
    "Event", 
    "IAppearanceCache", 
    "Math", 
    "SPECIAL_VEHICLE_HEALTH", 
    "SimulatedVehicle", 
    "TankPartIndexes", 
    "VEHICLE_HIT_EFFECT", 
    "VEHICLE_SIEGE_STATE", 
    "VehicleAppearanceCacheInfo", 
    "VehicleBase", 
    "_SimulatedVehicleSpeedProvider", 
    "_UNSPOTTED_CONE_LENGTH_SCALE", 
    "_UNSPOTTED_CONE_WIDTH_SCALE", 
    "_logger", 
    "absolute_import", 
    "copy", 
    "createWheelFilters", 
    "dependency", 
    "isAutoShootGun", 
    "logging", 
    "partial", 
    "setDamageSticker", 
    "vehicle_getter", 
    "vehicles"
  ]
}

**Additional Topics:** Vehicles

### SimulatedVehicle.C_INVALID_NETWORK_OBJECT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Networking and Protocols, Vehicles

### SimulatedVehicle.DEFAULT_GUN_INSTALLATION_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.DamageFromShotDecoder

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

**Additional Topics:** Damage and Destruction, Vehicles

### SimulatedVehicle.DamageFromShotDecoder.ShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

ShotPoint(componentName, componentIdx, matrix, hitEffectCode, hitEffectGroup, isDynCollision, hitType, shellType, caliber, normal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Visual Effects, Entities and Components

### SimulatedVehicle.DamageFromShotDecoder.collideHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Vehicles

### SimulatedVehicle.DamageFromShotDecoder.convertComponentIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### SimulatedVehicle.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collisionRes, compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Vehicles

### SimulatedVehicle.DamageFromShotDecoder.encodeHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Vehicles

### SimulatedVehicle.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Networking and Protocols, Vehicles

### SimulatedVehicle.DamageFromShotDecoder.getPartIndexByNetworkID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, spaceID, networkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Networking and Protocols, Vehicles

### SimulatedVehicle.DamageFromShotDecoder.getPartName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (partIndex, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Vehicles

### SimulatedVehicle.DamageFromShotDecoder.hasDamaged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleHitEffectCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Vehicles

### SimulatedVehicle.DamageFromShotDecoder.parseDamageStickerHitPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### SimulatedVehicle.DamageFromShotDecoder.parseHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Vehicles

### SimulatedVehicle.DamageFromShotDecoder.parseHitPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoints, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Vehicles

### SimulatedVehicle.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### SimulatedVehicle.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.Event"
}

**Additional Topics:** Events and Handlers, Vehicles

### SimulatedVehicle.IAppearanceCache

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

**Additional Topics:** Vehicle Customization, Vehicles

### SimulatedVehicle.IAppearanceCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.IAppearanceCache"
}

**Additional Topics:** Vehicle Customization, Vehicles

### SimulatedVehicle.IAppearanceCache.getAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.IAppearanceCache"
}

**Additional Topics:** Vehicle Customization, Vehicles

### SimulatedVehicle.IAppearanceCache.loadResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.IAppearanceCache"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Vehicles

### SimulatedVehicle.IAppearanceCache.removeAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.IAppearanceCache"
}

**Additional Topics:** Vehicle Customization, Vehicles

### SimulatedVehicle.IAppearanceCache.stopLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.IAppearanceCache"
}

**Additional Topics:** Vehicle Customization, Vehicles

### SimulatedVehicle.IAppearanceCache.unloadResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.IAppearanceCache"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Vehicles

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AMMO_BAY_DESTROYED", 
    "AMMO_BAY_EXPLODED", 
    "DESTR_BY_FALL_RAMMING", 
    "FUEL_EXPLODED", 
    "IS_AMMO_BAY_DESTROYED", 
    "IS_AMMO_BAY_EXPLODED", 
    "IS_DESTR_BY_FALL_RAMMING", 
    "IS_FUEL_EXPLODED", 
    "IS_TURRET_DETACHED", 
    "TURRET_DETACHED"
  ], 
  "bases": []
}

**Additional Topics:** Damage and Destruction, Vehicles

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_DESTROYED

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SPECIAL_VEHICLE_HEALTH"
}

**Additional Topics:** Damage and Destruction, Vehicles

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_EXPLODED

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SPECIAL_VEHICLE_HEALTH"
}

**Additional Topics:** Damage and Destruction, Vehicles

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_DESTR_BY_FALL_RAMMING

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SPECIAL_VEHICLE_HEALTH"
}

**Additional Topics:** Damage and Destruction, Vehicles

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_FUEL_EXPLODED

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SPECIAL_VEHICLE_HEALTH"
}

**Additional Topics:** Damage and Destruction, Vehicles

### SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_TURRET_DETACHED

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SPECIAL_VEHICLE_HEALTH"
}

**Additional Topics:** Damage and Destruction, Turrets and Guns, Vehicles

### SimulatedVehicle.SimulatedVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_CONE_SIZE", 
    "_SimulatedVehicle__appearanceCache", 
    "_SimulatedVehicle__calcMaxHitEffectAndHasPiercedShot", 
    "_SimulatedVehicle__decodeAndAddSticker", 
    "_SimulatedVehicle__onActivateAppearance", 
    "_SimulatedVehicle__onAppearanceReady", 
    "_SimulatedVehicle__resetAppearance", 
    "_SimulatedVehicle__showDamageStickers", 
    "_SimulatedVehicle__startVisual", 
    "_SimulatedVehicle__stopExtras", 
    "_createAppearance", 
    "addModel", 
    "appearanceCacheID", 
    "delModel", 
    "getDynAttachments", 
    "getMatinfo", 
    "getMaxComponentIndex", 
    "getSimulatedSteeringDataLink", 
    "gunFireMatrix", 
    "gunOriginMatrix", 
    "gunPitch", 
    "health", 
    "isTurretDetached", 
    "isTurretMarkedForDetachment", 
    "maxHealth", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "showKillingSticker", 
    "stopVisual", 
    "turretYaw", 
    "updateBrokenTracks"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "SimulatedVehicle.VehicleBase"
  ]
}

**Additional Topics:** Vehicles

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__calcMaxHitEffectAndHasPiercedShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__decodeAndAddSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicle Customization, Vehicles

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicle Customization, Vehicles

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicle Customization, Vehicles

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__showDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stickers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.SimulatedVehicle._createAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID, forceReloading)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicle Customization, Vehicles

### SimulatedVehicle.SimulatedVehicle.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### SimulatedVehicle.SimulatedVehicle.appearanceCacheID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicle Customization, Vehicles

### SimulatedVehicle.SimulatedVehicle.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### SimulatedVehicle.SimulatedVehicle.getDynAttachments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.SimulatedVehicle.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.SimulatedVehicle.getMaxComponentIndex

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### SimulatedVehicle.SimulatedVehicle.getSimulatedSteeringDataLink

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.SimulatedVehicle.gunFireMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.SimulatedVehicle.gunOriginMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.SimulatedVehicle.gunPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.SimulatedVehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Damage and Destruction, Vehicles

### SimulatedVehicle.SimulatedVehicle.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Turrets and Guns, Vehicles

### SimulatedVehicle.SimulatedVehicle.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Turrets and Guns, Vehicles

### SimulatedVehicle.SimulatedVehicle.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Damage and Destruction, Vehicles

### SimulatedVehicle.SimulatedVehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.SimulatedVehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.SimulatedVehicle.showKillingSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellCompactDescr, isArmorPierced, hitPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### SimulatedVehicle.SimulatedVehicle.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.SimulatedVehicle.turretYaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Turrets and Guns, Vehicles

### SimulatedVehicle.SimulatedVehicle.updateBrokenTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, trackStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.SimulatedVehicle"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### SimulatedVehicle.TankPartIndexes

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

**Additional Topics:** Vehicles

### SimulatedVehicle.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.TankPartIndexes"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.VEHICLE_HIT_EFFECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ARMOR_NOT_PIERCED", 
    "ARMOR_PIERCED", 
    "ARMOR_PIERCED_DEVICE_DAMAGED", 
    "ARMOR_PIERCED_NO_DAMAGE", 
    "CRITICAL_HIT", 
    "FINAL_RICOCHET", 
    "INTERMEDIATE_RICOCHET", 
    "INVALID", 
    "MAX_CODE", 
    "PIERCED_DAMAGED_HITS", 
    "PIERCED_HITS", 
    "RICOCHETS", 
    "_GROUP_MAPPING", 
    "getEffectGroup"
  ], 
  "bases": []
}

**Additional Topics:** Visual Effects, Vehicles

### SimulatedVehicle.VEHICLE_HIT_EFFECT.getEffectGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitEffect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.VEHICLE_HIT_EFFECT"
}

**Additional Topics:** Visual Effects, Vehicles

### SimulatedVehicle.VEHICLE_SIEGE_STATE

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

**Additional Topics:** Vehicles

### SimulatedVehicle.VEHICLE_SIEGE_STATE.getMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### SimulatedVehicle.VEHICLE_SIEGE_STATE.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.VEHICLE_SIEGE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.VehicleAppearanceCacheInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleAppearanceCacheInfo(typeDescr, health, isCrewActive, isTurretDetached, outfitCD, forceDynAttachmentLoading, entityGameObject, respawnID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entityGameObject", 
    "forceDynAttachmentLoading", 
    "health", 
    "isCrewActive", 
    "isTurretDetached", 
    "outfitCD", 
    "respawnID", 
    "typeDescr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicles, BigWorld Engine, Crew and Skills, Vehicle Customization, Damage and Destruction

### SimulatedVehicle.VehicleAppearanceCacheInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization

### SimulatedVehicle.VehicleAppearanceCacheInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleAppearanceCacheInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization

### SimulatedVehicle.VehicleAppearanceCacheInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleAppearanceCacheInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization

### SimulatedVehicle.VehicleAppearanceCacheInfo.entityGameObject

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, BigWorld Engine, Vehicle Customization, Entities and Components

### SimulatedVehicle.VehicleAppearanceCacheInfo.forceDynAttachmentLoading

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization

### SimulatedVehicle.VehicleAppearanceCacheInfo.health

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization, Damage and Destruction

### SimulatedVehicle.VehicleAppearanceCacheInfo.isCrewActive

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Crew and Skills, Vehicle Customization

### SimulatedVehicle.VehicleAppearanceCacheInfo.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization, Turrets and Guns

### SimulatedVehicle.VehicleAppearanceCacheInfo.outfitCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization

### SimulatedVehicle.VehicleAppearanceCacheInfo.respawnID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization

### SimulatedVehicle.VehicleAppearanceCacheInfo.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleAppearanceCacheInfo"
}

**Additional Topics:** Vehicles, Vehicle Customization

### SimulatedVehicle.VehicleBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initAdditionalFilters", 
    "getOptionalDevices", 
    "getSpeed", 
    "isAlive", 
    "isCrewActive", 
    "isEnteringWorld", 
    "isOnFire", 
    "isWheeledTech", 
    "showCollisionEffect", 
    "speedInfo", 
    "wheelsScrollFilters", 
    "wheelsScrollSmoothed", 
    "wheelsSteeringFilters", 
    "wheelsSteeringSmoothed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### SimulatedVehicle.VehicleBase._initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.VehicleBase"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.VehicleBase.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.VehicleBase"
}

### SimulatedVehicle.VehicleBase.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.VehicleBase"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### SimulatedVehicle.VehicleBase.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.VehicleBase"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.VehicleBase.isCrewActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleBase"
}

**Additional Topics:** Crew and Skills, Vehicles

### SimulatedVehicle.VehicleBase.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleBase"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.VehicleBase.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.VehicleBase"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.VehicleBase.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleBase"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.VehicleBase.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle.VehicleBase"
}

**Additional Topics:** Visual Effects, Vehicles

### SimulatedVehicle.VehicleBase.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleBase"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### SimulatedVehicle.VehicleBase.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleBase"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.VehicleBase.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleBase"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.VehicleBase.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleBase"
}

**Additional Topics:** Vehicles

### SimulatedVehicle.VehicleBase.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle.VehicleBase"
}

**Additional Topics:** Vehicles

### SimulatedVehicle._SimulatedVehicleSpeedProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SimulatedVehicleSpeedProvider__value", 
    "reset", 
    "set", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### SimulatedVehicle._SimulatedVehicleSpeedProvider.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle._SimulatedVehicleSpeedProvider"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### SimulatedVehicle._SimulatedVehicleSpeedProvider.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimulatedVehicle._SimulatedVehicleSpeedProvider"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### SimulatedVehicle._SimulatedVehicleSpeedProvider.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SimulatedVehicle._SimulatedVehicleSpeedProvider"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### SimulatedVehicle._UNSPOTTED_CONE_LENGTH_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Detection and Visibility, Vehicles

### SimulatedVehicle._UNSPOTTED_CONE_WIDTH_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Detection and Visibility, Vehicles

### SimulatedVehicle._logger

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

**Additional Topics:** Logging and Diagnostics, Vehicles

### SimulatedVehicle.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### SimulatedVehicle.createWheelFilters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### SimulatedVehicle.isAutoShootGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### SimulatedVehicle.partial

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

**Additional Topics:** Vehicles

### SimulatedVehicle.setDamageSticker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sticker, effectsIndex, prefabEffIndex, isPierced)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

## Relationships

- SimulatedVehicle - **IMPORTS** -> gui.battle_control.vehicle_getter (Runtime module namespace reference)
- SimulatedVehicle - **IMPORTS** -> CGF (Runtime module namespace reference)
- SimulatedVehicle.SimulatedVehicle - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- SimulatedVehicle.SimulatedVehicle - **INHERITS** -> SimulatedVehicle.VehicleBase (Runtime class __bases__)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle.getDynAttachments (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_PROPERTY** -> SimulatedVehicle.SimulatedVehicle.isTurretDetached (Runtime property descriptor)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle.getMatinfo (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_PROPERTY** -> SimulatedVehicle.SimulatedVehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle.gunOriginMatrix (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle.onEnterWorld (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_PROPERTY** -> SimulatedVehicle.SimulatedVehicle.maxHealth (Runtime property descriptor)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle.getMaxComponentIndex (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__onActivateAppearance (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_PROPERTY** -> SimulatedVehicle.SimulatedVehicle.health (Runtime property descriptor)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle.delModel (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle.showKillingSticker (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle._createAppearance (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__stopExtras (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__showDamageStickers (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_PROPERTY** -> SimulatedVehicle.SimulatedVehicle.gunPitch (Runtime property descriptor)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__startVisual (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle.stopVisual (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_PROPERTY** -> SimulatedVehicle.SimulatedVehicle.appearanceCacheID (Runtime property descriptor)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__calcMaxHitEffectAndHasPiercedShot (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle.gunFireMatrix (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle.addModel (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle.updateBrokenTracks (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__decodeAndAddSticker (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle.getSimulatedSteeringDataLink (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle.onLeaveWorld (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_PROPERTY** -> SimulatedVehicle.SimulatedVehicle.turretYaw (Runtime property descriptor)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__resetAppearance (Runtime class dictionary)
- SimulatedVehicle.SimulatedVehicle - **DECLARES_METHOD** -> SimulatedVehicle.SimulatedVehicle._SimulatedVehicle__onAppearanceReady (Runtime class dictionary)
- SimulatedVehicle - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- SimulatedVehicle.IAppearanceCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SimulatedVehicle.IAppearanceCache - **DECLARES_METHOD** -> SimulatedVehicle.IAppearanceCache.unloadResources (Runtime class dictionary)
- SimulatedVehicle.IAppearanceCache - **DECLARES_METHOD** -> SimulatedVehicle.IAppearanceCache.loadResources (Runtime class dictionary)
- SimulatedVehicle.IAppearanceCache - **DECLARES_METHOD** -> SimulatedVehicle.IAppearanceCache.stopLoading (Runtime class dictionary)
- SimulatedVehicle.IAppearanceCache - **DECLARES_METHOD** -> SimulatedVehicle.IAppearanceCache.clear (Runtime class dictionary)
- SimulatedVehicle.IAppearanceCache - **DECLARES_METHOD** -> SimulatedVehicle.IAppearanceCache.removeAppearance (Runtime class dictionary)
- SimulatedVehicle.IAppearanceCache - **DECLARES_METHOD** -> SimulatedVehicle.IAppearanceCache.getAppearance (Runtime class dictionary)
- SimulatedVehicle.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> SimulatedVehicle.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- SimulatedVehicle.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> SimulatedVehicle.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- SimulatedVehicle.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> SimulatedVehicle.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- SimulatedVehicle.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SimulatedVehicle.TankPartIndexes - **DECLARES_METHOD** -> SimulatedVehicle.TankPartIndexes.getName (Runtime class dictionary)
- SimulatedVehicle - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- SimulatedVehicle.DamageFromShotDecoder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SimulatedVehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> SimulatedVehicle.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> SimulatedVehicle.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> SimulatedVehicle.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> SimulatedVehicle.DamageFromShotDecoder.ShotPoint (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> SimulatedVehicle.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> SimulatedVehicle.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> SimulatedVehicle.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> SimulatedVehicle.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> SimulatedVehicle.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> SimulatedVehicle.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> SimulatedVehicle.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- SimulatedVehicle.DamageFromShotDecoder - **DECLARES_METHOD** -> SimulatedVehicle.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- SimulatedVehicle - **IMPORTS** -> Math (Runtime module namespace reference)
- SimulatedVehicle - **IMPORTS** -> logging (Runtime module namespace reference)
- SimulatedVehicle.SPECIAL_VEHICLE_HEALTH - **DECLARES_METHOD** -> SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_DESTROYED (Runtime class dictionary)
- SimulatedVehicle.SPECIAL_VEHICLE_HEALTH - **DECLARES_METHOD** -> SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_TURRET_DETACHED (Runtime class dictionary)
- SimulatedVehicle.SPECIAL_VEHICLE_HEALTH - **DECLARES_METHOD** -> SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_DESTR_BY_FALL_RAMMING (Runtime class dictionary)
- SimulatedVehicle.SPECIAL_VEHICLE_HEALTH - **DECLARES_METHOD** -> SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_AMMO_BAY_EXPLODED (Runtime class dictionary)
- SimulatedVehicle.SPECIAL_VEHICLE_HEALTH - **DECLARES_METHOD** -> SimulatedVehicle.SPECIAL_VEHICLE_HEALTH.IS_FUEL_EXPLODED (Runtime class dictionary)
- SimulatedVehicle - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- SimulatedVehicle.VehicleBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SimulatedVehicle.VehicleBase - **DECLARES_METHOD** -> SimulatedVehicle.VehicleBase.isAlive (Runtime class dictionary)
- SimulatedVehicle.VehicleBase - **DECLARES_METHOD** -> SimulatedVehicle.VehicleBase.showCollisionEffect (Runtime class dictionary)
- SimulatedVehicle.VehicleBase - **DECLARES_PROPERTY** -> SimulatedVehicle.VehicleBase.wheelsSteeringSmoothed (Runtime property descriptor)
- SimulatedVehicle.VehicleBase - **DECLARES_PROPERTY** -> SimulatedVehicle.VehicleBase.isWheeledTech (Runtime property descriptor)
- SimulatedVehicle.VehicleBase - **DECLARES_PROPERTY** -> SimulatedVehicle.VehicleBase.wheelsScrollFilters (Runtime property descriptor)
- SimulatedVehicle.VehicleBase - **DECLARES_PROPERTY** -> SimulatedVehicle.VehicleBase.wheelsSteeringFilters (Runtime property descriptor)
- SimulatedVehicle.VehicleBase - **DECLARES_METHOD** -> SimulatedVehicle.VehicleBase.getSpeed (Runtime class dictionary)
- SimulatedVehicle.VehicleBase - **DECLARES_PROPERTY** -> SimulatedVehicle.VehicleBase.isCrewActive (Runtime property descriptor)
- SimulatedVehicle.VehicleBase - **DECLARES_METHOD** -> SimulatedVehicle.VehicleBase._initAdditionalFilters (Runtime class dictionary)
- SimulatedVehicle.VehicleBase - **DECLARES_PROPERTY** -> SimulatedVehicle.VehicleBase.isEnteringWorld (Runtime property descriptor)
- SimulatedVehicle.VehicleBase - **DECLARES_PROPERTY** -> SimulatedVehicle.VehicleBase.wheelsScrollSmoothed (Runtime property descriptor)
- SimulatedVehicle.VehicleBase - **DECLARES_METHOD** -> SimulatedVehicle.VehicleBase.getOptionalDevices (Runtime class dictionary)
- SimulatedVehicle.VehicleBase - **DECLARES_PROPERTY** -> SimulatedVehicle.VehicleBase.speedInfo (Runtime property descriptor)
- SimulatedVehicle.VehicleBase - **DECLARES_METHOD** -> SimulatedVehicle.VehicleBase.isOnFire (Runtime class dictionary)
- SimulatedVehicle.VehicleAppearanceCacheInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- SimulatedVehicle.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> SimulatedVehicle.VehicleAppearanceCacheInfo.outfitCD (Runtime property descriptor)
- SimulatedVehicle.VehicleAppearanceCacheInfo - **DECLARES_METHOD** -> SimulatedVehicle.VehicleAppearanceCacheInfo._make (Runtime class dictionary)
- SimulatedVehicle.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> SimulatedVehicle.VehicleAppearanceCacheInfo.typeDescr (Runtime property descriptor)
- SimulatedVehicle.VehicleAppearanceCacheInfo - **DECLARES_METHOD** -> SimulatedVehicle.VehicleAppearanceCacheInfo._replace (Runtime class dictionary)
- SimulatedVehicle.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> SimulatedVehicle.VehicleAppearanceCacheInfo.entityGameObject (Runtime property descriptor)
- SimulatedVehicle.VehicleAppearanceCacheInfo - **DECLARES_METHOD** -> SimulatedVehicle.VehicleAppearanceCacheInfo._asdict (Runtime class dictionary)
- SimulatedVehicle.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> SimulatedVehicle.VehicleAppearanceCacheInfo.forceDynAttachmentLoading (Runtime property descriptor)
- SimulatedVehicle.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> SimulatedVehicle.VehicleAppearanceCacheInfo.respawnID (Runtime property descriptor)
- SimulatedVehicle.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> SimulatedVehicle.VehicleAppearanceCacheInfo.health (Runtime property descriptor)
- SimulatedVehicle.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> SimulatedVehicle.VehicleAppearanceCacheInfo.isTurretDetached (Runtime property descriptor)
- SimulatedVehicle.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> SimulatedVehicle.VehicleAppearanceCacheInfo.isCrewActive (Runtime property descriptor)
- SimulatedVehicle - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- SimulatedVehicle.VEHICLE_HIT_EFFECT - **DECLARES_METHOD** -> SimulatedVehicle.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- SimulatedVehicle._SimulatedVehicleSpeedProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SimulatedVehicle._SimulatedVehicleSpeedProvider - **DECLARES_METHOD** -> SimulatedVehicle._SimulatedVehicleSpeedProvider.reset (Runtime class dictionary)
- SimulatedVehicle._SimulatedVehicleSpeedProvider - **DECLARES_METHOD** -> SimulatedVehicle._SimulatedVehicleSpeedProvider.set (Runtime class dictionary)
- SimulatedVehicle._SimulatedVehicleSpeedProvider - **DECLARES_PROPERTY** -> SimulatedVehicle._SimulatedVehicleSpeedProvider.value (Runtime property descriptor)
- SimulatedVehicle.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SimulatedVehicle.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- SimulatedVehicle.Event - **DECLARES_METHOD** -> SimulatedVehicle.Event.clear (Runtime class dictionary)