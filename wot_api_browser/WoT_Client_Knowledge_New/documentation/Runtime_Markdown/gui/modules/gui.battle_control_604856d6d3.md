# gui.battle_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.battle_control
- **Objects:** 86
- **Updated:** 2026-12-02 11:03:53

## Objects

### gui.battle_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BattleSessionProvider", 
    "BattleSessionSetup", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "arena_info", 
    "arena_visitor", 
    "avatar_getter", 
    "battle_cache", 
    "battle_constants", 
    "battle_ctx", 
    "battle_session", 
    "components_states", 
    "controllers", 
    "dog_tag_composer", 
    "event_dispatcher", 
    "getBattleSessionConfig", 
    "gui_vehicle_builder", 
    "matrix_factory", 
    "minimap_utils", 
    "requests", 
    "vehicle_getter", 
    "view_components"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_BattleSessionProvider__arenaDP", 
    "_BattleSessionProvider__arenaListeners", 
    "_BattleSessionProvider__arenaVisitor", 
    "_BattleSessionProvider__battleCache", 
    "_BattleSessionProvider__ctx", 
    "_BattleSessionProvider__dynamicRepo", 
    "_BattleSessionProvider__invitations", 
    "_BattleSessionProvider__isReplayPlaying", 
    "_BattleSessionProvider__onMapsTrainingExit", 
    "_BattleSessionProvider__pe_onBattleResultsReceived", 
    "_BattleSessionProvider__requestsCtrl", 
    "_BattleSessionProvider__sharedRepo", 
    "_BattleSessionProvider__viewComponentsBridge", 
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
    "skeletons.gui.battle_session.IBattleSessionProvider"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider._BattleSessionProvider__onMapsTrainingExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_control.BattleSessionProvider._BattleSessionProvider__pe_onBattleResultsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActiveVehicle, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

### gui.battle_control.BattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_control.BattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.battle_control.BattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### gui.battle_control.BattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.battle_control.BattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

### gui.battle_control.BattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

### gui.battle_control.BattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

### gui.battle_control.BattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_control.BattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.BattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.battle_control.BattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.BattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.BattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.BattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.BattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.BattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### gui.battle_control.BattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.BattleSessionSetup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "arenaDP", 
    "arenaEntity", 
    "arenaVisitor", 
    "avatar", 
    "battleCtx", 
    "clear", 
    "gasAttackMgr", 
    "isReplayPlaying", 
    "isReplayRecording", 
    "registerArenaCtrl", 
    "registerViewComponentsCtrl", 
    "replayCtrl", 
    "sessionProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionSetup.arenaDP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionSetup.arenaEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.battle_control.BattleSessionSetup.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionSetup.battleCtx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionSetup.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionSetup.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.battle_control.BattleSessionSetup.isReplayRecording

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.BattleSessionSetup"
}

**Additional Topics:** Replays and Battle Recording, Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionSetup.registerArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.BattleSessionSetup.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.BattleSessionSetup"
}

### gui.battle_control.IBattleSessionProvider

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

### gui.battle_control.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

### gui.battle_control.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_control.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.battle_control.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### gui.battle_control.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.battle_control.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

### gui.battle_control.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

### gui.battle_control.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

### gui.battle_control.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_control.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.battle_control.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### gui.battle_control.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.getBattleSessionConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

## Relationships

- gui.battle_control - **IMPORTS** -> gui.battle_control.vehicle_getter (Runtime module namespace reference)
- gui.battle_control - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control - **IMPORTS** -> gui.battle_control.matrix_factory (Runtime module namespace reference)
- gui.battle_control.BattleSessionProvider - **INHERITS** -> skeletons.gui.battle_session.IBattleSessionProvider (Runtime class __bases__)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.BattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.BattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.BattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.BattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider._BattleSessionProvider__pe_onBattleResultsReceived (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.BattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.BattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider._BattleSessionProvider__onMapsTrainingExit (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.BattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control - **IMPORTS** -> gui.battle_control.battle_cache (Runtime module namespace reference)
- gui.battle_control - **IMPORTS** -> gui.battle_control.arena_visitor (Runtime module namespace reference)
- gui.battle_control - **IMPORTS** -> gui.battle_control.gui_vehicle_builder (Runtime module namespace reference)
- gui.battle_control - **IMPORTS** -> gui.battle_control.event_dispatcher (Runtime module namespace reference)
- gui.battle_control.BattleSessionSetup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.BattleSessionSetup.arenaVisitor (Runtime property descriptor)
- gui.battle_control.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.BattleSessionSetup.arenaEntity (Runtime property descriptor)
- gui.battle_control.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.BattleSessionSetup.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.BattleSessionSetup - **DECLARES_METHOD** -> gui.battle_control.BattleSessionSetup.clear (Runtime class dictionary)
- gui.battle_control.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.BattleSessionSetup.battleCtx (Runtime property descriptor)
- gui.battle_control.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.BattleSessionSetup.arenaDP (Runtime property descriptor)
- gui.battle_control.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.BattleSessionSetup.isReplayRecording (Runtime property descriptor)
- gui.battle_control.BattleSessionSetup - **DECLARES_METHOD** -> gui.battle_control.BattleSessionSetup.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.BattleSessionSetup - **DECLARES_METHOD** -> gui.battle_control.BattleSessionSetup.registerArenaCtrl (Runtime class dictionary)
- gui.battle_control - **IMPORTS** -> gui.battle_control.dog_tag_composer (Runtime module namespace reference)
- gui.battle_control - **IMPORTS** -> gui.battle_control.battle_session (Runtime module namespace reference)
- gui.battle_control - **IMPORTS** -> gui.battle_control.arena_info (Runtime module namespace reference)
- gui.battle_control - **IMPORTS** -> gui.battle_control.components_states (Runtime module namespace reference)
- gui.battle_control - **IMPORTS** -> gui.battle_control.battle_ctx (Runtime module namespace reference)
- gui.battle_control - **IMPORTS** -> gui.battle_control.battle_constants (Runtime module namespace reference)
- gui.battle_control - **IMPORTS** -> gui.battle_control.controllers (Runtime module namespace reference)
- gui.battle_control - **IMPORTS** -> gui.battle_control.minimap_utils (Runtime module namespace reference)
- gui.battle_control - **IMPORTS** -> gui.battle_control.view_components (Runtime module namespace reference)
- gui.battle_control.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control - **IMPORTS** -> gui.battle_control.requests (Runtime module namespace reference)