# Fire

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Fire
- **Objects:** 50
- **Updated:** 2026-12-02 10:56:51

## Objects

### Fire

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/Fire.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "FIRE_NOTIFICATION_CODES", 
    "Fire", 
    "IBattleSessionProvider", 
    "Statuses", 
    "TRIGGER_TYPE", 
    "TriggersManager", 
    "VEHICLE_VIEW_STATE", 
    "absolute_import", 
    "dependency", 
    "random", 
    "weakref"
  ]
}

### Fire.Fire

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_Fire__EXTENDED_NOTIFICATION_WINDOW", 
    "_Fire__FIRE_SOUNDS", 
    "_Fire__fadeEffects", 
    "_Fire__getEffectsListPlayer", 
    "_Fire__guiSessionProvider", 
    "_Fire__playEffect", 
    "_Fire__stopEffects", 
    "_Fire__tryShowFlameEffect", 
    "_cleanup", 
    "onDestroy", 
    "onLeaveWorld", 
    "onUnderWaterSwitch", 
    "set_fireInfo"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### Fire.Fire._Fire__fadeEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.Fire"
}

**Additional Topics:** Visual Effects

### Fire.Fire._Fire__getEffectsListPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.Fire"
}

**Additional Topics:** Visual Effects

### Fire.Fire._Fire__playEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.Fire"
}

**Additional Topics:** Visual Effects

### Fire.Fire._Fire__stopEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.Fire"
}

**Additional Topics:** Visual Effects

### Fire.Fire._Fire__tryShowFlameEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.Fire"
}

**Additional Topics:** Visual Effects

### Fire.Fire._cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.Fire"
}

### Fire.Fire.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.Fire"
}

**Additional Topics:** Damage and Destruction

### Fire.Fire.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.Fire"
}

### Fire.Fire.onUnderWaterSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVehicleUnderwater)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.Fire"
}

**Additional Topics:** Maps and Environment

### Fire.Fire.set_fireInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.Fire"
}

### Fire.IBattleSessionProvider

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

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### Fire.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### Fire.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### Fire.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication

### Fire.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### Fire.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### Fire.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### Fire.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### Fire.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### Fire.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### Fire.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Fire.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### Fire.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Fire.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Fire.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Fire.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Fire.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components

### Fire.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Fire.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### Fire.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Fire.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

### Fire.TRIGGER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AIM", 
    "AIM_AT_VEHICLE", 
    "AREA", 
    "AUTO_AIM_AT_VEHICLE", 
    "CTRL_MODE_CHANGE", 
    "CURRENT_VEHICLE_AREA", 
    "PLAYER_CONTINUOUS_BURST_START", 
    "PLAYER_CONTINUOUS_BURST_STOP", 
    "PLAYER_DETECT_ENEMY", 
    "PLAYER_DEVICE_CRITICAL", 
    "PLAYER_DISCRETE_SHOOT", 
    "PLAYER_ENTER_SPG_SNIPER_MODE", 
    "PLAYER_ENTER_SPG_STRATEGIC_MODE", 
    "PLAYER_LEAVE_SPG_MODE", 
    "PLAYER_MOVE", 
    "PLAYER_RECEIVE_DAMAGE", 
    "PLAYER_SHOT_HIT", 
    "PLAYER_SHOT_MISSED", 
    "PLAYER_TANKMAN_SHOOTED", 
    "PLAYER_USED_AOE_EQUIPMENT", 
    "PLAYER_VEHICLE_IN_FIRE", 
    "PLAYER_VEHICLE_OBSERVED", 
    "PLAYER_VEHICLE_ON_SOFT_TERRAIN", 
    "PLAYER_VEHICLE_TRACKS_DAMAGED", 
    "SHOW_TRACER", 
    "SIXTH_SENSE", 
    "SNIPER_MODE", 
    "STUN", 
    "VEHICLE_DESTROYED", 
    "VEHICLE_VISUAL_VISIBILITY_CHANGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Fire.VEHICLE_VIEW_STATE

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

**Additional Topics:** User Interface, Vehicles

## Relationships

- Fire.Fire - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- Fire.Fire - **DECLARES_METHOD** -> Fire.Fire._Fire__stopEffects (Runtime class dictionary)
- Fire.Fire - **DECLARES_METHOD** -> Fire.Fire._Fire__getEffectsListPlayer (Runtime class dictionary)
- Fire.Fire - **DECLARES_METHOD** -> Fire.Fire.onDestroy (Runtime class dictionary)
- Fire.Fire - **DECLARES_METHOD** -> Fire.Fire.set_fireInfo (Runtime class dictionary)
- Fire.Fire - **DECLARES_METHOD** -> Fire.Fire._cleanup (Runtime class dictionary)
- Fire.Fire - **DECLARES_METHOD** -> Fire.Fire.onUnderWaterSwitch (Runtime class dictionary)
- Fire.Fire - **DECLARES_METHOD** -> Fire.Fire.onLeaveWorld (Runtime class dictionary)
- Fire.Fire - **DECLARES_METHOD** -> Fire.Fire._Fire__playEffect (Runtime class dictionary)
- Fire.Fire - **DECLARES_METHOD** -> Fire.Fire._Fire__fadeEffects (Runtime class dictionary)
- Fire.Fire - **DECLARES_METHOD** -> Fire.Fire._Fire__tryShowFlameEffect (Runtime class dictionary)
- Fire.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Fire - **IMPORTS** -> Statuses (Runtime module namespace reference)
- Fire.TRIGGER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Fire - **IMPORTS** -> random (Runtime module namespace reference)
- Fire - **IMPORTS** -> CGF (Runtime module namespace reference)
- Fire - **IMPORTS** -> weakref (Runtime module namespace reference)
- Fire - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- Fire - **IMPORTS** -> TriggersManager (Runtime module namespace reference)
- Fire.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_PROPERTY** -> Fire.IBattleSessionProvider.dynamic (Runtime property descriptor)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_PROPERTY** -> Fire.IBattleSessionProvider.battleCache (Runtime property descriptor)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_PROPERTY** -> Fire.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.start (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.exit (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_PROPERTY** -> Fire.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.stop (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_PROPERTY** -> Fire.IBattleSessionProvider.shared (Runtime property descriptor)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_PROPERTY** -> Fire.IBattleSessionProvider.invitations (Runtime property descriptor)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.getCtx (Runtime class dictionary)
- Fire.IBattleSessionProvider - **DECLARES_METHOD** -> Fire.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- Fire - **IMPORTS** -> BigWorld (Runtime module namespace reference)