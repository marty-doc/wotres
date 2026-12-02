# VehicleObserverGunRotator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/VehicleObserverGunRotator
- **Objects:** 77
- **Updated:** 2026-12-02 10:57:10

## Objects

### VehicleObserverGunRotator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VehicleObserverGunRotator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "Math", 
    "VehicleGunRotator", 
    "VehicleObserverGunRotator", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "ANGLE_EPS", 
    "USE_LOCK_PREDICTION", 
    "_VehicleGunRotator__AIMING_PERFECTION_DELAY", 
    "_VehicleGunRotator__AIMING_PERFECTION_RANGE", 
    "_VehicleGunRotator__INSUFFICIENT_TIME_DIFF", 
    "_VehicleGunRotator__MAX_TIME_DIFF", 
    "_VehicleGunRotator__ROTATION_TICK_LENGTH", 
    "_VehicleGunRotator__TURRET_YAW_ALLOWED_ERROR_CONST", 
    "_VehicleGunRotator__TURRET_YAW_ALLOWED_ERROR_FACTOR", 
    "_VehicleGunRotator__applyTurretYawLimits", 
    "_VehicleGunRotator__calcAngleBetweenShotPointAndMarker", 
    "_VehicleGunRotator__getCappedShotTargetInfo", 
    "_VehicleGunRotator__getGunInstallationShotsInfo", 
    "_VehicleGunRotator__getGunMarkerInfo", 
    "_VehicleGunRotator__getGunPitchLimits", 
    "_VehicleGunRotator__getGunStaticPitch", 
    "_VehicleGunRotator__getRotationWays", 
    "_VehicleGunRotator__getShotPosition", 
    "_VehicleGunRotator__getSupportMarkersInfo", 
    "_VehicleGunRotator__getTargetedEnemyForGun", 
    "_VehicleGunRotator__getTimeDiff", 
    "_VehicleGunRotator__getTurretStaticYaw", 
    "_VehicleGunRotator__getTurretYawLimits", 
    "_VehicleGunRotator__getTurretYawWithSpeedLimit", 
    "_VehicleGunRotator__isOutOfLimits", 
    "_VehicleGunRotator__onTick", 
    "_VehicleGunRotator__onVehicleFeedbackReceived", 
    "_VehicleGunRotator__rotate", 
    "_VehicleGunRotator__sessionProvider", 
    "_VehicleGunRotator__set_clientMode", 
    "_VehicleGunRotator__set_shotPointSourceFunctor", 
    "_VehicleGunRotator__set_showServerMarker", 
    "_VehicleGunRotator__set_targetLastShotPoint", 
    "_VehicleGunRotator__shotPointSourceFunctor_Default", 
    "_VehicleGunRotator__stopTrackingWithPerfection", 
    "_VehicleGunRotator__syncWithServerTurretYaw", 
    "_VehicleGunRotator__trackPointOnServer", 
    "_VehicleGunRotator__updateGunMarker", 
    "_VehicleGunRotator__updateGunMatrix", 
    "_VehicleGunRotator__updateShotPointOnServer", 
    "_VehicleGunRotator__updateTurretMatrix", 
    "applySettings", 
    "clientMode", 
    "destroy", 
    "dispersionAngle", 
    "fixShotPosition", 
    "forceGunParams", 
    "getAttachedVehicleID", 
    "getAvatarOwnVehicleStabilisedMatrix", 
    "getCurShotDispersionAngles", 
    "getCurShotPosition", 
    "getNextGunPitch", 
    "getNextTurretYaw", 
    "getShotParams", 
    "gunMatrix", 
    "gunPitch", 
    "lock", 
    "markerInfo", 
    "maxturretRotationSpeed", 
    "predictLockedTargetShotPoint", 
    "reset", 
    "setShotPosition", 
    "settingsCore", 
    "shotPointSourceFunctor", 
    "showServerMarker", 
    "start", 
    "stop", 
    "stopTrackingOnServer", 
    "switchActiveGun", 
    "targetLastShotPoint", 
    "turretMatrix", 
    "turretRotationSpeed", 
    "turretYaw", 
    "unFixShotPosition", 
    "update", 
    "updateMultiGunCollisionData", 
    "updateRotationAndGunMarker"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__applyTurretYawLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, angle, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, Events and Handlers, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__calcAngleBetweenShotPointAndMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Turrets and Guns

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getCappedShotTargetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPos, shotVec, shotDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getGunInstallationShotsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getGunMarkerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPos, shotVec, dispersionAngles, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Equipment and Consumables, Events and Handlers

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getGunPitchLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getGunStaticPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getRotationWays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curAngle, shotAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getShotPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getSupportMarkersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Turrets and Guns

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTargetedEnemyForGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunShotPosition, excludeTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTimeDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretStaticYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, Events and Handlers, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretYawLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, Events and Handlers, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretYawWithSpeedLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle, diff, limit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, Events and Handlers, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__isOutOfLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__onTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling, Turrets and Guns

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__rotate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPoint, timeDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__set_clientMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Turrets and Guns

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__set_shotPointSourceFunctor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__set_showServerMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Turrets and Guns

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__set_targetLastShotPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__shotPointSourceFunctor_Default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__stopTrackingWithPerfection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__syncWithServerTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretYaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, Events and Handlers, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__trackPointOnServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__updateGunMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Equipment and Consumables, Events and Handlers

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__updateGunMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pitch, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__updateShotPointOnServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__updateTurretMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, Events and Handlers, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Turrets and Guns

