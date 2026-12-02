# view_state_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/view_state_component
- **Objects:** 93
- **Updated:** 2026-12-02 11:23:31

## Objects

### view_state_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/view_state_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "BuffDisplayedState", 
    "DynamicScriptComponent", 
    "EVENT_BUS_SCOPE", 
    "FEEDBACK_EVENT_ID", 
    "IBattleSessionProvider", 
    "MarkersManagerEvent", 
    "VEHICLE_VIEW_STATE", 
    "ViewStateComponent", 
    "ViewStateComponentAdaptor", 
    "ViewStateUpdater", 
    "_AggressiveDetectionStateUpdater", 
    "_AllySupportStateUpdater", 
    "_AoeHealStateUpdater", 
    "_AoeInspireStateUpdater", 
    "_BerserkStateUpdater", 
    "_ConcentrationStateUpdater", 
    "_FastRechargeStateUpdater", 
    "_HunterStateUpdater", 
    "_JuggernautStateUpdater", 
    "_MarchStateUpdater", 
    "_RiskyAttackBuffStateUpdater", 
    "_RiskyAttackHealStateUpdater", 
    "_SniperStateUpdater", 
    "_SureShotStateUpdater", 
    "_VIEW_STATE_UPDATERS", 
    "_viewStateUpdaterFactory", 
    "absolute_import", 
    "cached_property", 
    "dependency", 
    "g_eventBus", 
    "getTimeInterval", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.BuffDisplayedState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "BERSERK", 
    "CONCENTRATION", 
    "EMPTY", 
    "FAST_RECHARGE", 
    "HUNTER", 
    "JUGGERNAUT", 
    "MARCH", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SNIPER", 
    "SURE_SHOT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.BuffDisplayedState._member_type_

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
  "owner_class": "view_state_component.BuffDisplayedState"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### view_state_component.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.DynamicScriptComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.DynamicScriptComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.DynamicScriptComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.DynamicScriptComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.DynamicScriptComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.DynamicScriptComponent"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables

### view_state_component.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.DynamicScriptComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.DynamicScriptComponent"
}

**Additional Topics:** User Interface, BigWorld Engine, Equipment and Consumables

### view_state_component.EVENT_BUS_SCOPE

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

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### view_state_component.FEEDBACK_EVENT_ID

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

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### view_state_component.IBattleSessionProvider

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

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables

### view_state_component.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Damage and Destruction, Equipment and Consumables

### view_state_component.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables

### view_state_component.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables

### view_state_component.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Social Features and Communication

### view_state_component.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Controls and Input

### view_state_component.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Security and Validation

### view_state_component.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Replays and Battle Recording

### view_state_component.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Equipment and Consumables

### view_state_component.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Equipment and Consumables

### view_state_component.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### view_state_component.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Damage and Destruction, Equipment and Consumables

### view_state_component.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### view_state_component.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### view_state_component.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### view_state_component.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### view_state_component.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### view_state_component.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Visual Effects, Equipment and Consumables

### view_state_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Ballistics and Shells, Battle Logic, Equipment and Consumables

### view_state_component.MarkersManagerEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "MARKERS_CREATED", 
    "getMarkersManager"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### view_state_component.MarkersManagerEvent.getMarkersManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.MarkersManagerEvent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### view_state_component.VEHICLE_VIEW_STATE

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

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### view_state_component.ViewStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_invalidateViewState", 
    "_onAvatarReady", 
    "onDestroy", 
    "set_isActive", 
    "set_timeInterval"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.ViewStateComponent._invalidateViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.ViewStateComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Security and Validation

### view_state_component.ViewStateComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.ViewStateComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.ViewStateComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.ViewStateComponent"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables

### view_state_component.ViewStateComponent.set_isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.ViewStateComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.ViewStateComponent.set_timeInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.ViewStateComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.ViewStateComponentAdaptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ViewStateComponentAdaptor__invalidateViewState", 
    "destroy", 
    "entity", 
    "isActive", 
    "isSourceVehicle", 
    "timeInterval", 
    "updateState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.ViewStateComponentAdaptor._ViewStateComponentAdaptor__invalidateViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.ViewStateComponentAdaptor"
}

**Additional Topics:** User Interface, Equipment and Consumables, Security and Validation

### view_state_component.ViewStateComponentAdaptor.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.ViewStateComponentAdaptor"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables

### view_state_component.ViewStateComponentAdaptor.entity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.ViewStateComponentAdaptor"
}

