# LSVehicleSoundComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/LSVehicleSoundComponent
- **Objects:** 75
- **Updated:** 2026-12-02 10:56:58

## Objects

### LSVehicleSoundComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSVehicleSoundComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ATTACK_REASON", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "ComponentsHolder", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "LSCommonEnemySounds", 
    "LSLootSounds", 
    "LSObeliskSounds", 
    "LSVehicleSoundComponent", 
    "OBELISK_ROLE_TAG", 
    "PLAYERS_TEAM", 
    "SoundGroups", 
    "VEHICLE_OBJ_NAME_PATTERN", 
    "_VEHICLE_SOUND_COMPONENTS", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.ATTACK_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "LS_ABILITY_AOE_DAMAGE", 
    "LS_ABILITY_IGNITE", 
    "LS_ABILITY_VAMPIRE", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DEATH_PIT", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_LEAVER", 
    "LS_OBELISK_DAMAGE_TRANSFER", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_PHASE_TIMER", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ATTACK_REASON", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.ATTACK_REASON._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.ATTACK_REASON"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.BATTLE_CTRL_ID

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.ComponentsHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addComponents", 
    "call", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.ComponentsHolder.addComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.ComponentsHolder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.ComponentsHolder.call

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.ComponentsHolder"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.ComponentsHolder.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.ComponentsHolder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.ComponentsHolder.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.ComponentsHolder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.DynamicScriptComponent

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

### LSVehicleSoundComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider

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

### LSVehicleSoundComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSVehicleSoundComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### LSVehicleSoundComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### LSVehicleSoundComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### LSVehicleSoundComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### LSVehicleSoundComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### LSVehicleSoundComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSVehicleSoundComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### LSVehicleSoundComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### LSVehicleSoundComponent.LSCommonEnemySounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onAvatarReady", 
    "onVehicleKilled"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.LSCommonEnemySounds.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.LSCommonEnemySounds"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.LSCommonEnemySounds.onVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, victimID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.LSCommonEnemySounds"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.LSLootSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onLootSucceed"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.LSLootSounds.onLootSucceed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootID, vehicleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.LSLootSounds"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.LSObeliskSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onDamageReceived"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.LSObeliskSounds.onDamageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, _, damage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.LSObeliskSounds"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.LSVehicleSoundComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onVehicleKilled", 
    "isEnemy", 
    "lsBattleGuiCtrl", 
    "onDamageReceived", 
    "onDestroy", 
    "onLootFailed", 
    "onLootSucceed", 
    "sessionProvider", 
    "soulsContainer", 
    "soundObject"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.LSVehicleSoundComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.LSVehicleSoundComponent._onVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, victimID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.LSVehicleSoundComponent.isEnemy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.LSVehicleSoundComponent.lsBattleGuiCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.LSVehicleSoundComponent.onDamageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, attackReasonID, damage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.LSVehicleSoundComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSVehicleSoundComponent.LSVehicleSoundComponent.onLootFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootID, vehicleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.LSVehicleSoundComponent.onLootSucceed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootID, vehicleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.LSVehicleSoundComponent.soulsContainer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.LSVehicleSoundComponent.soundObject

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.OBELISK_ROLE_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lsrole_obelisk

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.PLAYERS_TEAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoundComponent.VEHICLE_OBJ_NAME_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lsVehicleSound_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- LSVehicleSoundComponent.LSVehicleSoundComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleSoundComponent.LSVehicleSoundComponent - **DECLARES_PROPERTY** -> LSVehicleSoundComponent.LSVehicleSoundComponent.isEnemy (Runtime property descriptor)
- LSVehicleSoundComponent.LSVehicleSoundComponent - **DECLARES_METHOD** -> LSVehicleSoundComponent.LSVehicleSoundComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleSoundComponent.LSVehicleSoundComponent - **DECLARES_PROPERTY** -> LSVehicleSoundComponent.LSVehicleSoundComponent.soulsContainer (Runtime property descriptor)
- LSVehicleSoundComponent.LSVehicleSoundComponent - **DECLARES_METHOD** -> LSVehicleSoundComponent.LSVehicleSoundComponent.onDamageReceived (Runtime class dictionary)
- LSVehicleSoundComponent.LSVehicleSoundComponent - **DECLARES_METHOD** -> LSVehicleSoundComponent.LSVehicleSoundComponent.onLootSucceed (Runtime class dictionary)
- LSVehicleSoundComponent.LSVehicleSoundComponent - **DECLARES_METHOD** -> LSVehicleSoundComponent.LSVehicleSoundComponent.onDestroy (Runtime class dictionary)
- LSVehicleSoundComponent.LSVehicleSoundComponent - **DECLARES_METHOD** -> LSVehicleSoundComponent.LSVehicleSoundComponent._onVehicleKilled (Runtime class dictionary)
- LSVehicleSoundComponent.LSVehicleSoundComponent - **DECLARES_METHOD** -> LSVehicleSoundComponent.LSVehicleSoundComponent.onLootFailed (Runtime class dictionary)
- LSVehicleSoundComponent.LSVehicleSoundComponent - **DECLARES_PROPERTY** -> LSVehicleSoundComponent.LSVehicleSoundComponent.lsBattleGuiCtrl (Runtime property descriptor)
- LSVehicleSoundComponent.LSVehicleSoundComponent - **DECLARES_PROPERTY** -> LSVehicleSoundComponent.LSVehicleSoundComponent.soundObject (Runtime property descriptor)
- LSVehicleSoundComponent.LSLootSounds - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSVehicleSoundComponent.LSLootSounds - **DECLARES_METHOD** -> LSVehicleSoundComponent.LSLootSounds.onLootSucceed (Runtime class dictionary)
- LSVehicleSoundComponent.LSObeliskSounds - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSVehicleSoundComponent.LSObeliskSounds - **DECLARES_METHOD** -> LSVehicleSoundComponent.LSObeliskSounds.onDamageReceived (Runtime class dictionary)
- LSVehicleSoundComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleSoundComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleSoundComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleSoundComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleSoundComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleSoundComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleSoundComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleSoundComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleSoundComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleSoundComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleSoundComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleSoundComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleSoundComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleSoundComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleSoundComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleSoundComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleSoundComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleSoundComponent.ATTACK_REASON - **INHERITS** -> constants.ATTACK_REASON (Runtime class __bases__)
- LSVehicleSoundComponent.ATTACK_REASON - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- LSVehicleSoundComponent.ATTACK_REASON - **DECLARES_METHOD** -> LSVehicleSoundComponent.ATTACK_REASON._const_type (Runtime class dictionary)
- LSVehicleSoundComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- LSVehicleSoundComponent.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- LSVehicleSoundComponent.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- LSVehicleSoundComponent.ComponentsHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSVehicleSoundComponent.ComponentsHolder - **DECLARES_METHOD** -> LSVehicleSoundComponent.ComponentsHolder.addComponents (Runtime class dictionary)
- LSVehicleSoundComponent.ComponentsHolder - **DECLARES_METHOD** -> LSVehicleSoundComponent.ComponentsHolder.call (Runtime class dictionary)
- LSVehicleSoundComponent.ComponentsHolder - **DECLARES_METHOD** -> LSVehicleSoundComponent.ComponentsHolder.onAvatarReady (Runtime class dictionary)
- LSVehicleSoundComponent.ComponentsHolder - **DECLARES_METHOD** -> LSVehicleSoundComponent.ComponentsHolder.onDestroy (Runtime class dictionary)
- LSVehicleSoundComponent.LSCommonEnemySounds - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSVehicleSoundComponent.LSCommonEnemySounds - **DECLARES_METHOD** -> LSVehicleSoundComponent.LSCommonEnemySounds.onAvatarReady (Runtime class dictionary)
- LSVehicleSoundComponent.LSCommonEnemySounds - **DECLARES_METHOD** -> LSVehicleSoundComponent.LSCommonEnemySounds.onVehicleKilled (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleSoundComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleSoundComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleSoundComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleSoundComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleSoundComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleSoundComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoundComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSVehicleSoundComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- LSVehicleSoundComponent - **IMPORTS** -> SoundGroups (Runtime module namespace reference)