# LSVehicleMaxHealthModifierComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Damage and Destruction
- **Identifier:** REPL://module/LSVehicleMaxHealthModifierComponent
- **Objects:** 49
- **Updated:** 2026-12-02 10:56:58

## Objects

### LSVehicleMaxHealthModifierComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSVehicleMaxHealthModifierComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "LSVehicleMaxHealthModifierComponent", 
    "VEHICLE_VIEW_STATE", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleMaxHealthModifierComponent.DynamicScriptComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleMaxHealthModifierComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleMaxHealthModifierComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMaxHealthModifierComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleMaxHealthModifierComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMaxHealthModifierComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleMaxHealthModifierComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleMaxHealthModifierComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMaxHealthModifierComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleMaxHealthModifierComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleMaxHealthModifierComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleMaxHealthModifierComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMaxHealthModifierComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### LSVehicleMaxHealthModifierComponent.LSVehicleMaxHealthModifierComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "guiSessionProvider", 
    "set_maxHealth"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleMaxHealthModifierComponent.LSVehicleMaxHealthModifierComponent.set_maxHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleMaxHealthModifierComponent.LSVehicleMaxHealthModifierComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleMaxHealthModifierComponent.VEHICLE_VIEW_STATE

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

## Relationships

- LSVehicleMaxHealthModifierComponent.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSVehicleMaxHealthModifierComponent.LSVehicleMaxHealthModifierComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleMaxHealthModifierComponent.LSVehicleMaxHealthModifierComponent - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.LSVehicleMaxHealthModifierComponent.set_maxHealth (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- LSVehicleMaxHealthModifierComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleMaxHealthModifierComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleMaxHealthModifierComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleMaxHealthModifierComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleMaxHealthModifierComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleMaxHealthModifierComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleMaxHealthModifierComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleMaxHealthModifierComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleMaxHealthModifierComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleMaxHealthModifierComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleMaxHealthModifierComponent.DynamicScriptComponent._isValid (Runtime property descriptor)