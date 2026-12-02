# InAoEZone

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/InAoEZone
- **Objects:** 43
- **Updated:** 2026-12-02 10:56:54

## Objects

### InAoEZone

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/InAoEZone.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "IBattleSessionProvider", 
    "InAoEZone", 
    "LOG_DEBUG_DEV", 
    "VEHICLE_VIEW_STATE", 
    "absolute_import", 
    "dependency", 
    "noexcept"
  ]
}

**Additional Topics:** Maps and Environment

### InAoEZone.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Maps and Environment

### InAoEZone.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### InAoEZone.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Social Features and Communication

### InAoEZone.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Maps and Environment, Social Features and Communication

### InAoEZone.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Security and Validation, Vehicles

### InAoEZone.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Replays and Battle Recording

### InAoEZone.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### InAoEZone.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### InAoEZone.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### InAoEZone.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Maps and Environment, Missions and Objectives

### InAoEZone.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### InAoEZone.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Maps and Environment, Vehicles

### InAoEZone.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### InAoEZone.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### InAoEZone.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### InAoEZone.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### InAoEZone.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Maps and Environment

### InAoEZone.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### InAoEZone.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Maps and Environment, Vehicles

### InAoEZone.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Maps and Environment, Vehicles

### InAoEZone.InAoEZone

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_InAoEZone__guiSessionProvider", 
    "isVehicleInActiveZone", 
    "setSlice_inAoEZoneData"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Maps and Environment

### InAoEZone.InAoEZone.isVehicleInActiveZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.InAoEZone"
}

**Additional Topics:** Maps and Environment, Vehicles

### InAoEZone.InAoEZone.setSlice_inAoEZoneData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InAoEZone.InAoEZone"
}

**Additional Topics:** Maps and Environment

### InAoEZone.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Maps and Environment

### InAoEZone.VEHICLE_VIEW_STATE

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

**Additional Topics:** User Interface, Maps and Environment, Vehicles

### InAoEZone.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment

## Relationships

- InAoEZone.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- InAoEZone.InAoEZone - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- InAoEZone.InAoEZone - **DECLARES_METHOD** -> InAoEZone.InAoEZone.setSlice_inAoEZoneData (Runtime class dictionary)
- InAoEZone.InAoEZone - **DECLARES_METHOD** -> InAoEZone.InAoEZone.isVehicleInActiveZone (Runtime class dictionary)
- InAoEZone - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- InAoEZone.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> InAoEZone.IBattleSessionProvider.dynamic (Runtime property descriptor)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> InAoEZone.IBattleSessionProvider.battleCache (Runtime property descriptor)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> InAoEZone.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.start (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.exit (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> InAoEZone.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.stop (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> InAoEZone.IBattleSessionProvider.shared (Runtime property descriptor)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> InAoEZone.IBattleSessionProvider.invitations (Runtime property descriptor)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.getCtx (Runtime class dictionary)
- InAoEZone.IBattleSessionProvider - **DECLARES_METHOD** -> InAoEZone.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- InAoEZone - **IMPORTS** -> BigWorld (Runtime module namespace reference)