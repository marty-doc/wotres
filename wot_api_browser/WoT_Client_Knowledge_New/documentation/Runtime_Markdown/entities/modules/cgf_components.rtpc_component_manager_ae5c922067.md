# cgf_components.rtpc_component_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.rtpc_component_manager
- **Objects:** 196
- **Updated:** 2026-12-02 10:57:55

## Objects

### cgf_components.rtpc_component_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/rtpc_component_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CGF", 
    "IBattleSessionProvider", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "RTPCComponent", 
    "RTPCComponentSystem", 
    "RTPCSourceType", 
    "RemainingAmmoClipPercentGetter", 
    "Vehicle", 
    "absolute_import", 
    "dependency", 
    "getVehicleEntityByVehicleGameObject", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### cgf_components.rtpc_component_manager.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### cgf_components.rtpc_component_manager.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### cgf_components.rtpc_component_manager.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### cgf_components.rtpc_component_manager.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### cgf_components.rtpc_component_manager.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### cgf_components.rtpc_component_manager.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### cgf_components.rtpc_component_manager.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### cgf_components.rtpc_component_manager.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IS_CGF_DUMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.RTPCComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getRTPCs", 
    "setRTPC", 
    "setRTPCsBySourceType", 
    "trySetRTPC"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.RTPCComponent.getRTPCs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getRTPCs(self: Sound.RTPCComponent) -> Dict[unicode, BW::RTPCComponent::RTPC]

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.RTPCComponent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.rtpc_component_manager.RTPCComponent.setRTPC

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRTPC(self: Sound.RTPCComponent, arg0: unicode, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.RTPCComponent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.rtpc_component_manager.RTPCComponent.setRTPCsBySourceType

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRTPCsBySourceType(self: Sound.RTPCComponent, arg0: BW::RTPCComponent::RTPCSourceType, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.RTPCComponent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.RTPCComponent.trySetRTPC

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

trySetRTPC(self: Sound.RTPCComponent, arg0: unicode, arg1: float) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.RTPCComponent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.rtpc_component_manager.RTPCComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "RTCPActivated", 
    "RTCPDeactivated", 
    "RTCPIterate", 
    "Reactions", 
    "VehicleAccess", 
    "_RTPCComponentSystem__sessionProvider", 
    "getVehicleComponentForRTPC", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.rtpc_component_manager.RTPCComponentSystem.getVehicleComponentForRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rtpcGameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.RTPCComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### cgf_components.rtpc_component_manager.RTPCComponentSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.RTPCComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.rtpc_component_manager.RTPCComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.RTPCComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.rtpc_component_manager.RTPCSourceType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  DISTANCE_TO_CANNON

  VALUE

  REMAINING_AMMO_CLIP_PERCENT

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DISTANCE_TO_CANNON", 
    "REMAINING_AMMO_CLIP_PERCENT", 
    "VALUE", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.RTPCSourceType.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

(self: handle) -> str

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.RTPCSourceType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.RemainingAmmoClipPercentGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.Vehicle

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

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling, Vehicles

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Timers and Scheduling

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### cgf_components.rtpc_component_manager.Vehicle.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.rtpc_component_manager.Vehicle.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.rtpc_component_manager.Vehicle.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.rtpc_component_manager.Vehicle.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### cgf_components.rtpc_component_manager.Vehicle.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.Vehicle.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Timers and Scheduling

### cgf_components.rtpc_component_manager.Vehicle.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.rtpc_component_manager.Vehicle.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.rtpc_component_manager.Vehicle.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.Vehicle.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.rtpc_component_manager.Vehicle.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.rtpc_component_manager.Vehicle.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.Vehicle.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.rtpc_component_manager.getVehicleEntityByVehicleGameObject

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleGameObject)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- cgf_components.rtpc_component_manager.RemainingAmmoClipPercentGetter - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.rtpc_component_manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- cgf_components.rtpc_component_manager - **IMPORTS** -> typing (Runtime module namespace reference)
- cgf_components.rtpc_component_manager.RTPCSourceType - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- cgf_components.rtpc_component_manager.RTPCSourceType - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.RTPCSourceType.name (Runtime property descriptor)
- cgf_components.rtpc_component_manager - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.rtpc_component_manager.Vehicle - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- cgf_components.rtpc_component_manager.Vehicle - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- cgf_components.rtpc_component_manager.Vehicle - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_remoteCamera (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.show (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.stopGUIVisual (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.hasSpeedometer (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.showDamageFromShot (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.resetProperties (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_dotEffect (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.getMasterVehID (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.speedInfo (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.showSplashHitEffect (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.onExtraHitted (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_health (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_enhancements (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.showCollisionEffect (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.startGUIVisual (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.getSpeed (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_engineMode (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.getStunInfo (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.isPlayerTeam (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.reload (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_publicInfo (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_perks (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_vehPostProgression (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.showRammingEffect (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.isMainMultiGun (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_damageStickers (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.collideSegmentExt (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.onVehiclePickup (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.label (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.getDescr (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_setupsIndexes (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.twinGunIndexes (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_setups (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.addModel (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.onStaticCollision (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.getVseContextInstance (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_stunInfo (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.respawnVehicle (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_burnoutLevel (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_disabledSwitches (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_isCrewActive (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_wheelsScroll (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.turnoffThrottle (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.isTurretDetached (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.getMatinfo (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.getAimParams (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.getExtraHitPoint (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.onEnterWorld (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.maxHealth (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_isStrafing (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.delModel (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.getServerGunAngles (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.hasMovingFlags (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.isAlive (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.stopVisual (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.removeCameraCollider (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.showShooting (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.startVisual (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.dualGunIndex (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.onArenaDestroyed (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.onPushed (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.isOnFire (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_steeringAngles (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.onHealthChanged (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.updateStunInfo (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_siegeState (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.addCameraCollider (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.getGunBurstParams (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.isScout (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.activeGunIndexes (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.isWheeledTech (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.typeCompDescr (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_isHidden (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_wheelsState (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.refreshNationalVoice (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.events (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.updateLaserSight (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.removeEdge (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.getBounds (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.battleModifiers (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.drawEdge (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.Vehicle.isEnteringWorld (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.onLeaveWorld (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.onDestroy (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.Vehicle.getOptionalDevices (Runtime class dictionary)
- cgf_components.rtpc_component_manager.RTPCComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.rtpc_component_manager.RTPCComponentSystem - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.RTPCComponentSystem.getVehicleComponentForRTPC (Runtime class dictionary)
- cgf_components.rtpc_component_manager.RTPCComponentSystem - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.RTPCComponentSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.rtpc_component_manager.RTPCComponentSystem - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.RTPCComponentSystem.update (Runtime class dictionary)
- cgf_components.rtpc_component_manager.RTPCComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.rtpc_component_manager.RTPCComponent - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.RTPCComponent.setRTPC (Runtime class dictionary)
- cgf_components.rtpc_component_manager.RTPCComponent - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.RTPCComponent.setRTPCsBySourceType (Runtime class dictionary)
- cgf_components.rtpc_component_manager.RTPCComponent - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.RTPCComponent.getRTPCs (Runtime class dictionary)
- cgf_components.rtpc_component_manager.RTPCComponent - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.RTPCComponent.trySetRTPC (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.dynamic (Runtime property descriptor)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.battleCache (Runtime property descriptor)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.start (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.exit (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.stop (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.shared (Runtime property descriptor)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.invitations (Runtime property descriptor)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.getCtx (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.rtpc_component_manager.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)