# LSVehicleFireComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSVehicleFireComponent
- **Objects:** 53
- **Updated:** 2026-12-02 10:56:58

## Objects

### LSVehicleFireComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSVehicleFireComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "LSVehicleFireComponent", 
    "VEHICLE_VIEW_STATE", 
    "absolute_import", 
    "dependency", 
    "random"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.DynamicScriptComponent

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

### LSVehicleFireComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleFireComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleFireComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleFireComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleFireComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider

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

### LSVehicleFireComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### LSVehicleFireComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### LSVehicleFireComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### LSVehicleFireComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### LSVehicleFireComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### LSVehicleFireComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### LSVehicleFireComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### LSVehicleFireComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### LSVehicleFireComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### LSVehicleFireComponent.LSVehicleFireComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LSVehicleFireComponent__guiSessionProvider", 
    "_LSVehicleFireComponent__onAppearanceReady", 
    "_LSVehicleFireComponent__playEffect", 
    "_LSVehicleFireComponent__stopEffect", 
    "_onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.LSVehicleFireComponent._LSVehicleFireComponent__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.LSVehicleFireComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.LSVehicleFireComponent._LSVehicleFireComponent__playEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.LSVehicleFireComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.LSVehicleFireComponent._LSVehicleFireComponent__stopEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.LSVehicleFireComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.LSVehicleFireComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.LSVehicleFireComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.LSVehicleFireComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleFireComponent.LSVehicleFireComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### LSVehicleFireComponent.VEHICLE_VIEW_STATE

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

## Relationships

- LSVehicleFireComponent.LSVehicleFireComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleFireComponent.LSVehicleFireComponent - **DECLARES_METHOD** -> LSVehicleFireComponent.LSVehicleFireComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleFireComponent.LSVehicleFireComponent - **DECLARES_METHOD** -> LSVehicleFireComponent.LSVehicleFireComponent._LSVehicleFireComponent__stopEffect (Runtime class dictionary)
- LSVehicleFireComponent.LSVehicleFireComponent - **DECLARES_METHOD** -> LSVehicleFireComponent.LSVehicleFireComponent._LSVehicleFireComponent__onAppearanceReady (Runtime class dictionary)
- LSVehicleFireComponent.LSVehicleFireComponent - **DECLARES_METHOD** -> LSVehicleFireComponent.LSVehicleFireComponent.onDestroy (Runtime class dictionary)
- LSVehicleFireComponent.LSVehicleFireComponent - **DECLARES_METHOD** -> LSVehicleFireComponent.LSVehicleFireComponent._LSVehicleFireComponent__playEffect (Runtime class dictionary)
- LSVehicleFireComponent.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSVehicleFireComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleFireComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleFireComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleFireComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleFireComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleFireComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleFireComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleFireComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleFireComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleFireComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleFireComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleFireComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleFireComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleFireComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleFireComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleFireComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleFireComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleFireComponent - **IMPORTS** -> random (Runtime module namespace reference)
- LSVehicleFireComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- LSVehicleFireComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleFireComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleFireComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleFireComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleFireComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleFireComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleFireComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSVehicleFireComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleFireComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSVehicleFireComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)