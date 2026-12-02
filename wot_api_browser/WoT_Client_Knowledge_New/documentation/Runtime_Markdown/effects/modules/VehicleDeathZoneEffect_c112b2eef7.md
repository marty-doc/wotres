# VehicleDeathZoneEffect

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/VehicleDeathZoneEffect
- **Objects:** 62
- **Updated:** 2026-12-02 10:57:09

## Objects

### VehicleDeathZoneEffect

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/VehicleDeathZoneEffect.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "BrTimerViewState", 
    "DEATH_ZONES", 
    "DeathZoneTimerViewState", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "VEHICLE_VIEW_STATE", 
    "VehicleDeathZoneEffect", 
    "ZONE_STATE", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.BrTimerViewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "DAMAGING", 
    "fromZone"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.TIMER_VIEW_STATE"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Timers and Scheduling

### VehicleDeathZoneEffect.BrTimerViewState.fromZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.BrTimerViewState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Timers and Scheduling

### VehicleDeathZoneEffect.DEATH_ZONES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "SECTOR_AIRSTRIKE", 
    "SECTOR_AIRSUPPORT", 
    "SECTOR_BOMBING", 
    "STATIC"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.DeathZoneTimerViewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "entered", 
    "finishTime", 
    "isCausingDamage", 
    "level", 
    "makeCloseAllState", 
    "makeCloseTimerState", 
    "needToCloseAll", 
    "needToCloseTimer", 
    "needToShow", 
    "totalTime", 
    "zoneID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Timers and Scheduling

### VehicleDeathZoneEffect.DeathZoneTimerViewState.makeCloseAllState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.DeathZoneTimerViewState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Timers and Scheduling

### VehicleDeathZoneEffect.DeathZoneTimerViewState.makeCloseTimerState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.DeathZoneTimerViewState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Timers and Scheduling

### VehicleDeathZoneEffect.DeathZoneTimerViewState.needToCloseAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.DeathZoneTimerViewState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Timers and Scheduling

### VehicleDeathZoneEffect.DeathZoneTimerViewState.needToCloseTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.DeathZoneTimerViewState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Timers and Scheduling

### VehicleDeathZoneEffect.DeathZoneTimerViewState.needToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.DeathZoneTimerViewState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Timers and Scheduling

### VehicleDeathZoneEffect.DynamicScriptComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### VehicleDeathZoneEffect.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### VehicleDeathZoneEffect.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### VehicleDeathZoneEffect.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### VehicleDeathZoneEffect.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### VehicleDeathZoneEffect.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### VehicleDeathZoneEffect.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### VehicleDeathZoneEffect.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### VehicleDeathZoneEffect.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### VehicleDeathZoneEffect.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Maps and Environment

### VehicleDeathZoneEffect.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### VehicleDeathZoneEffect.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Social Features and Communication

### VehicleDeathZoneEffect.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Maps and Environment

### VehicleDeathZoneEffect.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Security and Validation

### VehicleDeathZoneEffect.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Replays and Battle Recording

### VehicleDeathZoneEffect.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### VehicleDeathZoneEffect.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### VehicleDeathZoneEffect.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### VehicleDeathZoneEffect.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Maps and Environment

### VehicleDeathZoneEffect.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Maps and Environment

### VehicleDeathZoneEffect.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Maps and Environment

### VehicleDeathZoneEffect.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Maps and Environment

### VehicleDeathZoneEffect.VEHICLE_VIEW_STATE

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

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.VehicleDeathZoneEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_onAvatarReady", 
    "getTotalTime", 
    "guiSessionProvider", 
    "onDamaged", 
    "set_state"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.VehicleDeathZoneEffect._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.VehicleDeathZoneEffect"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.VehicleDeathZoneEffect.getTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.VehicleDeathZoneEffect"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.VehicleDeathZoneEffect.onDamaged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.VehicleDeathZoneEffect"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.VehicleDeathZoneEffect.set_state

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleDeathZoneEffect.VehicleDeathZoneEffect"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### VehicleDeathZoneEffect.ZONE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CRITICAL", 
    "SAVE", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

## Relationships

- VehicleDeathZoneEffect.DeathZoneTimerViewState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleDeathZoneEffect.DeathZoneTimerViewState - **DECLARES_METHOD** -> VehicleDeathZoneEffect.DeathZoneTimerViewState.needToCloseAll (Runtime class dictionary)
- VehicleDeathZoneEffect.DeathZoneTimerViewState - **DECLARES_METHOD** -> VehicleDeathZoneEffect.DeathZoneTimerViewState.makeCloseTimerState (Runtime class dictionary)
- VehicleDeathZoneEffect.DeathZoneTimerViewState - **DECLARES_METHOD** -> VehicleDeathZoneEffect.DeathZoneTimerViewState.needToCloseTimer (Runtime class dictionary)
- VehicleDeathZoneEffect.DeathZoneTimerViewState - **DECLARES_METHOD** -> VehicleDeathZoneEffect.DeathZoneTimerViewState.makeCloseAllState (Runtime class dictionary)
- VehicleDeathZoneEffect.DeathZoneTimerViewState - **DECLARES_METHOD** -> VehicleDeathZoneEffect.DeathZoneTimerViewState.needToShow (Runtime class dictionary)
- VehicleDeathZoneEffect.VehicleDeathZoneEffect - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleDeathZoneEffect.VehicleDeathZoneEffect - **DECLARES_METHOD** -> VehicleDeathZoneEffect.VehicleDeathZoneEffect.getTotalTime (Runtime class dictionary)
- VehicleDeathZoneEffect.VehicleDeathZoneEffect - **DECLARES_METHOD** -> VehicleDeathZoneEffect.VehicleDeathZoneEffect.set_state (Runtime class dictionary)
- VehicleDeathZoneEffect.VehicleDeathZoneEffect - **DECLARES_METHOD** -> VehicleDeathZoneEffect.VehicleDeathZoneEffect._onAvatarReady (Runtime class dictionary)
- VehicleDeathZoneEffect.VehicleDeathZoneEffect - **DECLARES_METHOD** -> VehicleDeathZoneEffect.VehicleDeathZoneEffect.onDamaged (Runtime class dictionary)
- VehicleDeathZoneEffect.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleDeathZoneEffect.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleDeathZoneEffect.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleDeathZoneEffect.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleDeathZoneEffect.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleDeathZoneEffect.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleDeathZoneEffect.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleDeathZoneEffect.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleDeathZoneEffect.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleDeathZoneEffect.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleDeathZoneEffect.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleDeathZoneEffect.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleDeathZoneEffect.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleDeathZoneEffect.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleDeathZoneEffect.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleDeathZoneEffect.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleDeathZoneEffect.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleDeathZoneEffect.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleDeathZoneEffect.ZONE_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleDeathZoneEffect - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- VehicleDeathZoneEffect.BrTimerViewState - **INHERITS** -> gui.battle_control.battle_constants.TIMER_VIEW_STATE (Runtime class __bases__)
- VehicleDeathZoneEffect.BrTimerViewState - **DECLARES_METHOD** -> VehicleDeathZoneEffect.BrTimerViewState.fromZone (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleDeathZoneEffect.IBattleSessionProvider.dynamic (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleDeathZoneEffect.IBattleSessionProvider.battleCache (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleDeathZoneEffect.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.start (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.exit (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleDeathZoneEffect.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.stop (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleDeathZoneEffect.IBattleSessionProvider.shared (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleDeathZoneEffect.IBattleSessionProvider.invitations (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.getCtx (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleDeathZoneEffect.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- VehicleDeathZoneEffect - **IMPORTS** -> BigWorld (Runtime module namespace reference)