# OwnVehicleBase

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/OwnVehicleBase
- **Objects:** 80
- **Updated:** 2026-12-02 10:57:01

## Objects

### OwnVehicleBase

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/OwnVehicleBase.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "Cooldowns", 
    "DAMAGE_INFO_CODES", 
    "DAMAGE_INFO_INDICES", 
    "IS_DEVELOPMENT", 
    "ITEM_TYPES", 
    "OwnVehicleBase", 
    "RespawnState", 
    "VEHICLE_SETTING", 
    "_DO_LOG", 
    "absolute_import", 
    "namedtuple", 
    "noexcept", 
    "noneAccepted", 
    "partial", 
    "vehicles"
  ]
}

**Additional Topics:** Vehicles

### OwnVehicleBase.Cooldowns

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Cooldows(id, leftTime, baseTime)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "baseTime", 
    "id", 
    "leftTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicles

### OwnVehicleBase.Cooldowns._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.Cooldowns"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.Cooldowns._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Cooldows object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.Cooldowns"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.Cooldowns._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Cooldows object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.Cooldowns"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.Cooldowns.baseTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicleBase.Cooldowns"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.Cooldowns.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicleBase.Cooldowns"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.Cooldowns.leftTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicleBase.Cooldowns"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "_OwnVehicleBase__attachToVehicle", 
    "_OwnVehicleBase__getDestroyTimes", 
    "_OwnVehicleBase__getItemsByType", 
    "_OwnVehicleBase__getTimeLeft", 
    "_OwnVehicleBase__getTimeLeftBaseTime", 
    "_OwnVehicleBase__getVehicleSetting", 
    "_OwnVehicleBase__inRespawn", 
    "_OwnVehicleBase__onDestroy", 
    "_OwnVehicleBase__set", 
    "_OwnVehicleBase__setNested", 
    "_OwnVehicleBase__setSlice", 
    "_avatar", 
    "_doLog", 
    "_entities", 
    "_serverTime", 
    "beforeRespawn", 
    "beforeSetupUpdate", 
    "currentShell", 
    "equipment", 
    "getReloadTime", 
    "getSiegeStateTimeLeft", 
    "initialUpdate", 
    "isInitialUpdated", 
    "nextShell", 
    "onBattleEvents", 
    "onDestroy", 
    "onLeaveWorld", 
    "onObservedByEnemy", 
    "onSectorShooting", 
    "onSightPointerEnemySpotted", 
    "onSightPointerInSectorChanged", 
    "onSightPointerVehicleDetected", 
    "redrawVehicleOnRespawn", 
    "resetGunReloadTime", 
    "setNested_vehicleAmmoList", 
    "shells", 
    "showOwnVehicleHitDirection", 
    "stopSetupSelection", 
    "update_battleEventsSummary", 
    "update_burnoutUnavailable", 
    "update_burnoutWarning", 
    "update_destroyedDevicesIsRepairing", 
    "update_drownLevel", 
    "update_dualGunState", 
    "update_dualGunStatus", 
    "update_fixAngles", 
    "update_isOtherVehicleDamagedDevicesVisible", 
    "update_overturnLevel", 
    "update_remoteCamera", 
    "update_siegeStateStatus", 
    "update_smokeInfo", 
    "update_syncVehicleAttrs", 
    "update_targetVehicleID", 
    "update_targetingInfo", 
    "update_vehicleAmmoList", 
    "update_vehicleClipReloadTime", 
    "update_vehicleDamageInfoList", 
    "update_vehicleGunReloadTime", 
    "update_vehicleHealthInfo", 
    "update_vehicleOptionalDeviceStatusList", 
    "update_vehicleSettings", 
    "update_welcomeToSector"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__attachToVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getDestroyTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getItemsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getTimeLeftBaseTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__inRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__set

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__setNested

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__setSlice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase._avatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Entities and Components, Vehicles

### OwnVehicleBase.OwnVehicleBase._doLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase._entities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase._serverTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Client-Server Communication, Vehicles

### OwnVehicleBase.OwnVehicleBase.beforeRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.beforeSetupUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.currentShell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### OwnVehicleBase.OwnVehicleBase.equipment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.getReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.getSiegeStateTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.initialUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.isInitialUpdated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.nextShell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### OwnVehicleBase.OwnVehicleBase.onBattleEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleEvents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Battle Logic, Events and Handlers, Vehicles

### OwnVehicleBase.OwnVehicleBase.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### OwnVehicleBase.OwnVehicleBase.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.onObservedByEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, detectionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.onSectorShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.onSightPointerEnemySpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Detection and Visibility, Vehicles

### OwnVehicleBase.OwnVehicleBase.onSightPointerInSectorChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isScanning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.onSightPointerVehicleDetected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Detection and Visibility, Vehicles

### OwnVehicleBase.OwnVehicleBase.redrawVehicleOnRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newVehCompactDescr, newVehOutfitCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.resetGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Turrets and Guns, Vehicles

### OwnVehicleBase.OwnVehicleBase.setNested_vehicleAmmoList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### OwnVehicleBase.OwnVehicleBase.showOwnVehicleHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### OwnVehicleBase.OwnVehicleBase.stopSetupSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.update_battleEventsSummary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Battle Logic, Events and Handlers, Vehicles

### OwnVehicleBase.OwnVehicleBase.update_burnoutUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.update_burnoutWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### OwnVehicleBase.OwnVehicleBase.update_destroyedDevicesIsRepairing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### OwnVehicleBase.OwnVehicleBase.update_drownLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.update_dualGunState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.update_dualGunStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.update_fixAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.update_isOtherVehicleDamagedDevicesVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### OwnVehicleBase.OwnVehicleBase.update_overturnLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.update_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Camera and View, Client-Server Communication, Vehicles

