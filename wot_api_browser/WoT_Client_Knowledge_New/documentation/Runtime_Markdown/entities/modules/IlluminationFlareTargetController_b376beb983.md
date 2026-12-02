# IlluminationFlareTargetController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/IlluminationFlareTargetController
- **Objects:** 76
- **Updated:** 2026-12-02 10:56:54

## Objects

### IlluminationFlareTargetController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/IlluminationFlareTargetController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "FEEDBACK_EVENT_ID", 
    "IBattleSessionProvider", 
    "IlluminationFlareTargetController", 
    "LOG_CURRENT_EXCEPTION", 
    "VEHICLE_VIEW_STATE", 
    "VehicleDynamicComponent", 
    "absolute_import", 
    "descriptor", 
    "events", 
    "g_eventBus"
  ]
}

**Additional Topics:** Equipment and Consumables

### IlluminationFlareTargetController.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### IlluminationFlareTargetController.FEEDBACK_EVENT_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### IlluminationFlareTargetController.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### IlluminationFlareTargetController.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### IlluminationFlareTargetController.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### IlluminationFlareTargetController.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### IlluminationFlareTargetController.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### IlluminationFlareTargetController.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### IlluminationFlareTargetController.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### IlluminationFlareTargetController.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### IlluminationFlareTargetController.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### IlluminationFlareTargetController.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### IlluminationFlareTargetController.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### IlluminationFlareTargetController.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### IlluminationFlareTargetController.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### IlluminationFlareTargetController.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### IlluminationFlareTargetController.IlluminationFlareTargetController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_IlluminationFlareTargetController__onMarkersManagerMarkersCreated", 
    "_IlluminationFlareTargetController__onVehicleControlling", 
    "_IlluminationFlareTargetController__update", 
    "onDestroy", 
    "session", 
    "set_spottedMarker"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### IlluminationFlareTargetController.IlluminationFlareTargetController._IlluminationFlareTargetController__onMarkersManagerMarkersCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IlluminationFlareTargetController"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### IlluminationFlareTargetController.IlluminationFlareTargetController._IlluminationFlareTargetController__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IlluminationFlareTargetController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### IlluminationFlareTargetController.IlluminationFlareTargetController._IlluminationFlareTargetController__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IlluminationFlareTargetController"
}

**Additional Topics:** Equipment and Consumables

### IlluminationFlareTargetController.IlluminationFlareTargetController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IlluminationFlareTargetController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### IlluminationFlareTargetController.IlluminationFlareTargetController.set_spottedMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.IlluminationFlareTargetController"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Battle Interface and HUD

### IlluminationFlareTargetController.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### IlluminationFlareTargetController.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "APPEARANCE_READY_STATE", 
    "EVENTS_PROPERTY_NAME", 
    "_VehicleDynamicComponent__appearanceReadyState", 
    "_VehicleDynamicComponent__initComponentAppearance", 
    "_VehicleDynamicComponent__initComponentAvatar", 
    "_VehicleDynamicComponent__isAppearanceReady", 
    "_VehicleDynamicComponent__isAvatarReady", 
    "_VehicleDynamicComponent__onAvatarReady", 
    "_VehicleDynamicComponent__processAppearanceReady", 
    "_collectComponentParams", 
    "_initComponent", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "_updateComponentAppearance", 
    "_updateComponentAvatar", 
    "isAppearanceReady", 
    "isComponentDestroyed", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "lifeCycleEvents", 
    "onAppearanceComponentsReady", 
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onDestroy", 
    "onLeaveWorld", 
    "onSiegeStateUpdated"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "events_handler.EventsQuery", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### IlluminationFlareTargetController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

### IlluminationFlareTargetController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IlluminationFlareTargetController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### IlluminationFlareTargetController.descriptor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (class_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

## Relationships

- IlluminationFlareTargetController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- IlluminationFlareTargetController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- IlluminationFlareTargetController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- IlluminationFlareTargetController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- IlluminationFlareTargetController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> IlluminationFlareTargetController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- IlluminationFlareTargetController.VehicleDynamicComponent - **DECLARES_METHOD** -> IlluminationFlareTargetController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- IlluminationFlareTargetController.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- IlluminationFlareTargetController.IlluminationFlareTargetController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- IlluminationFlareTargetController.IlluminationFlareTargetController - **DECLARES_METHOD** -> IlluminationFlareTargetController.IlluminationFlareTargetController.set_spottedMarker (Runtime class dictionary)
- IlluminationFlareTargetController.IlluminationFlareTargetController - **DECLARES_METHOD** -> IlluminationFlareTargetController.IlluminationFlareTargetController._IlluminationFlareTargetController__onVehicleControlling (Runtime class dictionary)
- IlluminationFlareTargetController.IlluminationFlareTargetController - **DECLARES_METHOD** -> IlluminationFlareTargetController.IlluminationFlareTargetController.onDestroy (Runtime class dictionary)
- IlluminationFlareTargetController.IlluminationFlareTargetController - **DECLARES_METHOD** -> IlluminationFlareTargetController.IlluminationFlareTargetController._IlluminationFlareTargetController__onMarkersManagerMarkersCreated (Runtime class dictionary)
- IlluminationFlareTargetController.IlluminationFlareTargetController - **DECLARES_METHOD** -> IlluminationFlareTargetController.IlluminationFlareTargetController._IlluminationFlareTargetController__update (Runtime class dictionary)
- IlluminationFlareTargetController.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- IlluminationFlareTargetController.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- IlluminationFlareTargetController.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_PROPERTY** -> IlluminationFlareTargetController.IBattleSessionProvider.dynamic (Runtime property descriptor)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_PROPERTY** -> IlluminationFlareTargetController.IBattleSessionProvider.battleCache (Runtime property descriptor)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_PROPERTY** -> IlluminationFlareTargetController.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.start (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.exit (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_PROPERTY** -> IlluminationFlareTargetController.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.stop (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_PROPERTY** -> IlluminationFlareTargetController.IBattleSessionProvider.shared (Runtime property descriptor)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_PROPERTY** -> IlluminationFlareTargetController.IBattleSessionProvider.invitations (Runtime property descriptor)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.getCtx (Runtime class dictionary)
- IlluminationFlareTargetController.IBattleSessionProvider - **DECLARES_METHOD** -> IlluminationFlareTargetController.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- IlluminationFlareTargetController - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)