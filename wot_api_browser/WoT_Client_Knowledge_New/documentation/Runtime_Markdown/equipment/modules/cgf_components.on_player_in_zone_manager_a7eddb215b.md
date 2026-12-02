# cgf_components.on_player_in_zone_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/cgf_components.on_player_in_zone_manager
- **Objects:** 204
- **Updated:** 2026-12-02 10:57:54

## Objects

### cgf_components.on_player_in_zone_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/on_player_in_zone_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AreaTriggerComponent", 
    "BigWorld", 
    "CGF", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "List", 
    "Math", 
    "OnPlayerInZoneComponent", 
    "OnPlayerInZoneSystem", 
    "Optional", 
    "OrderedDict", 
    "Vehicle", 
    "_ActivePrefabInfo", 
    "_isAvatarReady", 
    "absolute_import", 
    "defaultdict", 
    "g_playerEvents", 
    "isPlayerAvatar", 
    "namedtuple", 
    "partial"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.AreaTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addEnterReaction", 
    "addExitReaction", 
    "addFilter", 
    "getObjectsInProximity", 
    "removeEnterReaction", 
    "removeExitReaction"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.AreaTriggerComponent.addEnterReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addEnterReaction(self: Triggers.AreaTriggerComponent, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.AreaTriggerComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.AreaTriggerComponent.addExitReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addExitReaction(self: Triggers.AreaTriggerComponent, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.AreaTriggerComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.AreaTriggerComponent.addFilter

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addFilter(self: Triggers.AreaTriggerComponent, filter: BW::ScriptObject, dynamic: bool = False) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.AreaTriggerComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.AreaTriggerComponent.getObjectsInProximity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.AreaTriggerComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.AreaTriggerComponent.removeEnterReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeEnterReaction(self: Triggers.AreaTriggerComponent, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.AreaTriggerComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.AreaTriggerComponent.removeExitReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeExitReaction(self: Triggers.AreaTriggerComponent, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.AreaTriggerComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.IS_CGF_DUMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.List"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "enterReactionID", 
    "exitReactionID", 
    "prefabPath"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent.enterReactionID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent.exitReactionID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent.prefabPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent"
}

**Additional Topics:** Entities and Components, File System and Packages, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "PlayerZoneAccess", 
    "PlayerZoneActivated", 
    "PlayerZoneDeactivated", 
    "Reactions", 
    "VehicleAccess", 
    "_OnPlayerInZoneSystem__onAvatarReady", 
    "_OnPlayerInZoneSystem__onAvatarVehicleChanged", 
    "_OnPlayerInZoneSystem__onEnterReaction", 
    "_OnPlayerInZoneSystem__onExitReaction", 
    "_OnPlayerInZoneSystem__onPrefabLoaded", 
    "_OnPlayerInZoneSystem__onVehicleLeaveWorld", 
    "_OnPlayerInZoneSystem__removeActivePrefab", 
    "_OnPlayerInZoneSystem__updatePlayerPrefab", 
    "onAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onAvatarVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onEnterReaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, who, where)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onExitReaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, who, where)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onPrefabLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, prefabPath, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onVehicleLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__removeActivePrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__updatePlayerPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.onAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, trigger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.onRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, trigger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Platform and System Integration

### cgf_components.on_player_in_zone_manager.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.OrderedDict"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle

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

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Timers and Scheduling

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Turrets and Guns

### cgf_components.on_player_in_zone_manager.Vehicle.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

### cgf_components.on_player_in_zone_manager.Vehicle.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Turrets and Guns

### cgf_components.on_player_in_zone_manager.Vehicle.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Turrets and Guns

### cgf_components.on_player_in_zone_manager.Vehicle.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Turrets and Guns

### cgf_components.on_player_in_zone_manager.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Controls and Input

### cgf_components.on_player_in_zone_manager.Vehicle.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### cgf_components.on_player_in_zone_manager.Vehicle.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### cgf_components.on_player_in_zone_manager.Vehicle.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, User Interface

### cgf_components.on_player_in_zone_manager.Vehicle.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Progression and Economy

### cgf_components.on_player_in_zone_manager.Vehicle.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, User Interface

### cgf_components.on_player_in_zone_manager.Vehicle.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.Vehicle.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager.Vehicle.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### cgf_components.on_player_in_zone_manager._ActivePrefabInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ActivePrefabInfo(vehicleId, prefabPath, prefabGO)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "prefabGO", 
    "prefabPath", 
    "vehicleId"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicles, Entities and Components, File System and Packages, User Interface

### cgf_components.on_player_in_zone_manager._ActivePrefabInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager._ActivePrefabInfo"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager._ActivePrefabInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ActivePrefabInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager._ActivePrefabInfo"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager._ActivePrefabInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ActivePrefabInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager._ActivePrefabInfo"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager._ActivePrefabInfo.prefabGO

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager._ActivePrefabInfo"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager._ActivePrefabInfo.prefabPath

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager._ActivePrefabInfo"
}

**Additional Topics:** Entities and Components, File System and Packages, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager._ActivePrefabInfo.vehicleId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_player_in_zone_manager._ActivePrefabInfo"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager._isAvatarReady

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_player_in_zone_manager.defaultdict"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### cgf_components.on_player_in_zone_manager.partial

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

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

## Relationships

- cgf_components.on_player_in_zone_manager.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.defaultdict - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.defaultdict.copy (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.OrderedDict - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OrderedDict.keys (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OrderedDict.iteritems (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OrderedDict.update (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OrderedDict.pop (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OrderedDict.move_to_end (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OrderedDict.popitem (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OrderedDict.copy (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OrderedDict.iterkeys (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OrderedDict.fromkeys (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OrderedDict.setdefault (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OrderedDict.items (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OrderedDict.clear (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OrderedDict.values (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OrderedDict - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OrderedDict.itervalues (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.List - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.List._gorg (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.Vehicle - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.Vehicle - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_remoteCamera (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.show (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.stopGUIVisual (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.hasSpeedometer (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.showDamageFromShot (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.resetProperties (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_dotEffect (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.getMasterVehID (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.speedInfo (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.showSplashHitEffect (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.onExtraHitted (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_health (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_enhancements (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.showCollisionEffect (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.startGUIVisual (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.getSpeed (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_engineMode (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.getStunInfo (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.isPlayerTeam (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.reload (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_publicInfo (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_perks (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_vehPostProgression (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.showRammingEffect (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.isMainMultiGun (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_damageStickers (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.collideSegmentExt (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.onVehiclePickup (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.label (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.getDescr (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_setupsIndexes (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.twinGunIndexes (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_setups (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.addModel (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.onStaticCollision (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.getVseContextInstance (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_stunInfo (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.respawnVehicle (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_burnoutLevel (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_disabledSwitches (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_isCrewActive (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_wheelsScroll (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.turnoffThrottle (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.isTurretDetached (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.getMatinfo (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.getAimParams (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.getExtraHitPoint (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.onEnterWorld (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.maxHealth (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_isStrafing (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.delModel (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.getServerGunAngles (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.hasMovingFlags (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.isAlive (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.stopVisual (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.removeCameraCollider (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.showShooting (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.startVisual (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.dualGunIndex (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.onArenaDestroyed (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.onPushed (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.isOnFire (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_steeringAngles (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.onHealthChanged (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.updateStunInfo (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_siegeState (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.addCameraCollider (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.getGunBurstParams (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.isScout (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.activeGunIndexes (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.isWheeledTech (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.typeCompDescr (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_isHidden (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_wheelsState (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.refreshNationalVoice (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.events (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.updateLaserSight (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.removeEdge (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.getBounds (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.battleModifiers (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.drawEdge (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.Vehicle.isEnteringWorld (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.onLeaveWorld (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.onDestroy (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.Vehicle.getOptionalDevices (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.AreaTriggerComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.AreaTriggerComponent - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.AreaTriggerComponent.removeExitReaction (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.AreaTriggerComponent - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.AreaTriggerComponent.getObjectsInProximity (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.AreaTriggerComponent - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.AreaTriggerComponent.addFilter (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.AreaTriggerComponent - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.AreaTriggerComponent.removeEnterReaction (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.AreaTriggerComponent - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.AreaTriggerComponent.addEnterReaction (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.AreaTriggerComponent - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.AreaTriggerComponent.addExitReaction (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.on_player_in_zone_manager.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager - **IMPORTS** -> Math (Runtime module namespace reference)
- cgf_components.on_player_in_zone_manager._ActivePrefabInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager._ActivePrefabInfo - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager._ActivePrefabInfo.prefabPath (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager._ActivePrefabInfo - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager._ActivePrefabInfo.vehicleId (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager._ActivePrefabInfo - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager._ActivePrefabInfo._make (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager._ActivePrefabInfo - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager._ActivePrefabInfo._replace (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager._ActivePrefabInfo - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager._ActivePrefabInfo._asdict (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager._ActivePrefabInfo - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager._ActivePrefabInfo.prefabGO (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent.prefabPath (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent.enterReactionID (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent - **DECLARES_PROPERTY** -> cgf_components.on_player_in_zone_manager.OnPlayerInZoneComponent.exitReactionID (Runtime property descriptor)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onPrefabLoaded (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.update (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onVehicleLeaveWorld (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__removeActivePrefab (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.onRemoved (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onExitReaction (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onEnterReaction (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onAvatarVehicleChanged (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__onAvatarReady (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem.onAdded (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem - **DECLARES_METHOD** -> cgf_components.on_player_in_zone_manager.OnPlayerInZoneSystem._OnPlayerInZoneSystem__updatePlayerPrefab (Runtime class dictionary)
- cgf_components.on_player_in_zone_manager - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- cgf_components.on_player_in_zone_manager - **IMPORTS** -> BigWorld (Runtime module namespace reference)