### OwnVehicleBase.OwnVehicleBase.update_siegeStateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.update_smokeInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Visual Effects, Vehicles

### OwnVehicleBase.OwnVehicleBase.update_syncVehicleAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Client-Server Communication, Vehicles

### OwnVehicleBase.OwnVehicleBase.update_targetVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.update_targetingInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.update_vehicleAmmoList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.update_vehicleClipReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.OwnVehicleBase.update_vehicleDamageInfoList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### OwnVehicleBase.OwnVehicleBase.update_vehicleGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Turrets and Guns, Vehicles

### OwnVehicleBase.OwnVehicleBase.update_vehicleHealthInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### OwnVehicleBase.OwnVehicleBase.update_vehicleOptionalDeviceStatusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

### OwnVehicleBase.OwnVehicleBase.update_vehicleSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### OwnVehicleBase.OwnVehicleBase.update_welcomeToSector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicleBase.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.RespawnState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "RESPAWNING", 
    "VEHICLE_ALIVE", 
    "VEHICLE_DEAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### OwnVehicleBase.VEHICLE_SETTING

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVATE_EQUIPMENT", 
    "AUTOROTATION_ENABLED", 
    "CURRENT_SHELLS", 
    "NEXT_SHELLS", 
    "RELOAD_PARTIAL_CLIP", 
    "RESET_FULL_CLIP", 
    "SIEGE_MODE_ENABLED"
  ], 
  "bases": []
}

**Additional Topics:** Vehicles

### OwnVehicleBase._DO_LOG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles

### OwnVehicleBase.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### OwnVehicleBase.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### OwnVehicleBase.noneAccepted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### OwnVehicleBase.partial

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

## Relationships

- OwnVehicleBase.Cooldowns - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- OwnVehicleBase.Cooldowns - **DECLARES_PROPERTY** -> OwnVehicleBase.Cooldowns.baseTime (Runtime property descriptor)
- OwnVehicleBase.Cooldowns - **DECLARES_METHOD** -> OwnVehicleBase.Cooldowns._make (Runtime class dictionary)
- OwnVehicleBase.Cooldowns - **DECLARES_PROPERTY** -> OwnVehicleBase.Cooldowns.id (Runtime property descriptor)
- OwnVehicleBase.Cooldowns - **DECLARES_PROPERTY** -> OwnVehicleBase.Cooldowns.leftTime (Runtime property descriptor)
- OwnVehicleBase.Cooldowns - **DECLARES_METHOD** -> OwnVehicleBase.Cooldowns._replace (Runtime class dictionary)
- OwnVehicleBase.Cooldowns - **DECLARES_METHOD** -> OwnVehicleBase.Cooldowns._asdict (Runtime class dictionary)
- OwnVehicleBase - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- OwnVehicleBase.RespawnState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- OwnVehicleBase - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- OwnVehicleBase.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- OwnVehicleBase.OwnVehicleBase - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_destroyedDevicesIsRepairing (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_siegeStateStatus (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_isOtherVehicleDamagedDevicesVisible (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.onSectorShooting (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_fixAngles (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_dualGunState (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.onSightPointerInSectorChanged (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_targetingInfo (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_dualGunStatus (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase._serverTime (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_drownLevel (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_remoteCamera (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_PROPERTY** -> OwnVehicleBase.OwnVehicleBase.shells (Runtime property descriptor)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase._doLog (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getTimeLeftBaseTime (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_syncVehicleAttrs (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.initialUpdate (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getDestroyTimes (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_battleEventsSummary (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.onSightPointerEnemySpotted (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_targetVehicleID (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase._avatar (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_PROPERTY** -> OwnVehicleBase.OwnVehicleBase.nextShell (Runtime property descriptor)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.stopSetupSelection (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__inRespawn (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getItemsByType (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__set (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__attachToVehicle (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_PROPERTY** -> OwnVehicleBase.OwnVehicleBase.isInitialUpdated (Runtime property descriptor)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.showOwnVehicleHitDirection (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_vehicleOptionalDeviceStatusList (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_vehicleSettings (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__onDestroy (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.getReloadTime (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_burnoutWarning (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.onSightPointerVehicleDetected (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_vehicleHealthInfo (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.onObservedByEnemy (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getTimeLeft (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.beforeRespawn (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_burnoutUnavailable (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.getSiegeStateTimeLeft (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_vehicleAmmoList (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_PROPERTY** -> OwnVehicleBase.OwnVehicleBase.equipment (Runtime property descriptor)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.onDestroy (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.resetGunReloadTime (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_overturnLevel (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__setNested (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.redrawVehicleOnRespawn (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_vehicleDamageInfoList (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_vehicleGunReloadTime (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__getVehicleSetting (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase._OwnVehicleBase__setSlice (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_PROPERTY** -> OwnVehicleBase.OwnVehicleBase.currentShell (Runtime property descriptor)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.onBattleEvents (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_welcomeToSector (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.setNested_vehicleAmmoList (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_smokeInfo (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase._entities (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.beforeSetupUpdate (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.update_vehicleClipReloadTime (Runtime class dictionary)
- OwnVehicleBase.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicleBase.OwnVehicleBase.onLeaveWorld (Runtime class dictionary)
- OwnVehicleBase - **IMPORTS** -> BigWorld (Runtime module namespace reference)