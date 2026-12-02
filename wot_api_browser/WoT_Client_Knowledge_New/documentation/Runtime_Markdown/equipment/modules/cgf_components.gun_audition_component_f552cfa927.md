# cgf_components.gun_audition_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/cgf_components.gun_audition_component
- **Objects:** 152
- **Updated:** 2026-12-02 10:57:53

## Objects

### cgf_components.gun_audition_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/gun_audition_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CGF", 
    "GunAudition", 
    "GunAuditionsSystem", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "Vehicle", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### cgf_components.gun_audition_component.GunAudition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isPlayer"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### cgf_components.gun_audition_component.GunAudition.isPlayer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.gun_audition_component.GunAudition"
}

**Additional Topics:** Entities and Components, User Interface

### cgf_components.gun_audition_component.GunAuditionsSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "GunAuditionActivated", 
    "Reactions", 
    "VehicleAccess", 
    "onGunAuditionAdded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### cgf_components.gun_audition_component.GunAuditionsSystem.onGunAuditionAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, gunAudition, vehicleAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.GunAuditionsSystem"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### cgf_components.gun_audition_component.GunAuditionsSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.GunAuditionsSystem"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### cgf_components.gun_audition_component.IS_CGF_DUMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, User Interface

### cgf_components.gun_audition_component.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, User Interface

### cgf_components.gun_audition_component.Vehicle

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

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### cgf_components.gun_audition_component.Vehicle._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### cgf_components.gun_audition_component.Vehicle._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Timers and Scheduling

### cgf_components.gun_audition_component.Vehicle._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.gun_audition_component.Vehicle._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.gun_audition_component.Vehicle._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Vehicles

### cgf_components.gun_audition_component.Vehicle.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### cgf_components.gun_audition_component.Vehicle.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Vehicles

### cgf_components.gun_audition_component.Vehicle.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

### cgf_components.gun_audition_component.Vehicle.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.gun_audition_component.Vehicle.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Vehicles

### cgf_components.gun_audition_component.Vehicle.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.gun_audition_component.Vehicle.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### cgf_components.gun_audition_component.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.gun_audition_component.Vehicle.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### cgf_components.gun_audition_component.Vehicle.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### cgf_components.gun_audition_component.Vehicle.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### cgf_components.gun_audition_component.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Controls and Input

### cgf_components.gun_audition_component.Vehicle.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### cgf_components.gun_audition_component.Vehicle.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Timers and Scheduling

### cgf_components.gun_audition_component.Vehicle.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.gun_audition_component.Vehicle.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### cgf_components.gun_audition_component.Vehicle.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, User Interface

### cgf_components.gun_audition_component.Vehicle.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, User Interface

### cgf_components.gun_audition_component.Vehicle.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.gun_audition_component.Vehicle.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.gun_audition_component.Vehicle.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.gun_audition_component.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

## Relationships

- cgf_components.gun_audition_component - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.gun_audition_component.GunAudition - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.gun_audition_component.GunAudition - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.GunAudition.isPlayer (Runtime property descriptor)
- cgf_components.gun_audition_component.GunAuditionsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.gun_audition_component.GunAuditionsSystem - **DECLARES_METHOD** -> cgf_components.gun_audition_component.GunAuditionsSystem.onGunAuditionAdded (Runtime class dictionary)
- cgf_components.gun_audition_component.GunAuditionsSystem - **DECLARES_METHOD** -> cgf_components.gun_audition_component.GunAuditionsSystem.update (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- cgf_components.gun_audition_component.Vehicle - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- cgf_components.gun_audition_component.Vehicle - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_remoteCamera (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.show (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.stopGUIVisual (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.hasSpeedometer (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.showDamageFromShot (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.resetProperties (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_dotEffect (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.getMasterVehID (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.speedInfo (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.showSplashHitEffect (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.onExtraHitted (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_health (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_enhancements (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.showCollisionEffect (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.startGUIVisual (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.getSpeed (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_engineMode (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.getStunInfo (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.isPlayerTeam (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.reload (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_publicInfo (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_perks (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_vehPostProgression (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.showRammingEffect (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.isMainMultiGun (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_damageStickers (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.collideSegmentExt (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.onVehiclePickup (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.label (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.getDescr (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_setupsIndexes (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.twinGunIndexes (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_setups (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.addModel (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.onStaticCollision (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.getVseContextInstance (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_stunInfo (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.respawnVehicle (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_burnoutLevel (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_disabledSwitches (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_isCrewActive (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_wheelsScroll (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.turnoffThrottle (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.isTurretDetached (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.getMatinfo (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.getAimParams (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.getExtraHitPoint (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.onEnterWorld (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.maxHealth (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_isStrafing (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.delModel (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.getServerGunAngles (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.hasMovingFlags (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.isAlive (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.stopVisual (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.removeCameraCollider (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.showShooting (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.startVisual (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.dualGunIndex (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.onArenaDestroyed (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.onPushed (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.isOnFire (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_steeringAngles (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.onHealthChanged (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.updateStunInfo (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_siegeState (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.addCameraCollider (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.getGunBurstParams (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.isScout (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.activeGunIndexes (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.isWheeledTech (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.typeCompDescr (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_isHidden (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_wheelsState (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.refreshNationalVoice (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.events (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.updateLaserSight (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.removeEdge (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.getBounds (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.battleModifiers (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.drawEdge (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_PROPERTY** -> cgf_components.gun_audition_component.Vehicle.isEnteringWorld (Runtime property descriptor)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.onLeaveWorld (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.onDestroy (Runtime class dictionary)
- cgf_components.gun_audition_component.Vehicle - **DECLARES_METHOD** -> cgf_components.gun_audition_component.Vehicle.getOptionalDevices (Runtime class dictionary)