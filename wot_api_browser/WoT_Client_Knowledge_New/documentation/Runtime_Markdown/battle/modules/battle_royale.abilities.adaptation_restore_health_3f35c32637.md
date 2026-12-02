# battle_royale.abilities.adaptation_restore_health

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.abilities.adaptation_restore_health
- **Objects:** 191
- **Updated:** 2026-12-02 10:57:32

## Objects

### battle_royale.abilities.adaptation_restore_health

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/abilities/adaptation_restore_health.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AdaptationHealthRestoreAbilityPart", 
    "AdaptationHealthRestoreEffectArea", 
    "AdaptationHealthRestoreEffectSystem", 
    "BattleRoyaleAbilities", 
    "BattleRoyaleEquipments", 
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "GenericComponents", 
    "IS_CLIENT", 
    "ResourceLoaded", 
    "Triggers", 
    "UpgradeInProgressComponent", 
    "Vehicle", 
    "VehicleAdaptationHealthRestoreComponent", 
    "_ROOT_NODE_NAME", 
    "_START_ANIMATION_THRESHOLD", 
    "_logger", 
    "absolute_import", 
    "loadAppearancePrefab", 
    "logging", 
    "partial", 
    "registerComponent", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreAbilityPart

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "cycleAnimation", 
    "domain", 
    "editorTitle", 
    "endAnimation", 
    "startAnimation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "teamMateRestoringRadius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "HealthRestoreCreated", 
    "Reactions", 
    "RemoveDelayedAccess", 
    "ResourceActivated", 
    "RestoreAbilityPartAccess", 
    "TransformAccess", 
    "UpdateProgressDeactivated", 
    "VehicleAccess", 
    "VehicleAdaptationAccess", 
    "VehicleAdaptationActivated", 
    "VehicleAdaptationDeactivated", 
    "calculateEquipmentTime", 
    "createParts", 
    "findEffectRoots", 
    "findEquipComp", 
    "getChildren", 
    "getEquipment", 
    "getVehicleAppearance", 
    "hideHealthGlowEffect", 
    "inBattleUpgradeCompleted", 
    "initializeEffect", 
    "iterParts", 
    "loadPostEffect", 
    "onBWComponentAdded", 
    "onResourcesLoaded", 
    "onResourcesLoadedAdded", 
    "scheduleDestroy", 
    "showHealthGlowEffect", 
    "spawnCycleAnimation", 
    "spawnEffect", 
    "spawnEndAnimation", 
    "spawnStartAnimation", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.calculateEquipmentTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bwComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, Visual Effects, Platform and System Integration

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.createParts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, appearance, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.findEffectRoots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.findEquipComp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, vehicleAdaptationAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.getChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.getEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, Visual Effects, Platform and System Integration

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.getVehicleAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (gameObject, vehicleAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Vehicles, Vehicle Customization, Damage and Destruction, Visual Effects

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.hideHealthGlowEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bwComponent, entityGameObject, restoreAbilityAccess, transformAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.inBattleUpgradeCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, vehicleAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.initializeEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectGO, effectComponent, vehicleAdaptationAccess, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.iterParts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectRoot, restoreAbilityAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.loadPostEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, postEffectTarget, transformAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.onBWComponentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, vehicleAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.onResourcesLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleAdaptationAccess, effectGO, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Resources and Configuration, Damage and Destruction, Visual Effects, Equipment and Consumables

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.onResourcesLoadedAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource, effectRoot, restoreAbilityAccess, vehicleAdaptationAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Resources and Configuration, Damage and Destruction, Visual Effects, Equipment and Consumables

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.scheduleDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectRoot, duration, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Visual Effects, Equipment and Consumables

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.showHealthGlowEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, vehicleAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.spawnCycleAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partComponent, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Animation, Damage and Destruction, Visual Effects, Equipment and Consumables

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.spawnEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.spawnEndAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partComponent, gameObject, effectRoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Animation, Damage and Destruction, Visual Effects, Equipment and Consumables

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.spawnStartAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partComponent, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Animation, Damage and Destruction, Visual Effects, Equipment and Consumables

### battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.adaptation_restore_health.BattleRoyaleEquipments

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.adaptation_restore_health.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.ComponentProperty"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.adaptation_restore_health.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.ComponentProperty"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.adaptation_restore_health.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.ComponentProperty"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.adaptation_restore_health.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.ComponentProperty"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.adaptation_restore_health.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.ComponentProperty"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.adaptation_restore_health.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.ResourceLoaded

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Resources and Configuration, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.UpgradeInProgressComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.adaptation_restore_health.Vehicle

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

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Timers and Scheduling

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Entities and Components, Equipment and Consumables

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Timers and Scheduling

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Camera and View, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.adaptation_restore_health.Vehicle.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Camera and View, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Turrets and Guns

### battle_royale.abilities.adaptation_restore_health.Vehicle.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.adaptation_restore_health.Vehicle.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.adaptation_restore_health.Vehicle.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Turrets and Guns

### battle_royale.abilities.adaptation_restore_health.Vehicle.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Turrets and Guns

### battle_royale.abilities.adaptation_restore_health.Vehicle.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Turrets and Guns

### battle_royale.abilities.adaptation_restore_health.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Controls and Input

### battle_royale.abilities.adaptation_restore_health.Vehicle.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.adaptation_restore_health.Vehicle.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.adaptation_restore_health.Vehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Camera and View, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Timers and Scheduling

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Events and Handlers

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Progression and Economy, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.Vehicle.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.Vehicle.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.adaptation_restore_health.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, Vehicles

### battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_VehicleAdaptationHealthRestoreComponent__MARKER_ID", 
    "_VehicleAdaptationHealthRestoreComponent__TIMER_VIEW_ID", 
    "_getDuration", 
    "_onAvatarReady", 
    "getEquipment", 
    "set_restoreHealth"
  ], 
  "bases": [
    "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent._getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent.getEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, Entities and Components, User Interface

### battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent.set_restoreHealth

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.adaptation_restore_health._ROOT_NODE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

AdaptationHealthRestoreAbility

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases, XML and Game Configuration

### battle_royale.abilities.adaptation_restore_health._START_ANIMATION_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Animation, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health._logger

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

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Logging and Diagnostics, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.loadAppearancePrefab

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.partial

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

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Store and Purchases

### battle_royale.abilities.adaptation_restore_health.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- battle_royale.abilities.adaptation_restore_health.BattleRoyaleEquipments - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.hideHealthGlowEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.calculateEquipmentTime (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.getChildren (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.spawnEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.initializeEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.loadPostEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.spawnStartAnimation (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.onResourcesLoadedAdded (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.getVehicleAppearance (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.iterParts (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.inBattleUpgradeCompleted (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.onResourcesLoaded (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.findEffectRoots (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.findEquipComp (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.update (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.spawnEndAnimation (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.getEquipment (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.spawnCycleAnimation (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.scheduleDestroy (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.onBWComponentAdded (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.createParts (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectSystem.showHealthGlowEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health - **IMPORTS** -> Triggers (Runtime module namespace reference)
- battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent - **INHERITS** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent._onAvatarReady (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent.set_restoreHealth (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent._getDuration (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.VehicleAdaptationHealthRestoreComponent.getEquipment (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- battle_royale.abilities.adaptation_restore_health.UpgradeInProgressComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_remoteCamera (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.show (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.stopGUIVisual (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.hasSpeedometer (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.showDamageFromShot (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.resetProperties (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_dotEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.getMasterVehID (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.speedInfo (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.showSplashHitEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.onExtraHitted (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_health (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_enhancements (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.showCollisionEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.startGUIVisual (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.getSpeed (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_engineMode (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.getStunInfo (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.isPlayerTeam (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.reload (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_publicInfo (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_perks (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_vehPostProgression (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.showRammingEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.isMainMultiGun (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_damageStickers (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.collideSegmentExt (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.onVehiclePickup (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.label (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.getDescr (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_setupsIndexes (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.twinGunIndexes (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_setups (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.addModel (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.onStaticCollision (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.getVseContextInstance (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_stunInfo (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.respawnVehicle (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_burnoutLevel (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_disabledSwitches (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_isCrewActive (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_wheelsScroll (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.turnoffThrottle (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.isTurretDetached (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.getMatinfo (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.getAimParams (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.getExtraHitPoint (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.onEnterWorld (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.maxHealth (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_isStrafing (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.delModel (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.getServerGunAngles (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.hasMovingFlags (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.isAlive (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.stopVisual (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.removeCameraCollider (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.showShooting (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.startVisual (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.dualGunIndex (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.onArenaDestroyed (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.onPushed (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.isOnFire (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_steeringAngles (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.onHealthChanged (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.updateStunInfo (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_siegeState (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.addCameraCollider (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.getGunBurstParams (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.isScout (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.activeGunIndexes (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.isWheeledTech (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.typeCompDescr (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_isHidden (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_wheelsState (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.refreshNationalVoice (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.events (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.updateLaserSight (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.removeEdge (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.getBounds (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.battleModifiers (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.drawEdge (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.Vehicle.isEnteringWorld (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.onLeaveWorld (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.onDestroy (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.Vehicle - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.Vehicle.getOptionalDevices (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreAbilityPart - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.ResourceLoaded - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.abilities.adaptation_restore_health.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.ComponentProperty.index (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.ComponentProperty.name (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.ComponentProperty - **DECLARES_METHOD** -> battle_royale.abilities.adaptation_restore_health.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.abilities.adaptation_restore_health.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.adaptation_restore_health.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.abilities.adaptation_restore_health.AdaptationHealthRestoreEffectArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.adaptation_restore_health - **IMPORTS** -> CGF (Runtime module namespace reference)
- battle_royale.abilities.adaptation_restore_health - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.abilities.adaptation_restore_health - **IMPORTS** -> BattleRoyaleAbilities (Runtime module namespace reference)
- battle_royale.abilities.adaptation_restore_health - **IMPORTS** -> typing (Runtime module namespace reference)
- battle_royale.abilities.adaptation_restore_health - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- battle_royale.abilities.adaptation_restore_health - **IMPORTS** -> BigWorld (Runtime module namespace reference)