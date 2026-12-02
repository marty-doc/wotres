# VehicleRespawnComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/VehicleRespawnComponent
- **Objects:** 66
- **Updated:** 2026-12-02 10:57:10

## Objects

### VehicleRespawnComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VehicleRespawnComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "Event", 
    "IBattleSessionProvider", 
    "IS_VS_EDITOR", 
    "RespawnDestroyEffect", 
    "RespawnState", 
    "VEHICLE_SETTING", 
    "VEHICLE_VIEW_STATE", 
    "VehicleRespawnComponent", 
    "absolute_import", 
    "dependency", 
    "makeCallbackWeak", 
    "nextTick"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.DynamicScriptComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### VehicleRespawnComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### VehicleRespawnComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### VehicleRespawnComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### VehicleRespawnComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### VehicleRespawnComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### VehicleRespawnComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### VehicleRespawnComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### VehicleRespawnComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### VehicleRespawnComponent.IS_VS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.RespawnDestroyEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_RespawnDestroyEffect__playDestroyEffect", 
    "play"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, User Interface

### VehicleRespawnComponent.RespawnDestroyEffect._RespawnDestroyEffect__playDestroyEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, entity, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.RespawnDestroyEffect"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, User Interface

### VehicleRespawnComponent.RespawnDestroyEffect.play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.RespawnDestroyEffect"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, User Interface

### VehicleRespawnComponent.RespawnState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "RESPAWNING", 
    "VEHICLE_ALIVE", 
    "VEHICLE_DEAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.VEHICLE_SETTING

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVATE_EQUIPMENT", 
    "AUTOROTATION_ENABLED", 
    "CURRENT_SHELLS", 
    "NEXT_SHELLS", 
    "RELOAD_PARTIAL_CLIP", 
    "RESET_FULL_CLIP", 
    "SIEGE_MODE_ENABLED"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.VEHICLE_VIEW_STATE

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

### VehicleRespawnComponent.VehicleRespawnComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_explodeVehicleBeforeRespawn", 
    "_onVehicleAppeared", 
    "_respawnVehicle", 
    "chooseSpawnGroup", 
    "guiSessionProvider", 
    "onDestroy", 
    "onSetSpawnTime", 
    "onVehicleRespawned", 
    "set_respawnState", 
    "set_spawnTime", 
    "waitForRespawnReadiness"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.VehicleRespawnComponent._explodeVehicleBeforeRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.VehicleRespawnComponent._onVehicleAppeared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.VehicleRespawnComponent._respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.VehicleRespawnComponent.chooseSpawnGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.VehicleRespawnComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.VehicleRespawnComponent.onSetSpawnTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.VehicleRespawnComponent.onVehicleRespawned

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.VehicleRespawnComponent.set_respawnState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.VehicleRespawnComponent.set_spawnTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.VehicleRespawnComponent.waitForRespawnReadiness

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRespawnComponent.VehicleRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleRespawnComponent.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### VehicleRespawnComponent.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling, Vehicles

## Relationships

- VehicleRespawnComponent.VehicleRespawnComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleRespawnComponent.VehicleRespawnComponent - **DECLARES_METHOD** -> VehicleRespawnComponent.VehicleRespawnComponent._explodeVehicleBeforeRespawn (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent - **DECLARES_METHOD** -> VehicleRespawnComponent.VehicleRespawnComponent.set_respawnState (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent - **DECLARES_METHOD** -> VehicleRespawnComponent.VehicleRespawnComponent.waitForRespawnReadiness (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent - **DECLARES_METHOD** -> VehicleRespawnComponent.VehicleRespawnComponent.chooseSpawnGroup (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent - **DECLARES_METHOD** -> VehicleRespawnComponent.VehicleRespawnComponent._respawnVehicle (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent - **DECLARES_METHOD** -> VehicleRespawnComponent.VehicleRespawnComponent.onDestroy (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent - **DECLARES_METHOD** -> VehicleRespawnComponent.VehicleRespawnComponent.onSetSpawnTime (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent - **DECLARES_METHOD** -> VehicleRespawnComponent.VehicleRespawnComponent._onVehicleAppeared (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent - **DECLARES_METHOD** -> VehicleRespawnComponent.VehicleRespawnComponent.onVehicleRespawned (Runtime class dictionary)
- VehicleRespawnComponent.VehicleRespawnComponent - **DECLARES_METHOD** -> VehicleRespawnComponent.VehicleRespawnComponent.set_spawnTime (Runtime class dictionary)
- VehicleRespawnComponent.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleRespawnComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleRespawnComponent.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleRespawnComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleRespawnComponent.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleRespawnComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleRespawnComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleRespawnComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleRespawnComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleRespawnComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleRespawnComponent.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleRespawnComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleRespawnComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleRespawnComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleRespawnComponent.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleRespawnComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleRespawnComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleRespawnComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleRespawnComponent.RespawnState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleRespawnComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- VehicleRespawnComponent.RespawnDestroyEffect - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleRespawnComponent.RespawnDestroyEffect - **DECLARES_METHOD** -> VehicleRespawnComponent.RespawnDestroyEffect.play (Runtime class dictionary)
- VehicleRespawnComponent.RespawnDestroyEffect - **DECLARES_METHOD** -> VehicleRespawnComponent.RespawnDestroyEffect._RespawnDestroyEffect__playDestroyEffect (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleRespawnComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleRespawnComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleRespawnComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.start (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleRespawnComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleRespawnComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleRespawnComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- VehicleRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleRespawnComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- VehicleRespawnComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- VehicleRespawnComponent - **IMPORTS** -> Event (Runtime module namespace reference)