### VehicleObserverGunRotator.VehicleGunRotator.clientMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Turrets and Guns

### VehicleObserverGunRotator.VehicleGunRotator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Turrets and Guns

### VehicleObserverGunRotator.VehicleGunRotator.dispersionAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Turrets and Guns

### VehicleObserverGunRotator.VehicleGunRotator.fixShotPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretYaw, gunPitch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.forceGunParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretYaw, gunPitch, dispAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.getAttachedVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, Turrets and Guns

### VehicleObserverGunRotator.VehicleGunRotator.getAvatarOwnVehicleStabilisedMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Turrets and Guns

### VehicleObserverGunRotator.VehicleGunRotator.getCurShotDispersionAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Turrets and Guns

### VehicleObserverGunRotator.VehicleGunRotator.getCurShotPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.getNextGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curAngle, shotAngle, timeDiff, angleLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.getNextTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curAngle, shotAngle, speedLimit, angleLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, Events and Handlers, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.getShotParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.gunMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.gunPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.markerInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Turrets and Guns

### VehicleObserverGunRotator.VehicleGunRotator.maxturretRotationSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, Events and Handlers, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.predictLockedTargetShotPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.setShotPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.shotPointSourceFunctor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.showServerMarker

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Turrets and Guns

### VehicleObserverGunRotator.VehicleGunRotator.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.stopTrackingOnServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.switchActiveGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeGuns)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.targetLastShotPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.turretMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, Events and Handlers, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.turretRotationSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, Events and Handlers, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.turretYaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, Events and Handlers, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.unFixShotPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.updateMultiGunCollisionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleGunRotator.updateRotationAndGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPoint, timeDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Equipment and Consumables, Events and Handlers