**Additional Topics:** User Interface, BigWorld Engine, Equipment and Consumables

### view_state_component.ViewStateComponentAdaptor.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.ViewStateComponentAdaptor"
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.ViewStateComponentAdaptor.isSourceVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.ViewStateComponentAdaptor"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### view_state_component.ViewStateComponentAdaptor.timeInterval

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.ViewStateComponentAdaptor"
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.ViewStateComponentAdaptor.updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.ViewStateComponentAdaptor"
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.ViewStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE", 
    "_controllingVehicleID", 
    "_getState", 
    "_invalidateState", 
    "_sessionProvider", 
    "_vehicleStateCtrl", 
    "destroy", 
    "invalidate", 
    "onVehicleControlling"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.ViewStateUpdater._controllingVehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "view_state_component.ViewStateUpdater"
}

**Additional Topics:** User Interface, Vehicles, Equipment and Consumables

### view_state_component.ViewStateUpdater._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.ViewStateUpdater"
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.ViewStateUpdater._invalidateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.ViewStateUpdater"
}

**Additional Topics:** User Interface, Equipment and Consumables, Security and Validation

### view_state_component.ViewStateUpdater.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.ViewStateUpdater"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables

### view_state_component.ViewStateUpdater.invalidate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.ViewStateUpdater"
}

**Additional Topics:** User Interface, Equipment and Consumables, Security and Validation

### view_state_component.ViewStateUpdater.onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component.ViewStateUpdater"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### view_state_component._AggressiveDetectionStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface, Detection and Visibility, Equipment and Consumables

### view_state_component._AllySupportStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component._AoeHealStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE", 
    "_getState"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component._AoeHealStateUpdater._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component._AoeHealStateUpdater"
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component._AoeInspireStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE", 
    "_getState"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component._AoeInspireStateUpdater._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "view_state_component._AoeInspireStateUpdater"
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component._BerserkStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component._ConcentrationStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component._FastRechargeStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component._HunterStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component._JuggernautStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component._MarchStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component._RiskyAttackBuffStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component._RiskyAttackHealStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component._SniperStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface, Aiming and Accuracy, Equipment and Consumables

