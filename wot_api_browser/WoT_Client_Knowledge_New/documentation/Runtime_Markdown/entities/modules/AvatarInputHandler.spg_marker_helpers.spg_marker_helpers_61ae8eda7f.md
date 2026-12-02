# AvatarInputHandler.spg_marker_helpers.spg_marker_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarInputHandler.spg_marker_helpers.spg_marker_helpers
- **Objects:** 155
- **Updated:** 2026-12-02 10:56:42

## Objects

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/spg_marker_helpers/spg_marker_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AimingSystems", 
    "BigWorld", 
    "CollisionStrategy", 
    "IntEnum", 
    "SPGShotResultEnum", 
    "VehicleEntity", 
    "_SPG_SHOT_RESULT_TOLERANCE", 
    "absolute_import", 
    "division", 
    "getSPGShotFlyTime", 
    "getSPGShotResult", 
    "getVehicleShotSpeedByFactors", 
    "math_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Controls and Input

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.CollisionStrategy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COLLIDE_DYNAMIC_AND_STATIC", 
    "COLLIDE_VEHICLES_AND_STATIC_SCENE", 
    "getCollisionFunction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Controls and Input

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.CollisionStrategy.getCollisionFunction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collisionStrategy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.CollisionStrategy"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Controls and Input

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.IntEnum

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Controls and Input

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.IntEnum._member_type_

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
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.IntEnum"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Controls and Input

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.SPGShotResultEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "HIT", 
    "NOT_HIT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.SPGShotResultEnum._member_type_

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
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.SPGShotResultEnum"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 154, 
  "attribute_names": [
    "_Vehicle__appearanceCache", 
    "_Vehicle__checkDelayedRespawn", 
    "_Vehicle__getCollisionComponent", 
    "_Vehicle__getDynamicImpulse", 
    "_Vehicle__getImpulse", 
    "_Vehicle__initAdditionalFilters", 
    "_Vehicle__logVehicle", 
    "_Vehicle__onActivateAppearance", 
    "_Vehicle__onAppearanceReady", 
    "_Vehicle__onCreateAppearanceComponents", 
    "_Vehicle__onVehicleDeath", 
    "_Vehicle__onVehicleInfoAdded", 
    "_Vehicle__resetAppearance", 
    "_Vehicle__setDamageStickers", 
    "_Vehicle__settingsCore", 
    "_Vehicle__showDynamicCollisionEffect", 
    "_Vehicle__showStaticCollisionEffect", 
    "_Vehicle__specialSounds", 
    "_Vehicle__startWGPhysics", 
    "_Vehicle__stopExtras", 
    "_Vehicle__stopWGPhysics", 
    "_Vehicle__updateCachedStunInfo", 
    "_Vehicle__updateModifiers", 
    "_isDestructibleMayBeBroken", 
    "activeGunIndexes", 
    "addCameraCollider", 
    "addModel", 
    "battleModifiers", 
    "calcMaxComponentIdx", 
    "cameraTargetMatrix", 
    "changeVehicleExtrasSetting", 
    "collideSegmentExt", 
    "confirmTurretDetachment", 
    "deferredRespawnVehicle", 
    "delModel", 
    "drawEdge", 
    "dualGunIndex", 
    "events", 
    "getAimParams", 
    "getBounds", 
    "getDescr", 
    "getExtraHitPoint", 
    "getGunBurstParams", 
    "getMasterVehID", 
    "getMatinfo", 
    "getOptionalDevices", 
    "getServerGunAngles", 
    "getSiegeSwitchTimeLeft", 
    "getSpeed", 
    "getStunInfo", 
    "getVehicleMechanicComponent", 
    "getVseContextInstance", 
    "guiSessionProvider", 
    "hasMovingFlags", 
    "hasSpeedometer", 
    "isAlive", 
    "isEnteringWorld", 
    "isMainMultiGun", 
    "isOnFire", 
    "isPitchHullAimingAvailable", 
    "isPlayerTeam", 
    "isPostmortemViewPointDefined", 
    "isScout", 
    "isTrackWithinTrack", 
    "isTurretDetached", 
    "isTurretDetachmentConfirmationNeeded", 
    "isTurretMarkedForDetachment", 
    "isWheeledTech", 
    "label", 
    "lobbyContext", 
    "maxHealth", 
    "notifyInputKeysDown", 
    "onActiveDualGunChanged", 
    "onArenaDestroyed", 
    "onDebuffEffectApplied", 
    "onDestroy", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onExtraHitted", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "onPushed", 
    "onSiegeStateUpdated", 
    "onStaticCollision", 
    "onVehiclePickup", 
    "quickShellChangerIsActive", 
    "refreshNationalVoice", 
    "reload", 
    "removeCameraCollider", 
    "removeEdge", 
    "resetProperties", 
    "respawnVehicle", 
    "set_burnoutLevel", 
    "set_crewCompactDescrs", 
    "set_customRoleSlotTypeId", 
    "set_damageStickers", 
    "set_disabledSwitches", 
    "set_dotEffect", 
    "set_engineMode", 
    "set_enhancements", 
    "set_gunAnglesPacked", 
    "set_health", 
    "set_isBlockingCapture", 
    "set_isCrewActive", 
    "set_isHidden", 
    "set_isSpeedCapturing", 
    "set_isStrafing", 
    "set_onRespawnReloadTimeFactor", 
    "set_perks", 
    "set_perksRibbonNotify", 
    "set_postmortemViewPointName", 
    "set_publicInfo", 
    "set_publicStateModifiers", 
    "set_quickShellChangerFactor", 
    "set_remoteCamera", 
    "set_setups", 
    "set_setupsIndexes", 
    "set_siegeState", 
    "set_steeringAngles", 
    "set_stunInfo", 
    "set_vehPostProgression", 
    "set_wheelsScroll", 
    "set_wheelsState", 
    "show", 
    "showAmmoBayEffect", 
    "showCollisionEffect", 
    "showDamageFromExplosion", 
    "showDamageFromShot", 
    "showRammingEffect", 
    "showShooting", 
    "showSplashHitEffect", 
    "showVehicleCollisionEffect", 
    "speedInfo", 
    "startGUIVisual", 
    "startVisual", 
    "stopGUIVisual", 
    "stopVisual", 
    "turnoffThrottle", 
    "twinGunIndexes", 
    "typeCompDescr", 
    "updateLaserSight", 
    "updateStunInfo", 
    "updateTimeBetweenShots", 
    "wheelsScrollFilters", 
    "wheelsScrollSmoothed", 
    "wheelsSteeringFilters", 
    "wheelsSteeringSmoothed"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "cgf_script.entity_dyn_components.BWEntitiyComponentTracker", 
    "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
  ]
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

