# AvatarVehiclesInfo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/AvatarVehiclesInfo
- **Objects:** 160
- **Updated:** 2026-12-02 10:56:43

## Objects

### AvatarVehiclesInfo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarVehiclesInfo.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AvatarVehiclesInfo", 
    "AvatarVehiclesInfoBase", 
    "BigWorld", 
    "Vehicle", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.AvatarVehiclesInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "setVehInfo_isAlive"
  ], 
  "bases": [
    "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
  ]
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.AvatarVehiclesInfo.setVehInfo_isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfo"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.AvatarVehiclesInfoBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "SET_VEH_INFO_FMT", 
    "_onVehicleUpdated", 
    "_updateVehicleInfo", 
    "avatar", 
    "setNested_vehiclesInfo", 
    "setSlice_vehiclesInfo", 
    "setVehInfo_fogOfWar", 
    "setVehInfo_frags", 
    "setVehInfo_isAlive", 
    "setVehInfo_isAvatarReady", 
    "setVehInfo_isTeamKiller", 
    "setVehInfo_position", 
    "setVehInfo_tkills"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.AvatarVehiclesInfoBase._onVehicleUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.AvatarVehiclesInfoBase._updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diffBuffer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

**Additional Topics:** Vehicles, Entities and Components

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.avatar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setNested_vehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changePath, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setSlice_vehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changePath, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_fogOfWar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_frags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_isTeamKiller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_position

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_tkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.AvatarVehiclesInfoBase"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle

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

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Timers and Scheduling, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicle Customization, User Interface, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Vehicles, Entities and Components

### AvatarVehiclesInfo.Vehicle._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Timers and Scheduling, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles, Vehicle Physics and Movement

### AvatarVehiclesInfo.Vehicle._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles, Vehicle Physics and Movement

### AvatarVehiclesInfo.Vehicle._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### AvatarVehiclesInfo.Vehicle.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Localization and Text, Vehicles

### AvatarVehiclesInfo.Vehicle.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Turrets and Guns, Vehicles

### AvatarVehiclesInfo.Vehicle.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Events and Handlers, Vehicles

### AvatarVehiclesInfo.Vehicle.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Localization and Text, Vehicles

### AvatarVehiclesInfo.Vehicle.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

### AvatarVehiclesInfo.Vehicle.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles, Vehicle Physics and Movement

### AvatarVehiclesInfo.Vehicle.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### AvatarVehiclesInfo.Vehicle.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Localization and Text, Vehicles

### AvatarVehiclesInfo.Vehicle.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles, Vehicle Physics and Movement

### AvatarVehiclesInfo.Vehicle.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### AvatarVehiclesInfo.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles, Vehicle Physics and Movement

### AvatarVehiclesInfo.Vehicle.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Turrets and Guns, Vehicles

### AvatarVehiclesInfo.Vehicle.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Turrets and Guns, Vehicles

### AvatarVehiclesInfo.Vehicle.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Turrets and Guns, Vehicles

### AvatarVehiclesInfo.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Events and Handlers, Controls and Input, Vehicles

### AvatarVehiclesInfo.Vehicle.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### AvatarVehiclesInfo.Vehicle.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Damage and Destruction, User Interface, Vehicles

### AvatarVehiclesInfo.Vehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Sound and Audio, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Timers and Scheduling, Vehicles

### AvatarVehiclesInfo.Vehicle.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles, Vehicle Physics and Movement

### AvatarVehiclesInfo.Vehicle.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, Vehicles

### AvatarVehiclesInfo.Vehicle.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### AvatarVehiclesInfo.Vehicle.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Progression and Economy, Vehicles

### AvatarVehiclesInfo.Vehicle.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles, Vehicle Physics and Movement

### AvatarVehiclesInfo.Vehicle.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

### AvatarVehiclesInfo.Vehicle.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfo.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicles

## Relationships

- AvatarVehiclesInfo.AvatarVehiclesInfo - **INHERITS** -> AvatarVehiclesInfoBase.AvatarVehiclesInfoBase (Runtime class __bases__)
- AvatarVehiclesInfo.AvatarVehiclesInfo - **DECLARES_METHOD** -> AvatarVehiclesInfo.AvatarVehiclesInfo.setVehInfo_isAlive (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- AvatarVehiclesInfo.Vehicle - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- AvatarVehiclesInfo.Vehicle - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_remoteCamera (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.show (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.stopGUIVisual (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.hasSpeedometer (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.showDamageFromShot (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.resetProperties (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_dotEffect (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.getMasterVehID (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.speedInfo (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.showSplashHitEffect (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.onExtraHitted (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_health (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_enhancements (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.showCollisionEffect (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.startGUIVisual (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.getSpeed (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_engineMode (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.getStunInfo (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.isPlayerTeam (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.reload (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_publicInfo (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_perks (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_vehPostProgression (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.showRammingEffect (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.isMainMultiGun (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_damageStickers (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.collideSegmentExt (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.onVehiclePickup (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.label (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.getDescr (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_setupsIndexes (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.twinGunIndexes (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_setups (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.addModel (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.onStaticCollision (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.getVseContextInstance (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_stunInfo (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.respawnVehicle (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_burnoutLevel (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_disabledSwitches (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_isCrewActive (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_wheelsScroll (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.turnoffThrottle (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.isTurretDetached (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.getMatinfo (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.getAimParams (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.getExtraHitPoint (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.onEnterWorld (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.maxHealth (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_isStrafing (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.delModel (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.getServerGunAngles (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.hasMovingFlags (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.isAlive (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.stopVisual (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.removeCameraCollider (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.showShooting (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.startVisual (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.dualGunIndex (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.onArenaDestroyed (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.onPushed (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.isOnFire (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_steeringAngles (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.onHealthChanged (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.updateStunInfo (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_siegeState (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.addCameraCollider (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.getGunBurstParams (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.isScout (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.activeGunIndexes (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.isWheeledTech (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.typeCompDescr (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_isHidden (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_wheelsState (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.refreshNationalVoice (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.events (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.updateLaserSight (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.removeEdge (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.getBounds (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.battleModifiers (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.drawEdge (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.Vehicle.isEnteringWorld (Runtime property descriptor)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.onLeaveWorld (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.onDestroy (Runtime class dictionary)
- AvatarVehiclesInfo.Vehicle - **DECLARES_METHOD** -> AvatarVehiclesInfo.Vehicle.getOptionalDevices (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfo.AvatarVehiclesInfoBase.setNested_vehiclesInfo (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfo.AvatarVehiclesInfoBase.setSlice_vehiclesInfo (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_isAvatarReady (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_isTeamKiller (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfo.AvatarVehiclesInfoBase._onVehicleUpdated (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_position (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_tkills (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_frags (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_fogOfWar (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase - **DECLARES_PROPERTY** -> AvatarVehiclesInfo.AvatarVehiclesInfoBase.avatar (Runtime property descriptor)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfo.AvatarVehiclesInfoBase._updateVehicleInfo (Runtime class dictionary)
- AvatarVehiclesInfo.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfo.AvatarVehiclesInfoBase.setVehInfo_isAlive (Runtime class dictionary)
- AvatarVehiclesInfo - **IMPORTS** -> BigWorld (Runtime module namespace reference)