### view_state_component._SureShotStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FEEDBACK_EVENT_ID", 
    "_VEHICLE_VIEW_STATE"
  ], 
  "bases": [
    "view_state_component.ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component._viewStateUpdaterFactory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stateID, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.cached_property

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### view_state_component.getTimeInterval

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fixedDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- view_state_component._AggressiveDetectionStateUpdater - **INHERITS** -> view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._SniperStateUpdater - **INHERITS** -> view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component.cached_property - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- view_state_component.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- view_state_component.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- view_state_component.DynamicScriptComponent - **DECLARES_METHOD** -> view_state_component.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- view_state_component.DynamicScriptComponent - **DECLARES_METHOD** -> view_state_component.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- view_state_component.DynamicScriptComponent - **DECLARES_PROPERTY** -> view_state_component.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- view_state_component.DynamicScriptComponent - **DECLARES_PROPERTY** -> view_state_component.DynamicScriptComponent.spaceID (Runtime property descriptor)
- view_state_component.DynamicScriptComponent - **DECLARES_METHOD** -> view_state_component.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- view_state_component.DynamicScriptComponent - **DECLARES_PROPERTY** -> view_state_component.DynamicScriptComponent.keyName (Runtime property descriptor)
- view_state_component.DynamicScriptComponent - **DECLARES_METHOD** -> view_state_component.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- view_state_component.DynamicScriptComponent - **DECLARES_PROPERTY** -> view_state_component.DynamicScriptComponent._isValid (Runtime property descriptor)
- view_state_component.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- view_state_component.MarkersManagerEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- view_state_component.MarkersManagerEvent - **DECLARES_METHOD** -> view_state_component.MarkersManagerEvent.getMarkersManager (Runtime class dictionary)
- view_state_component._RiskyAttackBuffStateUpdater - **INHERITS** -> view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component.ViewStateComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- view_state_component.ViewStateComponent - **DECLARES_METHOD** -> view_state_component.ViewStateComponent.set_isActive (Runtime class dictionary)
- view_state_component.ViewStateComponent - **DECLARES_METHOD** -> view_state_component.ViewStateComponent._onAvatarReady (Runtime class dictionary)
- view_state_component.ViewStateComponent - **DECLARES_METHOD** -> view_state_component.ViewStateComponent._invalidateViewState (Runtime class dictionary)
- view_state_component.ViewStateComponent - **DECLARES_METHOD** -> view_state_component.ViewStateComponent.onDestroy (Runtime class dictionary)
- view_state_component.ViewStateComponent - **DECLARES_METHOD** -> view_state_component.ViewStateComponent.set_timeInterval (Runtime class dictionary)
- view_state_component.ViewStateUpdater - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- view_state_component.ViewStateUpdater - **DECLARES_METHOD** -> view_state_component.ViewStateUpdater.invalidate (Runtime class dictionary)
- view_state_component.ViewStateUpdater - **DECLARES_PROPERTY** -> view_state_component.ViewStateUpdater._controllingVehicleID (Runtime property descriptor)
- view_state_component.ViewStateUpdater - **DECLARES_METHOD** -> view_state_component.ViewStateUpdater.onVehicleControlling (Runtime class dictionary)
- view_state_component.ViewStateUpdater - **DECLARES_METHOD** -> view_state_component.ViewStateUpdater._invalidateState (Runtime class dictionary)
- view_state_component.ViewStateUpdater - **DECLARES_METHOD** -> view_state_component.ViewStateUpdater.destroy (Runtime class dictionary)
- view_state_component.ViewStateUpdater - **DECLARES_METHOD** -> view_state_component.ViewStateUpdater._getState (Runtime class dictionary)
- view_state_component._AoeHealStateUpdater - **INHERITS** -> view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._AoeHealStateUpdater - **DECLARES_METHOD** -> view_state_component._AoeHealStateUpdater._getState (Runtime class dictionary)
- view_state_component._BerserkStateUpdater - **INHERITS** -> view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._RiskyAttackHealStateUpdater - **INHERITS** -> view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._SureShotStateUpdater - **INHERITS** -> view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- view_state_component._MarchStateUpdater - **INHERITS** -> view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component - **IMPORTS** -> weakref (Runtime module namespace reference)
- view_state_component._FastRechargeStateUpdater - **INHERITS** -> view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._AllySupportStateUpdater - **INHERITS** -> view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component.BuffDisplayedState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- view_state_component.BuffDisplayedState - **DECLARES_METHOD** -> view_state_component.BuffDisplayedState._member_type_ (Runtime class dictionary)
- view_state_component - **IMPORTS** -> typing (Runtime module namespace reference)
- view_state_component.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> view_state_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> view_state_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> view_state_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.start (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.exit (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> view_state_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.stop (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> view_state_component.IBattleSessionProvider.shared (Runtime property descriptor)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> view_state_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- view_state_component.IBattleSessionProvider - **DECLARES_METHOD** -> view_state_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- view_state_component._ConcentrationStateUpdater - **INHERITS** -> view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._JuggernautStateUpdater - **INHERITS** -> view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._AoeInspireStateUpdater - **INHERITS** -> view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component._AoeInspireStateUpdater - **DECLARES_METHOD** -> view_state_component._AoeInspireStateUpdater._getState (Runtime class dictionary)
- view_state_component._HunterStateUpdater - **INHERITS** -> view_state_component.ViewStateUpdater (Runtime class __bases__)
- view_state_component.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- view_state_component.ViewStateComponentAdaptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- view_state_component.ViewStateComponentAdaptor - **DECLARES_PROPERTY** -> view_state_component.ViewStateComponentAdaptor.timeInterval (Runtime property descriptor)
- view_state_component.ViewStateComponentAdaptor - **DECLARES_PROPERTY** -> view_state_component.ViewStateComponentAdaptor.isSourceVehicle (Runtime property descriptor)
- view_state_component.ViewStateComponentAdaptor - **DECLARES_METHOD** -> view_state_component.ViewStateComponentAdaptor.updateState (Runtime class dictionary)
- view_state_component.ViewStateComponentAdaptor - **DECLARES_METHOD** -> view_state_component.ViewStateComponentAdaptor._ViewStateComponentAdaptor__invalidateViewState (Runtime class dictionary)
- view_state_component.ViewStateComponentAdaptor - **DECLARES_METHOD** -> view_state_component.ViewStateComponentAdaptor.destroy (Runtime class dictionary)
- view_state_component.ViewStateComponentAdaptor - **DECLARES_PROPERTY** -> view_state_component.ViewStateComponentAdaptor.entity (Runtime property descriptor)
- view_state_component.ViewStateComponentAdaptor - **DECLARES_PROPERTY** -> view_state_component.ViewStateComponentAdaptor.isActive (Runtime property descriptor)