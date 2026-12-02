# OwnVehicle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/OwnVehicle
- **Objects:** 71
- **Updated:** 2026-12-02 10:57:01

## Objects

### OwnVehicle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/OwnVehicle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "OwnVehicle", 
    "OwnVehicleBase", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_avatar", 
    "_doLog", 
    "_entities", 
    "_serverTime", 
    "initialUpdate"
  ], 
  "bases": [
    "OwnVehicleBase.OwnVehicleBase"
  ]
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicle._avatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### OwnVehicle.OwnVehicle._doLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicle"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicle._entities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicle"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicle._serverTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicle"
}

**Additional Topics:** Client-Server Communication, Vehicles

### OwnVehicle.OwnVehicle.initialUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicle"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase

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

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__attachToVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__getDestroyTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, times)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__getItemsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__getTimeLeftBaseTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__getVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__inRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__set

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__setNested

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase._OwnVehicleBase__setSlice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase._avatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Entities and Components, Vehicles

### OwnVehicle.OwnVehicleBase._doLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase._entities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase._serverTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Client-Server Communication, Vehicles

### OwnVehicle.OwnVehicleBase.beforeRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.beforeSetupUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.currentShell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### OwnVehicle.OwnVehicleBase.equipment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.getReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.getSiegeStateTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.initialUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.isInitialUpdated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.nextShell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### OwnVehicle.OwnVehicleBase.onBattleEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleEvents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Battle Logic, Events and Handlers, Vehicles

### OwnVehicle.OwnVehicleBase.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### OwnVehicle.OwnVehicleBase.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.onObservedByEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, detectionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.onSectorShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.onSightPointerEnemySpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Detection and Visibility, Vehicles

### OwnVehicle.OwnVehicleBase.onSightPointerInSectorChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isScanning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.onSightPointerVehicleDetected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Detection and Visibility, Vehicles

### OwnVehicle.OwnVehicleBase.redrawVehicleOnRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newVehCompactDescr, newVehOutfitCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.resetGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Turrets and Guns, Vehicles

### OwnVehicle.OwnVehicleBase.setNested_vehicleAmmoList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### OwnVehicle.OwnVehicleBase.showOwnVehicleHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### OwnVehicle.OwnVehicleBase.stopSetupSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.update_battleEventsSummary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Battle Logic, Events and Handlers, Vehicles

### OwnVehicle.OwnVehicleBase.update_burnoutUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.update_burnoutWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### OwnVehicle.OwnVehicleBase.update_destroyedDevicesIsRepairing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### OwnVehicle.OwnVehicleBase.update_drownLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.update_dualGunState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.update_dualGunStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.update_fixAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.update_isOtherVehicleDamagedDevicesVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### OwnVehicle.OwnVehicleBase.update_overturnLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.update_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Camera and View, Client-Server Communication, Vehicles

### OwnVehicle.OwnVehicleBase.update_siegeStateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.update_smokeInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Visual Effects, Vehicles

### OwnVehicle.OwnVehicleBase.update_syncVehicleAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Client-Server Communication, Vehicles

### OwnVehicle.OwnVehicleBase.update_targetVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.update_targetingInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.update_vehicleAmmoList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.update_vehicleClipReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle.OwnVehicleBase.update_vehicleDamageInfoList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### OwnVehicle.OwnVehicleBase.update_vehicleGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Turrets and Guns, Vehicles

### OwnVehicle.OwnVehicleBase.update_vehicleHealthInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### OwnVehicle.OwnVehicleBase.update_vehicleOptionalDeviceStatusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

### OwnVehicle.OwnVehicleBase.update_vehicleSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### OwnVehicle.OwnVehicleBase.update_welcomeToSector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OwnVehicle.OwnVehicleBase"
}

**Additional Topics:** Vehicles

### OwnVehicle._logger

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

## Relationships