**Additional Topics:** Vehicles

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

**Additional Topics:** Events and Handlers

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

**Additional Topics:** Equipment and Consumables

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

**Additional Topics:** Events and Handlers

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

**Additional Topics:** Events and Handlers

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity"
}

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers._SPG_SHOT_RESULT_TOLERANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.25

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Controls and Input

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.getSPGShotFlyTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetPosition, shotVelVector, shotPos, maxDistance, shotVel, vehAttrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Controls and Input

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.getSPGShotResult

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.getVehicleShotSpeedByFactors

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Controls and Input

## Relationships

- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers - **IMPORTS** -> AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.IntEnum - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.IntEnum._member_type_ (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_publicStateModifiers (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_remoteCamera (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.show (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.stopGUIVisual (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_quickShellChangerFactor (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.confirmTurretDetachment (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.hasSpeedometer (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showDamageFromShot (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.resetProperties (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_dotEffect (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getMasterVehID (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__getCollisionComponent (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isBlockingCapture (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.speedInfo (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showSplashHitEffect (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onExtraHitted (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_health (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_enhancements (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.startGUIVisual (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getSpeed (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_engineMode (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getStunInfo (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__stopExtras (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showAmmoBayEffect (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isPlayerTeam (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.reload (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_publicInfo (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_perks (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_vehPostProgression (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onDynamicComponentDestroyed (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showRammingEffect (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__setDamageStickers (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.notifyInputKeysDown (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isMainMultiGun (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_damageStickers (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._isDestructibleMayBeBroken (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isPitchHullAimingAvailable (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.collideSegmentExt (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.cameraTargetMatrix (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onVehiclePickup (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.label (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getDescr (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_setupsIndexes (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.twinGunIndexes (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_setups (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onAppearanceReady (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__resetAppearance (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.addModel (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onStaticCollision (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getVseContextInstance (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__stopWGPhysics (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__startWGPhysics (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_stunInfo (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.respawnVehicle (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_burnoutLevel (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_disabledSwitches (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.changeVehicleExtrasSetting (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isCrewActive (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__initAdditionalFilters (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_wheelsScroll (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onVehicleDeath (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.turnoffThrottle (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isTurretDetached (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__getDynamicImpulse (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getMatinfo (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getAimParams (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getExtraHitPoint (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getSiegeSwitchTimeLeft (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onEnterWorld (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.calcMaxComponentIdx (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isSpeedCapturing (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onDynamicComponentCreated (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.maxHealth (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isStrafing (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.delModel (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getServerGunAngles (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.hasMovingFlags (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_customRoleSlotTypeId (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_crewCompactDescrs (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isAlive (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.stopVisual (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showDamageFromExplosion (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__updateModifiers (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showVehicleCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.removeCameraCollider (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.wheelsScrollFilters (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.showShooting (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.wheelsSteeringFilters (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.startVisual (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.dualGunIndex (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.updateTimeBetweenShots (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.quickShellChangerIsActive (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onArenaDestroyed (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onPushed (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isOnFire (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_steeringAngles (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onDebuffEffectApplied (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onHealthChanged (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.updateStunInfo (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_siegeState (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.addCameraCollider (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_gunAnglesPacked (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.wheelsSteeringSmoothed (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getGunBurstParams (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isScout (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__logVehicle (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.activeGunIndexes (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isWheeledTech (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.typeCompDescr (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_isHidden (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_wheelsState (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isTurretMarkedForDetachment (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_perksRibbonNotify (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.wheelsScrollSmoothed (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.refreshNationalVoice (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.events (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.updateLaserSight (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.removeEdge (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.deferredRespawnVehicle (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getVehicleMechanicComponent (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__getImpulse (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity._Vehicle__onActivateAppearance (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isTrackWithinTrack (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getBounds (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.battleModifiers (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isPostmortemViewPointDefined (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.drawEdge (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onSiegeStateUpdated (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.set_postmortemViewPointName (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.isEnteringWorld (Runtime property descriptor)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onActiveDualGunChanged (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.onDestroy (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.VehicleEntity.getOptionalDevices (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.SPGShotResultEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.SPGShotResultEnum - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.SPGShotResultEnum._member_type_ (Runtime class dictionary)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.CollisionStrategy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.CollisionStrategy - **DECLARES_METHOD** -> AvatarInputHandler.spg_marker_helpers.spg_marker_helpers.CollisionStrategy.getCollisionFunction (Runtime class dictionary)