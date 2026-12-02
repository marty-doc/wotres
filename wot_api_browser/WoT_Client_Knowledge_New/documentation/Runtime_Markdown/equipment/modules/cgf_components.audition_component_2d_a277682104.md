# cgf_components.audition_component_2d

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/cgf_components.audition_component_2d
- **Objects:** 151
- **Updated:** 2026-12-02 10:57:53

## Objects

### cgf_components.audition_component_2d

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/audition_component_2d.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Audition2D", 
    "AuditionsSystem", 
    "CGF", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "Vehicle", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### cgf_components.audition_component_2d.Audition2D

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

### cgf_components.audition_component_2d.Audition2D.isPlayer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.audition_component_2d.Audition2D"
}

**Additional Topics:** Entities and Components, User Interface

### cgf_components.audition_component_2d.AuditionsSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "Activated", 
    "Reactions", 
    "VehicleAccess", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### cgf_components.audition_component_2d.AuditionsSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.AuditionsSystem"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### cgf_components.audition_component_2d.IS_CGF_DUMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, User Interface

### cgf_components.audition_component_2d.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, User Interface

### cgf_components.audition_component_2d.Vehicle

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

### cgf_components.audition_component_2d.Vehicle._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### cgf_components.audition_component_2d.Vehicle._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### cgf_components.audition_component_2d.Vehicle._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Timers and Scheduling

### cgf_components.audition_component_2d.Vehicle._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.audition_component_2d.Vehicle._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.audition_component_2d.Vehicle._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Vehicles

### cgf_components.audition_component_2d.Vehicle.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### cgf_components.audition_component_2d.Vehicle.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Vehicles

### cgf_components.audition_component_2d.Vehicle.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

### cgf_components.audition_component_2d.Vehicle.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.audition_component_2d.Vehicle.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Vehicles

### cgf_components.audition_component_2d.Vehicle.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.audition_component_2d.Vehicle.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### cgf_components.audition_component_2d.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.audition_component_2d.Vehicle.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### cgf_components.audition_component_2d.Vehicle.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### cgf_components.audition_component_2d.Vehicle.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### cgf_components.audition_component_2d.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Controls and Input

### cgf_components.audition_component_2d.Vehicle.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### cgf_components.audition_component_2d.Vehicle.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Timers and Scheduling

### cgf_components.audition_component_2d.Vehicle.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.audition_component_2d.Vehicle.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### cgf_components.audition_component_2d.Vehicle.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, User Interface

### cgf_components.audition_component_2d.Vehicle.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, User Interface

### cgf_components.audition_component_2d.Vehicle.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.audition_component_2d.Vehicle.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### cgf_components.audition_component_2d.Vehicle.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.audition_component_2d.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

## Relationships

- cgf_components.audition_component_2d - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.audition_component_2d.Audition2D - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.audition_component_2d.Audition2D - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Audition2D.isPlayer (Runtime property descriptor)
- cgf_components.audition_component_2d.AuditionsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.audition_component_2d.AuditionsSystem - **DECLARES_METHOD** -> cgf_components.audition_component_2d.AuditionsSystem.update (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- cgf_components.audition_component_2d.Vehicle - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- cgf_components.audition_component_2d.Vehicle - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_remoteCamera (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.show (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.stopGUIVisual (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.hasSpeedometer (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.showDamageFromShot (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.resetProperties (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_dotEffect (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.getMasterVehID (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.speedInfo (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.showSplashHitEffect (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.onExtraHitted (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_health (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_enhancements (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.showCollisionEffect (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.startGUIVisual (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.getSpeed (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_engineMode (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.getStunInfo (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.isPlayerTeam (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.reload (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_publicInfo (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_perks (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_vehPostProgression (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.showRammingEffect (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.isMainMultiGun (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_damageStickers (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.collideSegmentExt (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.onVehiclePickup (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.label (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.getDescr (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_setupsIndexes (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.twinGunIndexes (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_setups (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.addModel (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.onStaticCollision (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.getVseContextInstance (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_stunInfo (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.respawnVehicle (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_burnoutLevel (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_disabledSwitches (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_isCrewActive (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_wheelsScroll (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.turnoffThrottle (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.isTurretDetached (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.getMatinfo (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.getAimParams (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.getExtraHitPoint (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.onEnterWorld (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.maxHealth (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_isStrafing (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.delModel (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.getServerGunAngles (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.hasMovingFlags (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.isAlive (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.stopVisual (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.removeCameraCollider (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.showShooting (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.startVisual (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.dualGunIndex (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.onArenaDestroyed (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.onPushed (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.isOnFire (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_steeringAngles (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.onHealthChanged (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.updateStunInfo (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_siegeState (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.addCameraCollider (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.getGunBurstParams (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.isScout (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.activeGunIndexes (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.isWheeledTech (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.typeCompDescr (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_isHidden (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_wheelsState (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.refreshNationalVoice (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.events (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.updateLaserSight (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.removeEdge (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.getBounds (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.battleModifiers (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.drawEdge (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_PROPERTY** -> cgf_components.audition_component_2d.Vehicle.isEnteringWorld (Runtime property descriptor)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.onLeaveWorld (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.onDestroy (Runtime class dictionary)
- cgf_components.audition_component_2d.Vehicle - **DECLARES_METHOD** -> cgf_components.audition_component_2d.Vehicle.getOptionalDevices (Runtime class dictionary)