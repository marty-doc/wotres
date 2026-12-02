# cgf_components.vehicle_components.avatar_attached_vehicle_watcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.vehicle_components.avatar_attached_vehicle_watcher
- **Objects:** 174
- **Updated:** 2026-12-02 10:57:56

## Objects

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/vehicle_components/avatar_attached_vehicle_watcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ActiveForTypes", 
    "AvatarAttachedVehicleWatcherComponent", 
    "AvatarAttachedVehicleWatcherSystem", 
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "EventsSubscriber", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "Vehicle", 
    "_logger", 
    "absolute_import", 
    "enum", 
    "logging", 
    "partial", 
    "registerComponent", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ActiveForTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ENEMIES", 
    "OTHERS", 
    "SELF", 
    "TEAMMATES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ActiveForTypes._member_type_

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
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ActiveForTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "activeFor", 
    "category", 
    "clear", 
    "destroy", 
    "domain", 
    "editorTitle", 
    "subscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Reactions", 
    "VehicleAccess", 
    "WatcherActivated", 
    "WatcherDeactivated", 
    "WatcherRemoved", 
    "_activate", 
    "_deactivate", 
    "_onActivated", 
    "_shouldBeActive", 
    "_updateHierarchy", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._onActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, component, vehAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._shouldBeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (attachedVehicle, currentVehicle, activeFor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._updateHierarchy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, vehGO, activeFor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber.addCallbackOnUnsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber"
}

**Additional Topics:** Events and Handlers

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber.subscribeToContextEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate, *contextIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber.subscribeToEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber.unsubscribeFromAllEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.IS_CGF_DUMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Timers and Scheduling

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Timers and Scheduling

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.partial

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_components.avatar_attached_vehicle_watcher.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent.clear (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent.subscribe (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherComponent.destroy (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.index (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.name (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher - **IMPORTS** -> logging (Runtime module namespace reference)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._shouldBeActive (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._activate (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem.update (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._onActivated (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._deactivate (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.AvatarAttachedVehicleWatcherSystem._updateHierarchy (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher - **IMPORTS** -> enum (Runtime module namespace reference)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher - **IMPORTS** -> typing (Runtime module namespace reference)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_remoteCamera (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.show (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.stopGUIVisual (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.hasSpeedometer (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showDamageFromShot (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.resetProperties (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_dotEffect (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getMasterVehID (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.speedInfo (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showSplashHitEffect (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onExtraHitted (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_health (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_enhancements (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.startGUIVisual (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getSpeed (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_engineMode (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getStunInfo (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isPlayerTeam (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.reload (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_publicInfo (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_perks (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_vehPostProgression (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showRammingEffect (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isMainMultiGun (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_damageStickers (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.collideSegmentExt (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onVehiclePickup (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.label (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getDescr (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_setupsIndexes (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.twinGunIndexes (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_setups (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.addModel (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onStaticCollision (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getVseContextInstance (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_stunInfo (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.respawnVehicle (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_burnoutLevel (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_disabledSwitches (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isCrewActive (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_wheelsScroll (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.turnoffThrottle (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isTurretDetached (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getMatinfo (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getAimParams (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getExtraHitPoint (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onEnterWorld (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.maxHealth (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isStrafing (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.delModel (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getServerGunAngles (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.hasMovingFlags (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isAlive (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.stopVisual (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.removeCameraCollider (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.showShooting (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.startVisual (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.dualGunIndex (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onArenaDestroyed (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onPushed (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isOnFire (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_steeringAngles (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onHealthChanged (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.updateStunInfo (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_siegeState (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.addCameraCollider (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getGunBurstParams (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isScout (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.activeGunIndexes (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isWheeledTech (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.typeCompDescr (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_isHidden (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_wheelsState (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.refreshNationalVoice (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.events (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.updateLaserSight (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.removeEdge (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getBounds (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.battleModifiers (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.drawEdge (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_PROPERTY** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.isEnteringWorld (Runtime property descriptor)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onLeaveWorld (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.onDestroy (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.Vehicle.getOptionalDevices (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ActiveForTypes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ActiveForTypes - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.ActiveForTypes._member_type_ (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber - **DECLARES_METHOD** -> cgf_components.vehicle_components.avatar_attached_vehicle_watcher.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)