### VehicleObserverGunRotator.VehicleObserverGunRotator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getAttachedVehicleID", 
    "getAvatarOwnVehicleStabilisedMatrix", 
    "getNextGunPitch", 
    "getNextTurretYaw", 
    "setShotPosition", 
    "start", 
    "update", 
    "updateRotationAndGunMarker"
  ], 
  "bases": [
    "VehicleGunRotator.VehicleGunRotator"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleObserverGunRotator.getAttachedVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleObserverGunRotator"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, Turrets and Guns

### VehicleObserverGunRotator.VehicleObserverGunRotator.getAvatarOwnVehicleStabilisedMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleObserverGunRotator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Turrets and Guns

### VehicleObserverGunRotator.VehicleObserverGunRotator.getNextGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curAngle, shotAngle, timeDiff, angleLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleObserverGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleObserverGunRotator.getNextTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curAngle, shotAngle, speedLimit, angleLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleObserverGunRotator"
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, Events and Handlers, Vehicles

### VehicleObserverGunRotator.VehicleObserverGunRotator.setShotPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleObserverGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleObserverGunRotator.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleObserverGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleObserverGunRotator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleObserverGunRotator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Turrets and Guns, Vehicles

### VehicleObserverGunRotator.VehicleObserverGunRotator.updateRotationAndGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPoint, timeDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleObserverGunRotator.VehicleObserverGunRotator"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Equipment and Consumables, Events and Handlers

## Relationships

- VehicleObserverGunRotator.VehicleGunRotator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTimeDiff (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.getCurShotDispersionAngles (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.getCurShotPosition (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleObserverGunRotator.VehicleGunRotator.showServerMarker (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getCappedShotTargetInfo (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__set_clientMode (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretYawWithSpeedLimit (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__isOutOfLimits (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.start (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__updateGunMatrix (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__syncWithServerTurretYaw (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.updateMultiGunCollisionData (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleObserverGunRotator.VehicleGunRotator.dispersionAngle (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__shotPointSourceFunctor_Default (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleObserverGunRotator.VehicleGunRotator.gunPitch (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTargetedEnemyForGun (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__updateGunMarker (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__calcAngleBetweenShotPointAndMarker (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleObserverGunRotator.VehicleGunRotator.turretMatrix (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.unFixShotPosition (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getGunMarkerInfo (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.reset (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__onVehicleFeedbackReceived (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.getNextGunPitch (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getShotPosition (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getGunStaticPitch (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.applySettings (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.getShotParams (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.getNextTurretYaw (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.getAvatarOwnVehicleStabilisedMatrix (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.lock (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleObserverGunRotator.VehicleGunRotator.markerInfo (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleObserverGunRotator.VehicleGunRotator.shotPointSourceFunctor (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.fixShotPosition (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleObserverGunRotator.VehicleGunRotator.maxturretRotationSpeed (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleObserverGunRotator.VehicleGunRotator.targetLastShotPoint (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.predictLockedTargetShotPoint (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__set_showServerMarker (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.updateRotationAndGunMarker (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleObserverGunRotator.VehicleGunRotator.gunMatrix (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getRotationWays (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__trackPointOnServer (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__updateShotPointOnServer (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__set_shotPointSourceFunctor (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretYawLimits (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__applyTurretYawLimits (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.destroy (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.switchActiveGun (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__onTick (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.stop (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.update (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.getAttachedVehicleID (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretStaticYaw (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.forceGunParams (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleObserverGunRotator.VehicleGunRotator.clientMode (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__rotate (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__updateTurretMatrix (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getSupportMarkersInfo (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getGunPitchLimits (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleObserverGunRotator.VehicleGunRotator.turretRotationSpeed (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleObserverGunRotator.VehicleGunRotator.turretYaw (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getGunInstallationShotsInfo (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.stopTrackingOnServer (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__set_targetLastShotPoint (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__stopTrackingWithPerfection (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleGunRotator.setShotPosition (Runtime class dictionary)
- VehicleObserverGunRotator - **IMPORTS** -> Math (Runtime module namespace reference)
- VehicleObserverGunRotator.VehicleObserverGunRotator - **INHERITS** -> VehicleGunRotator.VehicleGunRotator (Runtime class __bases__)
- VehicleObserverGunRotator.VehicleObserverGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleObserverGunRotator.getAttachedVehicleID (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleObserverGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleObserverGunRotator.getNextTurretYaw (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleObserverGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleObserverGunRotator.updateRotationAndGunMarker (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleObserverGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleObserverGunRotator.getAvatarOwnVehicleStabilisedMatrix (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleObserverGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleObserverGunRotator.update (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleObserverGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleObserverGunRotator.start (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleObserverGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleObserverGunRotator.getNextGunPitch (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleObserverGunRotator - **DECLARES_METHOD** -> VehicleObserverGunRotator.VehicleObserverGunRotator.setShotPosition (Runtime class dictionary)
- VehicleObserverGunRotator - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- VehicleObserverGunRotator - **IMPORTS** -> BigWorld (Runtime module namespace reference)