- OwnVehicle - **IMPORTS** -> logging (Runtime module namespace reference)
- OwnVehicle - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- OwnVehicle.OwnVehicleBase - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_destroyedDevicesIsRepairing (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_siegeStateStatus (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_isOtherVehicleDamagedDevicesVisible (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.onSectorShooting (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_fixAngles (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_dualGunState (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.onSightPointerInSectorChanged (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_targetingInfo (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_dualGunStatus (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase._serverTime (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_drownLevel (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_remoteCamera (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_PROPERTY** -> OwnVehicle.OwnVehicleBase.shells (Runtime property descriptor)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase._doLog (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase._OwnVehicleBase__getTimeLeftBaseTime (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_syncVehicleAttrs (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.initialUpdate (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase._OwnVehicleBase__getDestroyTimes (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_battleEventsSummary (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.onSightPointerEnemySpotted (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_targetVehicleID (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase._avatar (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_PROPERTY** -> OwnVehicle.OwnVehicleBase.nextShell (Runtime property descriptor)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.stopSetupSelection (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase._OwnVehicleBase__inRespawn (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase._OwnVehicleBase__getItemsByType (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase._OwnVehicleBase__set (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase._OwnVehicleBase__attachToVehicle (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_PROPERTY** -> OwnVehicle.OwnVehicleBase.isInitialUpdated (Runtime property descriptor)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.showOwnVehicleHitDirection (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_vehicleOptionalDeviceStatusList (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_vehicleSettings (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase._OwnVehicleBase__onDestroy (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.getReloadTime (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_burnoutWarning (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.onSightPointerVehicleDetected (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_vehicleHealthInfo (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.onObservedByEnemy (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase._OwnVehicleBase__getTimeLeft (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.beforeRespawn (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_burnoutUnavailable (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.getSiegeStateTimeLeft (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_vehicleAmmoList (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_PROPERTY** -> OwnVehicle.OwnVehicleBase.equipment (Runtime property descriptor)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.onDestroy (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.resetGunReloadTime (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_overturnLevel (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase._OwnVehicleBase__setNested (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.redrawVehicleOnRespawn (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_vehicleDamageInfoList (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_vehicleGunReloadTime (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase._OwnVehicleBase__getVehicleSetting (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase._OwnVehicleBase__setSlice (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_PROPERTY** -> OwnVehicle.OwnVehicleBase.currentShell (Runtime property descriptor)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.onBattleEvents (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_welcomeToSector (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.setNested_vehicleAmmoList (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_smokeInfo (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase._entities (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.beforeSetupUpdate (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.update_vehicleClipReloadTime (Runtime class dictionary)
- OwnVehicle.OwnVehicleBase - **DECLARES_METHOD** -> OwnVehicle.OwnVehicleBase.onLeaveWorld (Runtime class dictionary)
- OwnVehicle - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- OwnVehicle - **IMPORTS** -> typing (Runtime module namespace reference)
- OwnVehicle.OwnVehicle - **INHERITS** -> OwnVehicleBase.OwnVehicleBase (Runtime class __bases__)
- OwnVehicle.OwnVehicle - **DECLARES_METHOD** -> OwnVehicle.OwnVehicle._avatar (Runtime class dictionary)
- OwnVehicle.OwnVehicle - **DECLARES_METHOD** -> OwnVehicle.OwnVehicle.initialUpdate (Runtime class dictionary)
- OwnVehicle.OwnVehicle - **DECLARES_METHOD** -> OwnVehicle.OwnVehicle._doLog (Runtime class dictionary)
- OwnVehicle.OwnVehicle - **DECLARES_METHOD** -> OwnVehicle.OwnVehicle._serverTime (Runtime class dictionary)
- OwnVehicle.OwnVehicle - **DECLARES_METHOD** -> OwnVehicle.OwnVehicle._entities (Runtime class dictionary)
- OwnVehicle - **IMPORTS** -> BigWorld (Runtime module namespace reference)