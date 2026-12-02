# LSVehicleInvulnerableMarkerComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSVehicleInvulnerableMarkerComponent
- **Objects:** 52
- **Updated:** 2026-12-02 10:56:58

## Objects

### LSVehicleInvulnerableMarkerComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSVehicleInvulnerableMarkerComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "DynamicScriptComponent", 
    "FEEDBACK_EVENT_ID", 
    "IBattleSessionProvider", 
    "LSVehicleInvulnerableMarkerComponent", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

### LSVehicleInvulnerableMarkerComponent.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

### LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

### LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

### LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

### LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

### LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

### LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

### LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.FEEDBACK_EVENT_ID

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### LSVehicleInvulnerableMarkerComponent.LSVehicleInvulnerableMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_onAvatarReady", 
    "guiSessionProvider", 
    "onDestroy", 
    "showNoHitMarker"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

### LSVehicleInvulnerableMarkerComponent.LSVehicleInvulnerableMarkerComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.LSVehicleInvulnerableMarkerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

### LSVehicleInvulnerableMarkerComponent.LSVehicleInvulnerableMarkerComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.LSVehicleInvulnerableMarkerComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSVehicleInvulnerableMarkerComponent.LSVehicleInvulnerableMarkerComponent.showNoHitMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleInvulnerableMarkerComponent.LSVehicleInvulnerableMarkerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

## Relationships

- LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleInvulnerableMarkerComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleInvulnerableMarkerComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- LSVehicleInvulnerableMarkerComponent.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- LSVehicleInvulnerableMarkerComponent.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSVehicleInvulnerableMarkerComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- LSVehicleInvulnerableMarkerComponent.LSVehicleInvulnerableMarkerComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleInvulnerableMarkerComponent.LSVehicleInvulnerableMarkerComponent - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.LSVehicleInvulnerableMarkerComponent.showNoHitMarker (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.LSVehicleInvulnerableMarkerComponent - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.LSVehicleInvulnerableMarkerComponent.onDestroy (Runtime class dictionary)
- LSVehicleInvulnerableMarkerComponent.LSVehicleInvulnerableMarkerComponent - **DECLARES_METHOD** -> LSVehicleInvulnerableMarkerComponent.LSVehicleInvulnerableMarkerComponent._onAvatarReady (Runtime class dictionary)